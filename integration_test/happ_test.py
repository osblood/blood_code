#!/usr/bin/env python3
"""The Code happ in this repo on the real blood_code of this Hero, in a window that is not on the screen: no screen of it loses data.

    happ_test.py [HNAV] [FOLDER]     FOLDER: where pictures go

It makes a scratchpad, an MCP server, a repository in the code folder and a job, all with the name test_code_happ, and takes them away again.
"""
import random
import http.client, json, os, re, shutil, socket, subprocess, sys, time, traceback

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, (os.environ.get("BLOOD_LIB") or os.path.expanduser("~/hero/code/blood_lib")) + "/testing")
from blood_ui import Ui

HAPP = f"{ROOT}/services/hero_code/happs2/code"
NAME = "test_code_happ"
OTHER = "test_code_second"
ONLY = os.environ.get("ONLY", "").split()
MOD = "super" if sys.platform == "darwin" else "ctrl"
REPO = os.path.expanduser(f"~/hero/code/{NAME}")
PAD = {"kind": "scratchpad", "name": NAME}


class Router(http.client.HTTPConnection):
    def connect(self):
        self.sock = socket.socket(socket.AF_UNIX)
        self.sock.settimeout(20)
        self.sock.connect(os.path.expanduser("~/hero/var/sockets/local/hero_router/rpc.sock"))


def ask(domain, method, params={}, service="blood_code"):
    c = Router("local")
    c.request("POST", f"/local/{service}/api/{domain}/rpc", json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params}), {"Content-Type": "application/json"})
    r = json.loads(c.getresponse().read())
    if "error" in r: raise RuntimeError(f"{domain}.{method}: {r['error']}")
    return r["result"]


def put(path, text): ask("file", "file_write", {"input": {"path": path, "content": text, "root": PAD}})
def disk(path): return ask("file", "file_read", {"input": {"path": path, "root": PAD}})["content"]


class Screen:
    def __init__(self, ui, hnav, page, pictures):
        self.ui, self.pictures = ui, pictures
        ui("ui_start", window=NAME, command=[hnav, "--app", HAPP, "--page", page, "--debug", NAME])

    def wait(self, what, seconds=10, find=""):
        end = time.time() + seconds
        while time.time() < end:
            t = self.ui("ui_elements", **({"find": find} if find else {}))
            # "nothing with `word` is on screen" has the word in it as well.
            m = None if t.startswith("nothing with `") else re.search(what, t, re.M)
            if m: return m
            time.sleep(0.1)
        raise AssertionError(f"{what} is not in\n" + "\n".join(x for x in t.splitlines() if 'group ""  at' not in x))

    def gone(self, what, seconds=5):
        end = time.time() + seconds
        while re.search(what, self.ui("ui_elements")):
            assert time.time() < end, f"{what} is still there"
            time.sleep(0.1)

    def press(self, label, find="", last=False, seconds=8, **how):
        if last: return self.ui("ui_click", on=re.findall(rf'^(\w+)\s+button "{label}"', self.ui("ui_elements"), re.M)[-1])
        self.ui("ui_click", on=self.wait(rf'^(\w+)\s+button "{label}"', find=find or "", seconds=seconds)[1], **how)

    def write(self, label, text):
        self.ui("ui_click", on=self.wait(rf'^(\w+)\s+text field "(?:{label})', find="")[1])
        self.ui("ui_key", keys=["ctrl+a"])
        self.ui("ui_type", text=text)

    def type_in(self, word, text):
        """At the end of the text in the editor that has `word`."""
        self.ui("ui_click", on=self.wait(rf'^(\w+)\s+(?:group|text field) .*{word}', find=word)[1])
        self.ui("ui_key", keys=["super+Down" if MOD == "super" else "ctrl+End"])
        self.ui("ui_type", text=text)

    def editors(self):
        """What each code editor shows: one that stays behind with an older text would be saved as another."""
        return re.findall(r'code editor" = "(.*?)"(?= |$)', self.ui("ui_elements", find="code editor"), re.M)

    def until(self, what, seconds=8):
        end = time.time() + seconds
        while not what():
            assert time.time() < end, "it did not happen"
            time.sleep(0.1)

    def picture(self, name):
        if self.pictures: open(f"{self.pictures}/{name}.png", "wb").write(self.ui.picture("ui_screenshot"))


