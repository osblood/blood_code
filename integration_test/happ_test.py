#!/usr/bin/env python3
"""The Code happ in this repo on the real blood_code of this Hero, in a window that is not on the screen: no screen of it loses data.

    happ_test.py [HNAV] [FOLDER]     FOLDER: where pictures go

It makes a scratchpad, an MCP server, a repository in the code folder and a job, all with the name test_code_happ, and takes them away again.
"""
import http.client, json, os, re, shutil, socket, subprocess, sys, time, traceback

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, (os.environ.get("BLOOD_LIB") or os.path.expanduser("~/hero/code/blood_lib")) + "/testing")
from blood_ui import Ui

HAPP = f"{ROOT}/services/hero_code/happs2/code"
NAME = "test_code_happ"
ONLY = os.environ.get("ONLY", "").split()
MOD = "super" if sys.platform == "darwin" else "ctrl"
REPO = os.path.expanduser(f"~/hero/code/{NAME}")
PAD = {"kind": "scratchpad", "name": NAME}


class Router(http.client.HTTPConnection):
    def connect(self):
        self.sock = socket.socket(socket.AF_UNIX)
        self.sock.settimeout(20)
        self.sock.connect(os.path.expanduser("~/hero/var/sockets/local/hero_router/rpc.sock"))


def ask(domain, method, params={}):
    c = Router("local")
    c.request("POST", f"/local/blood_code/api/{domain}/rpc", json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params}), {"Content-Type": "application/json"})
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
            m = re.search(what, t, re.M)
            if m: return m
            time.sleep(0.1)
        raise AssertionError(f"{what} is not in\n" + "\n".join(x for x in t.splitlines() if 'group ""  at' not in x))

    def press(self, label, find="", **how): self.ui("ui_click", on=self.wait(rf'^(\w+)\s+button "{label}"', find=find or "")[1], **how)

    def write(self, label, text):
        self.ui("ui_click", on=self.wait(rf'^(\w+)\s+text field "{label}', find="")[1])
        self.ui("ui_key", keys=["ctrl+a"])
        self.ui("ui_type", text=text)

    def type_in(self, word, text):
        """At the end of the text in the editor that has `word`."""
        self.ui("ui_click", on=self.wait(rf'^(\w+)\s+(?:group|text field) .*{word}', find=word)[1])
        self.ui("ui_key", keys=["super+Down" if MOD == "super" else "ctrl+End"])
        self.ui("ui_type", text=text)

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
    s.write("What it is for", "changed")
    s.press("Save")
    s.until(lambda: entry().get("description") == "changed")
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
    """From a folder of a drive into the editor."""
    s.press("[^\"]*one.txt[^\"]*", find="one.txt")
    s.wait("first", find="first")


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
        for name, page, use in [c for c in [("files", f"editor?pad={NAME}", files), ("server", "mcps", server), ("paste", "mcps", paste), ("source", f"editor?repo={NAME}", source), ("search", f"search?repo={NAME}", search), ("schema", f"schemas?file={NAME}/oschemas/test/schema.oschema", schema), ("clones", "repos", clones), ("drive", f"drives?drive=scratchpads&path={NAME}", drive), ("script", "run", script)] if not ONLY or c[0] in ONLY]:
            ask("scratchpad", "create", {"input": {"name": NAME}})
            ask("mcp", "add", {"input": {"name": NAME, "transport": "stdio", "command": "true", "args": ["-y", "two words"], "env": {k: "test" for k in "ABCDE"}, "url": "", "headers": {}, "description": "", "tags": [], "enabled": False}})
            repository()
            try:
                put("one.txt", "first\n")
                put("two.txt", "second\n")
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
                shutil.rmtree(REPO)
                old = [j["sid"] for j in ask("job", "list", {"input": {"limit": 50}}) if NAME in (j.get("script") or "")]
                if old: ask("job", "delete", {"ids": old})
    sys.exit(bad > 0)


main()