def files(s):
    """A new file does not empty one that is there, two files keep what was typed, a save sees another program, a rename goes along."""
    s.press("one.txt")
    s.type_in("first", "AAA")
    s.press("two.txt")
    s.type_in("second", "BBB")
    s.picture("tabs")
    s.press("● one.txt")
    s.wait("AAA", find="AAA")
    put("one.txt", "another program\n")
    s.ui("ui_key", keys=[f"{MOD}+s"])
    s.wait("changed by another program")
    s.picture("clash")
    assert disk("one.txt") == "another program\n", "written over what another program wrote"
    s.press("Write mine over it")
    s.until(lambda: "AAA" in disk("one.txt"))
    s.press("● two.txt")
    s.press("two.txt", button="right")
    s.press("Rename")
    s.write("notes.md", "three.txt")
    s.press("Rename")
    s.press("● three.txt")
    s.wait("BBB", find="BBB")
    s.ui("ui_key", keys=[f"{MOD}+s"])
    s.until(lambda: "BBB" in disk("three.txt"))
    s.press("\\+ File")
    s.write("notes.md", "three.txt")
    s.press("Create file")
    s.wait("is there already")
    assert "BBB" in disk("three.txt"), "a new file emptied one that was there"
    s.press("Cancel")
    s.type_in("second", "CCC")
    # Another screen asks first, and Cancel keeps what was typed.
    s.press("Scratchpads")
    s.wait("three.txt is not saved", find="not saved")
    s.picture("guard")
    s.press("Cancel")
    s.wait("CCC", find="CCC")
    s.press("Close three.txt")
    s.press("Discard")
    s.wait("one.txt ●|one.txt\"")
    assert "CCC" not in disk("three.txt")


def server(s):
    """An MCP server keeps all its variables when something else of it changes."""
    s.press(f"Actions for {NAME}", find="Actions")
    s.press("Edit…")
    s.wait("Take out E", find="Take out")
    s.picture("server")
    # A form with something typed asks before it shuts; an untouched one does not.
    s.press("Cancel")
    s.gone("Take out E")
    s.press(f"Actions for {NAME}", find="Actions")
    s.press("Edit…")
    s.write("What it is for", "half a")
    s.press("Cancel")
    s.wait("is not saved", find="not saved")
    s.press("Cancel", find="Leave|Cancel", last=True)
    s.wait("half a", find="half a")
    s.write("What it is for", "changed")
    s.press("Save")
    s.until(lambda: entry().get("description") == "changed")
    s.gone("Take out E")
    assert "is not saved" not in s.ui("ui_elements"), "a question after a save"
    e = entry()
    assert sorted(e["env"]) == ["A", "B", "C", "D", "E"], e["env"]
    assert e["args"] == ["-y", "two words"], e["args"]


def paste(s):
    """The servers of another program come in with all they have."""
    s.press("Paste a list…")
    s.write("The list that Export", json.dumps({"mcpServers": {NAME: {"command": "true", "args": ["-x", "a b"], "env": {"K": "1", "L": "2"}}}}))
    s.wait("The file holds 1 server", find="holds")
    s.picture("paste")
    s.press("Import and merge")
    s.until(lambda: entry().get("args") == ["-x", "a b"])
    assert sorted(entry()["env"]) == ["K", "L"], entry()


def entry(): return next((e for e in ask("mcp", "list") if e["name"] == NAME), {})


def git(*args): return subprocess.run(["git", "--no-optional-locks", "-C", REPO, "-c", "user.name=test", "-c", "user.email=test@example.org", *args], check=True, capture_output=True, text=True).stdout


def repository():
    os.mkdir(REPO)
    git("init", "-q", "-b", "development")
    git("config", "user.name", "test")
    git("config", "user.email", "test@example.org")
    for n in ("kept.txt", "other.txt"): open(f"{REPO}/{n}", "w").write("".join(f"line {i}\n" for i in range(1, 200)))
    os.makedirs(f"{REPO}/oschemas/test")
    open(f"{REPO}/oschemas/test/schema.oschema", "w").write("# a test\n\nThing = {\n  name: str\n  other: NoSuchType\n}\n")
    git("add", "-A")
    git("commit", "-q", "-m", "test first")
    for n in ("kept.txt", "other.txt"): open(f"{REPO}/{n}", "a").write("zebra_in_the_test\n")


def source(s):
    """Marks in the tree, one file put back, and a commit that stays here."""
    s.wait("kept.txt  M", find="kept.txt")
    s.picture("marks")
    s.press("kept.txt[^\"]*", find="kept.txt", button="right")
    s.wait("Open in new window", find="new window")
    s.ui("ui_key", keys=["Escape"])
    s.press("Discard the changes in other.txt", find="Discard the changes")
    s.press("Discard")
    s.until(lambda: git("status", "--porcelain").strip() == "M kept.txt")
    s.write("Commit message", "test second")
    s.press("Commit, not pushed")
    s.until(lambda: git("log", "-1", "--format=%s").strip() == "test second" and not git("status", "--porcelain"))
    s.wait("test second", find="test second")
    s.picture("committed")


def search(s):
    """A hit opens the editor at its line."""
    s.write("Text to look for", "zebra_in_the_test")
    s.ui("ui_key", keys=["Enter"])
    s.press("[^\"]*kept.txt[^\"]*", find="kept.txt")
    s.wait("text/plain|kept.txt", find="kept.txt")
    s.wait(r"^\w+\s+group .*zebra_in_the_test", find="zebra")
    time.sleep(1)
    s.picture("at_line")
    assert "●" not in s.ui("ui_elements"), "going to a line changed the text"
    # What is typed is at that line, and it is all that changed.
    s.ui("ui_key", keys=["ctrl+s"])
    assert open(f"{REPO}/kept.txt").read().count("\n") == 200


def schema(s):
    """A problem of a schema is gone to, and the text stays what it was."""
    at = s.wait(r'^(\w+)\s+button "[^"]*schema.oschema:[0-9]+', find="schema.oschema:")[1]
    s.ui("ui_scroll", x=900, y=130, dy=600)
    s.ui("ui_click", on=at)
    time.sleep(1.5)
    s.picture("schema")
    s.wait(r"^\w+\s+group .*NoSuchType", find="NoSuchType")
    assert "●" not in s.ui("ui_elements"), "going to a problem changed the text"
    s.press("Outline [^\"]*", find="Outline")
    s.wait(r"struct  Thing 3", find="struct")


def clones(s):
    """One name that fails does not stop the next one."""
    s.press("Add a repository")
    s.write("blood_code", "test_none/test_one test_none/test_two")
    s.press("Clone these 2")
    s.wait("test_none/test_one: ", find="test_one: ", seconds=120)
    s.wait("test_none/test_two: ", find="test_two: ", seconds=120)
    s.picture("clones")


def drive(s):
    """From a folder of a drive into the editor. The file manager is offered; to press it would open a window on this screen."""
    s.wait('button "Show in the file manager"', find="file manager")
    s.press("[^\"]*one.txt[^\"]*", find="one.txt")
    s.wait("first", find="first")


def context(s):
    """A context by a search over all folders, with its kinds, its list, and the text of what is ticked now."""
    s.press("New context")
    s.write("navigator_specs", NAME)
    s.write("Find files in all folders", "kept.txt")
    s.ui("ui_click", on=s.wait(rf'^(\w+)\s+\S+ "{NAME}/kept.txt', find="kept.txt", seconds=20)[1])
    s.wait(f"Take out {NAME}/kept.txt", find="Take out")
    s.press("Every text file")
    s.picture("context")
    s.press("Scratchpads")
    s.wait("is not saved", find="not saved")
    s.press("Cancel")
    s.press("Save, render and copy")
    s.wait("zebra_in_the_test|1 file · ", find="1 file")
    s.picture("rendered")
    c = next(c for c in ask("context", "context_list_full") if c["name"] == NAME)
    assert c["selected_paths"] == [f"{NAME}/kept.txt"] and not c["allowed_extensions"], c
    s.press("Close", last=True)
    s.press("Take all out")
    s.gone("Take out ")


LARGE = "".join(f"line {i} of a large text\n" for i in range(240000))
HALF = LARGE[:1500000]


BYTES = random.Random(7).randbytes(9_000_000) + b"\xff\x00end"


def big(s):
    """A text of 7 MB and one of 1.5 MB are typed in without a wait, and saved whole."""
    s.press("big.txt")
    s.wait("code editor", find="code editor", seconds=30)
    time.sleep(3)
    s.type_in("code editor", "x")
    s.wait("● big.txt", find="big.txt", seconds=30)
    t = time.time()
    for c in "abcdefghij": s.ui("ui_type", text=c)
    s.wait("● big.txt", find="big.txt", seconds=60)
    print(f"     a key in {len(LARGE) / 1e6:.1f} MB: {(time.time() - t) * 100:.0f} ms")
    s.ui("ui_key", keys=[f"{MOD}+s"])
    s.until(lambda: disk("big.txt") == LARGE + "xabcdefghij", 60)
    s.gone("● big.txt")
    s.press("half.txt")
    s.wait("1.5 MB|half.txt", find="half.txt", seconds=30)
    time.sleep(2)
    s.type_in("code editor", "x")
    s.wait("● half.txt", find="half.txt", seconds=30)
    t = time.time()
    for c in "abcdefghij": s.ui("ui_type", text=c)
    s.wait("● half.txt", find="half.txt", seconds=60)
    took = (time.time() - t) / 10
    print(f"     a key in {len(HALF) / 1e6:.1f} MB: {took * 1000:.0f} ms")
    s.ui("ui_key", keys=[f"{MOD}+s"])
    s.until(lambda: disk("half.txt") == HALF + "xabcdefghij", 30)
    assert took < 0.3


def foundry(s):
    """A repository of Foundry: made, a branch, a file changed in the editor, committed."""
    def told(method, **params): return ask("repo", method, params, "blood_foundry")
    s.press("New repository")
    s.write("my_repository", NAME)
    s.press("Make", last=True)
    s.ui("ui_click", on=s.wait(rf'^(\w+)\s+text "{NAME}"', find=NAME)[1])
    s.press("More")
    s.press("New branch…")
    s.write("my_branch", "test_branch")
    s.press("Make", last=True)
    s.until(lambda: "test_branch" in told("repo_list_branches", repo_name=NAME))
    s.picture("foundry")
    s.press("Open in the editor")
    s.press("\\+ File")
    s.write("notes.md", "one.txt")
    s.press("Create file")
    s.wait("one.txt", find="one.txt")
    s.type_in("code editor", "from the test")
    s.ui("ui_key", keys=[f"{MOD}+s"])
    far = {"kind": "foundry", "name": f"{NAME}@test_branch"}
    s.until(lambda: "from the test" in ask("file", "file_read", {"input": {"path": "one.txt", "root": far}})["content"])
    s.picture("foundry_file")


def save_bytes(s):
    """What is no text comes out as it is: saved on this computer, and put in a scratchpad again, over nothing that is there."""
    there, more = [os.path.expanduser(f"~/Downloads/{NAME}{n}") for n in (".bin", " (2).bin")]
    for f in (there, more): assert not os.path.exists(f), f
    pad = os.path.expanduser(f"~/hero/var/scratchpads/{NAME}/{NAME}.bin")
    try:
        s.wait("This file is binary", find="binary")
        s.press("Save a copy")
        s.until(lambda: os.path.exists(there) and os.path.getsize(there) == len(BYTES), 20)
        assert open(there, "rb").read() == BYTES
        s.press("Scratchpads")
        s.ui("ui_click", on=s.wait(rf'^(\w+)\s+text "{NAME}"', find=NAME)[1])
        os.remove(pad)
        s.write("Path of a file", there)
        s.press("Upload files")
        s.until(lambda: os.path.exists(pad), 20)
        assert open(pad, "rb").read() == BYTES
        open(pad, "wb").write(b"mine\0")
        s.press("Upload files")
        s.wait(f"Replace {NAME}.bin", find="Replace")
        assert open(pad, "rb").read() == b"mine\0", "an upload went over a file without a question"
        s.picture("replace")
        s.press("Replace", last=True)
        s.until(lambda: open(pad, "rb").read() == BYTES, 20)
    finally:
        for f in (there, more):
            if os.path.exists(f): os.remove(f)


def link(s):
    """A link of a page goes to the file it names."""
    s.wait("code editor", find="code editor")
    s.ui("ui_click", on=s.wait(r'^(\w+)\s+button "" = "Preview"', find="Preview")[1])
    s.ui("ui_click", on=s.wait(r'^(\w+)\s+(?:link|button|text) "the other', find="the other")[1])
    s.wait("kept.txt", find="Close kept.txt")


def discard(s):
    """A file that was never committed is said to be deleted; against another commit nothing can be discarded."""
    s.press("[^\"]*made.txt[^\"]*", find="made.txt")
    s.press("Delete file…")
    s.wait("never committed", find="never committed")
    s.picture("discard")
    s.press("Cancel")
    assert os.path.exists(f"{REPO}/made.txt")
    s.press("[^\"]*kept.txt[^\"]*", find="kept.txt")
    s.press("Discard file…")
    s.wait("last commit", find="last commit")
    s.press("Discard file", last=True)
    s.until(lambda: git("status", "--porcelain").split() == ["A", "made.txt", "M", "other.txt"])


def undo(s):
    """Each file has its own undo: after another one was shown, and after the page was left."""
    def back():
        s.ui("ui_click", on=s.wait(r'^(\w+)\s+\w[^"]*"[^"]*code editor', find="code editor")[1])
        key(s, "Mod+z")
    s.press("kept.txt[^\"]*", find="kept.txt")
    s.wait("code editor", find="code editor", seconds=20)
    s.type_in("code editor", "K")
    s.press("other.txt[^\"]*", find="other.txt")
    s.wait("Close other.txt", find="Close other.txt")
    time.sleep(1)
    s.type_in("code editor", "O")
    s.ui("ui_click", on=s.wait(r'^(\w+)\s+button "● kept.txt', find="● kept.txt")[1])
    time.sleep(1)
    back()
    s.gone("● kept.txt")
    s.wait("● other.txt", find="other.txt")
    s.ui("ui_click", on=s.wait(r'^(\w+)\s+button "● other.txt', find="● other.txt")[1])
    time.sleep(1)
    key(s, "Mod+s")
    s.gone("● other.txt")
    assert open(f"{REPO}/other.txt").read().endswith("O")
    s.press("Search", find="Search")
    s.wait("Regular expression", find="Regular expression")
    s.press("Editor", find="Editor")
    s.write("Pick", NAME)
    s.ui("ui_key", keys=["Enter"])
    s.ui("ui_click", on=s.wait(r'^(\w+)\s+button "other.txt', find="other.txt", seconds=20)[1])
    s.wait("code editor", find="code editor", seconds=20)
    time.sleep(1)
    back()
    s.wait("● other.txt", find="● other.txt")
    s.picture("undo")


def one_text(s):
    """The editor shows what would be saved: after Cancel, and after another program wrote the file."""
    shows = lambda t: s.until(lambda: s.editors() == [t])
    shows("one\\n")
    s.type_in("code editor", "typed")
    shows("one\\ntyped")
    s.press("Cancel")
    shows("one\\n")
    open(f"{REPO}/small.txt", "w").write("two\n")
    s.ui("ui_key", keys=["cmd+r" if MOD == "super" else "ctrl+r"])
    shows("two\\n")


def no_status(s):
    """Without the git status nothing can be discarded: it alone says that a staged new file would be deleted."""
    s.press("[^\"]*made.txt[^\"]*", find="made.txt")
    m = s.wait(r'button "(Delete|Discard) file…".*', find="file…")[0]
    assert "disabled" in m, "a discard without knowing what it does: " + m
    s.picture("no_status")
    git("config", "--unset", "status.renames")
    s.press("Try again")
    s.press("Delete file…")
    s.wait("never committed", find="never committed")
    s.press("Cancel")


def other_repo(s):
    """Source control is of one repository: the message asks before it goes, and nothing of the first is in the second."""
    s.wait("Discard the changes in kept.txt", find="Discard the changes in kept")
    s.write("Commit message", "test of the first")
    s.write("Pick|" + NAME, OTHER)
    s.ui("ui_key", keys=["Enter"])
    s.wait("not used yet", find="not used yet")
    s.picture("other_repo")
    s.press("Leave.*", find="Leave")
    s.wait("No changes|Changed 0", find="Changed 0")
    s.gone("Discard the changes in kept.txt")
    assert "test of the first" not in s.ui("ui_elements")
    assert "zebra_in_the_test" in open(f"{REPO}/kept.txt").read()


def typed_on(s):
    """What is typed while a commit runs stays; what was committed is cleared."""
    hook = f"{REPO}/.git/hooks/pre-commit"
    os.makedirs(os.path.dirname(hook), exist_ok=True)
    # The commit waits for us, not for a clock: on a busy computer the typing came after it. At most a minute.
    open(hook, "w").write("#!/bin/sh\nfor i in $(seq 600); do [ -e .git/test_go ] && exit 0; sleep 0.1; done\n")
    os.chmod(hook, 0o755)
    s.write("Commit message", "test one")
    s.press("Commit, not pushed")
    s.type_in("test one", " and the next")
    s.wait("test one and the next", find="and the next")
    assert git("log", "-1", "--format=%s").strip() != "test one", "the commit did not wait"
    open(f"{REPO}/.git/test_go", "w").close()
    s.until(lambda: git("log", "-1", "--format=%s").strip() == "test one", 15)
    s.wait("Committed as", find="Committed as")
    s.wait("test one and the next", find="and the next")


def delete(s):
    """A clone is deleted only with its name typed, and with what is only here in view: also of a branch that follows nothing."""
    s.press(f"Run on {NAME}")
    s.press("Delete clone…")
    s.wait("Commits only here", find="only here", seconds=30)
    s.wait("2: ", find="2: ")
    s.wait("test side", find="test side")
    s.picture("delete")
    s.press("Delete clone")
    time.sleep(1)
    assert os.path.exists(REPO), "deleted without its name"
    s.write(NAME, NAME)
    s.press("Delete clone")
    s.until(lambda: not os.path.exists(REPO))


def delete_pushed(s):
    """What the forge has is not counted; what follows nothing is."""
    s.press(f"Run on {NAME}")
    s.press("Delete clone…")
    s.wait(r'"1: test side"', find="test side", seconds=30)
    s.picture("delete_pushed")
    s.press("Cancel")
    assert os.path.exists(REPO)


FORGE = os.path.expanduser(f"~/hero/var/{NAME}.git")
def forge(*args): return subprocess.run(["git", "-C", FORGE, *args], check=True, capture_output=True, text=True).stdout.strip()


def pushes(s):
    """Against a Forge that is a folder: a refused push keeps its message, and the same one goes through afterwards, over nothing of another."""
    # lab pushes to a folder without its hooks, so the folder takes nothing.
    closed = [f"{FORGE}/refs/heads", f"{FORGE}/objects"]
    for d in closed: os.chmod(d, 0o555)
    there = forge("rev-parse", "development")
    s.type_in("Commit message", "test message kept")
    s.press("Commit and push…")
    s.press("Commit and push 2 files")
    s.wait("Commit and push of", find="Commit and push of")
    s.picture("push_runs")
    m = s.wait(r'button "Commit and push…".*')[0]
    assert "disabled" in m, "a second push can be started: " + m
    s.wait("failed", find="failed", seconds=150)
    s.picture("push_refused")
    assert forge("rev-parse", "development") == there
    s.wait("test message kept", find="test message kept")
    assert len(jobs("push:")) == 1, jobs("push:")
    # Now the other side is ahead, in another file.
    for d in closed: os.chmod(d, 0o755)
    theirs("theirs.txt", "theirs\n")
    open(f"{REPO}/kept.txt", "a").write("more\n")
    s.press("Close the job")
    s.press("Refresh the source control")
    s.press("Commit and push…", seconds=20)
    s.press("Commit and push 1 file")
    s.until(lambda: "test message kept" in forge("log", "--format=%s", "development"), 150)
    assert "theirs.txt" in forge("ls-tree", "--name-only", "development"), "a push went over the work of another"
    s.gone("test message kept\"? *at", 20)
    s.picture("push_done")


def pulls(s):
    """Where both changed the same lines a model merges, as the question says. What was here is in the history whatever it makes of it."""
    theirs("kept.txt", "theirs\n")
    s.press("Pull…")
    s.wait("a model merges", find="a model merges")
    s.press("Pull", last=True)
    s.wait("Pull of", find="Pull of")
    s.wait("succeeded|failed", find="ed", seconds=400)
    s.picture("pull_conflict")
    assert any("zebra_in_the_test" in git("show", f"{c}:kept.txt") for c in git("log", "--format=%H").split()), "what was here is lost"
    assert "zebra_in_the_test" in open(f"{REPO}/other.txt").read()
    assert forge("log", "--format=%s", "development").split("\n")[0] == "theirs", "a pull pushed"


def theirs(file, text):
    """Another person changes `file` on the Forge."""
    other = FORGE + "_other"
    subprocess.run(["git", "clone", "-q", FORGE, other], check=True, capture_output=True)
    try:
        open(f"{other}/{file}", "w").write(text)
        for a in (["add", "-A"], ["-c", "user.name=other", "-c", "user.email=other@example.org", "commit", "-qm", "theirs"], ["push", "-q"]): subprocess.run(["git", "-C", other, *a], check=True, capture_output=True)
    finally: shutil.rmtree(other)


def jobs(op): return [j for j in ask("job", "list", {"input": {"limit": 50}}) if j.get("name") == op + NAME]


def key(s, k): s.ui("ui_key", keys=[k.replace("Mod", MOD)])


def keys(s):
    """Full screen, the files away, the slim bar on another screen too, and a Markdown page beside its code."""
    s.wait("code editor", find="code editor", seconds=20)
    s.wait('"FILES"', find="FILES")
    key(s, "Mod+shift+b")
    s.gone('"FILES"')
    key(s, "Mod+shift+b")
    s.wait('"FILES"', find="FILES")
    key(s, "Mod+shift+v")
    s.wait("the other file", find="the other file")
    s.wait("code editor", find="code editor")
    s.picture("beside")
    key(s, "Mod+shift+v")
    s.gone('code editor"')
    key(s, "Mod+e")
    s.wait("code editor", find="code editor")
    key(s, "Mod+shift+f")
    s.gone('"FILES"')
    s.gone('"Overview"')
    s.picture("wide")
    key(s, "Mod+shift+f")
    s.wait('"Overview"', find="Overview")
    key(s, "Mod+b")
    s.gone('"Overview"')
    s.press("Changes")
    s.wait("Commit and push", find="Commit and push", seconds=20)
    assert '"Overview"' not in s.ui("ui_elements"), "the slim bar is gone on another screen"
    s.picture("slim")
    s.press("Show navigation")
    s.wait('"Overview"', find="Overview")


def folder_up(s):
    """Cmd+Up goes one folder up."""
    s.wait(NAME, find=NAME, seconds=20)
    s.wait(f"{NAME}.bin", find=f"{NAME}.bin")
    key(s, "Mod+Up")
    s.gone(f"{NAME}.bin", 10)


def open_work(s):
    """A repository with work that is only here is on the first page; the Hero's load is drawn."""
    s.wait("Your open work", find="Your open work", seconds=20)
    s.wait("CPU, over the same time", find="CPU, over", seconds=40)
    s.picture("open_work")


def new_context(s):
    """A new context has nothing of the one before."""
    s.press("New context")
    s.press("Rust|Markdown|Docs|Blood", seconds=15)
    s.picture("kinds")
    s.press("New context")
    s.press("Discard")
    time.sleep(1)
    s.picture("new_context")
    m = [l for l in s.ui("ui_elements").splitlines() if re.search(r'"Show every|text field', l)]
    assert not any('= "' in l and "ext" in l.lower() for l in m), m


def model(s):
    """What a model writes goes into the editor as text that is not saved, and the file stays as it is."""
    file = f"{REPO}/oschemas/test/schema.oschema"
    was = open(file).read()
    s.wait("NoSuchType", find="NoSuchType", seconds=20)
    s.press("[^\"]*model[^\"]*", find="model")
    s.ui("ui_click", on=s.wait(r'^(\w+)\s+\w[^"]*"[^"]*a struct TestItem', find="a struct TestItem")[1])
    s.ui("ui_type", text="Replace NoSuchType with str. Change nothing else.")
    s.press("Draft")
    for _ in range(120):
        t = s.ui("ui_elements")
        if re.search(r'button "Put it in the editor"(?!.*disabled)', t) or "did not answer" in t: break
        time.sleep(1)
    s.picture("model")
    if "did not answer" in t:
        assert open(file).read() == was
        return print("     no model answers on this Hero: only that is seen")
    s.press("Put it in the editor")
    s.until(lambda: len(s.editors()) == 1 and "other: str" in s.editors()[0])
    assert "disabled" not in s.wait(r'button "Save".*')[0]
    assert open(file).read() == was, "the file was written before one saved it"
    s.picture("model_in")


def skill(s):
    """To look at a skill in the editor asks nothing when one leaves; a change does. Nothing is saved."""
    s.press("Edit", seconds=20)
    s.wait("code editor", find="code editor")
    s.press("Scratchpads")
    time.sleep(2)
    assert "is not saved" not in s.ui("ui_elements"), "a question though nothing was typed"
    s.press("Skills")
    s.press("Scratchpads")


def lookup(s):
    """A type is found by a part of its name, with what it is."""
    s.ui("ui_click", on=s.wait(r'^(\w+)\s+\w[^"]*"[^"]*Look up a type', find="Look up a type", seconds=20)[1])
    s.ui("ui_type", text="thin")
    s.wait('"[^"]*Thing[^"]*"', find="Thing")
    s.wait("Go to it", find="Go to it")
    s.picture("lookup")


def compared(s):
    """Beside another branch nothing can be discarded: that would go to another text than the one shown."""
    s.press("[^\"]*kept.txt[^\"]*", find="kept.txt", seconds=20)
    s.wait("changed|@@", seconds=20)
    time.sleep(1)
    t = s.ui("ui_elements")
    assert "Discard" not in t and "Delete file" not in t, t
    s.picture("compared")


def folder(s):
    """To delete a folder says how many files go, and names what was typed in it and not saved."""
    s.type_in("code editor", "typed")
    s.wait("● ", find="page.md")
    s.press("docs[^\"]*", find="docs", button="right")
    s.press("Delete[^\"]*", find="Delete")
    s.wait("2 files", find="2 files", seconds=20)
    s.wait("Not saved", find="Not saved")
    s.picture("folder")
    s.press("Cancel")
    assert os.path.exists(f"{REPO}/docs/page.md")


def auto(s):
    """The settings are read where they are shown; without them nothing can be run. Nothing is run or changed."""
    try: ask("system", "autoupdate_get")
    except RuntimeError:
        s.wait("could not be read", find="could not be read", seconds=30)
        assert "Run now" not in s.ui("ui_elements")
        return print("     this server has no auto-update yet: only that is seen")
    s.wait("Run now", find="Run now", seconds=30)
    s.picture("auto")


def script(s):
    """A script runs, and its output is there."""
    s.ui("ui_click", on=s.wait(r'^(\w+)\s+group "Text, code editor"', find="code editor")[1])
    s.ui("ui_type", text=f"echo {NAME}_$((40 + 2))")
    s.press("Run")
    s.wait(f"{NAME}_42", find=f"{NAME}_42")
    s.picture("script")


def main():
    hnav, pictures = [*sys.argv[1:], *[os.path.expanduser("~/hero/bin/hnav"), ""][len(sys.argv) - 1:]]
    bad = 0
    with Ui() as ui:
        for name, page, use in [c for c in [("files", f"editor?pad={NAME}", files), ("server", "mcps", server), ("paste", "mcps", paste), ("source", f"editor?repo={NAME}", source), ("search", f"search?repo={NAME}", search), ("schema", f"schemas?file={NAME}/oschemas/test/schema.oschema", schema), ("clones", "repos", clones), ("drive", f"drives?drive=scratchpads&path={NAME}", drive), ("script", "run", script), ("foundry", "foundry", foundry), ("context", "contexts", context), ("big", f"editor?pad={NAME}", big), ("save_bytes", f"editor?pad={NAME}&file={NAME}.bin", save_bytes), ("link", f"editor?repo={NAME}&file=docs/page.md", link), ("discard", f"changes?repo={NAME}", discard), ("undo", f"editor?repo={NAME}", undo), ("one_text", f"editor?repo={NAME}&file=small.txt", one_text), ("no_status", f"changes?repo={NAME}", no_status), ("other_repo", f"editor?repo={NAME}", other_repo), ("typed_on", f"editor?repo={NAME}", typed_on), ("delete", f"repo?name={NAME}", delete), ("delete_pushed", f"repo?name={NAME}", delete_pushed), ("pushes", f"editor?repo={NAME}", pushes), ("pulls", f"editor?repo={NAME}", pulls), ("keys", f"editor?repo={NAME}&file=docs/page.md", keys), ("folder_up", f"drives?drive=scratchpads&path={NAME}", folder_up), ("open_work", "main", open_work), ("new_context", "contexts", new_context), ("model", f"schemas?file={NAME}/oschemas/test/schema.oschema", model), ("skill", "skill?name=blood", skill), ("lookup", f"schemas?file={NAME}/oschemas/test/schema.oschema", lookup), ("compared", f"changes?repo={NAME}&vs=origin/side", compared), ("folder", f"editor?repo={NAME}&file=docs/page.md", folder), ("auto", "service?tab=auto", auto)] if not ONLY or c[0] in ONLY]:
            ask("scratchpad", "create", {"input": {"name": NAME}})
            ask("mcp", "add", {"input": {"name": NAME, "transport": "stdio", "command": "true", "args": ["-y", "two words"], "env": {k: "test" for k in "ABCDE"}, "url": "", "headers": {}, "description": "", "tags": [], "enabled": False}})
            repository()
            try:
                put("one.txt", "first\n")
                put("two.txt", "second\n")
                put("half.txt", HALF)
                open(os.path.expanduser(f"~/hero/var/scratchpads/{NAME}/{NAME}.bin"), "wb").write(BYTES)
                if name in ("pushes", "pulls"):
                    subprocess.run(["git", "init", "-q", "--bare", "-b", "development", FORGE], check=True)
                    git("remote", "add", "origin", FORGE)
                    git("push", "-q", "-u", "origin", "development")
                if name == "compared": git("update-ref", "refs/remotes/origin/side", "HEAD")
                if name in ("link", "folder", "keys"):
                    os.mkdir(f"{REPO}/docs")
                    open(f"{REPO}/docs/page.md", "w").write("# Page\n\nSee [the other file](../kept.txt).\n")
                    open(f"{REPO}/docs/more.md", "w").write("more\n")
                if name == "one_text": open(f"{REPO}/small.txt", "w").write("one\n")
                if name == "no_status": git("config", "status.renames", "bogus")
                if name == "other_repo": subprocess.run(["git", "clone", "-q", REPO, os.path.expanduser(f"~/hero/code/{OTHER}")], check=True)
                if name in ("discard", "no_status"):
                    open(f"{REPO}/made.txt", "w").write("never committed\n")
                    git("add", "made.txt")
                if name in ("delete", "delete_pushed"):
                    git("stash")
                    if name == "delete_pushed": git("update-ref", "refs/remotes/origin/development", "HEAD")
                    git("switch", "-q", "-c", "side")
                    open(f"{REPO}/side.txt", "w").write("side\n")
                    git("add", "-A")
                    git("commit", "-q", "-m", "test side")
                if name in ("discard", "no_status", "other_repo", "delete"): [ask(d, "list", {"input": i}) for d, i in (("code", {"force": True}), ("dav", {"category": "repos", "force": True}))]
                open(os.path.expanduser(f"~/hero/var/scratchpads/{NAME}/big.txt"), "w").write(LARGE)
                s = Screen(ui, hnav, page, pictures)
                try: use(s)
                except BaseException:
                    s.picture(f"{name}_failed")
                    raise
                finally: ui("ui_stop", window=NAME)
                print("ok  ", name)
            except Exception:
                bad += 1
                print("BAD ", name)
                traceback.print_exc()
            finally:
                ask("scratchpad", "delete", {"name": NAME})
                ask("mcp", "delete", {"name": NAME})
                shutil.rmtree(REPO, ignore_errors=True)
                shutil.rmtree(os.path.expanduser(f"~/hero/code/{OTHER}"), ignore_errors=True)
                for d in ("refs/heads", "objects"):
                    if os.path.exists(f"{FORGE}/{d}"): os.chmod(f"{FORGE}/{d}", 0o755)
                shutil.rmtree(FORGE, ignore_errors=True)
                if any(r["name"] == NAME for r in (ask("server", "server_list_repositories", service="blood_foundry") if name == "foundry" else [])): ask("server", "server_delete_repository", {"repo_name": NAME}, "blood_foundry")
                for c in ask("context", "context_list_full"):
                    if c["name"] == NAME: ask("context", "context_delete", {"sid": c["sid"]})
                old = [j["sid"] for j in ask("job", "list", {"input": {"limit": 50}}) if NAME in (j.get("script") or "")]
                if old: ask("job", "delete", {"ids": old})
    sys.exit(bad > 0)


if __name__ == "__main__": main()
