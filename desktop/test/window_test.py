#!/usr/bin/env python3
"""The main work in the window, on the real blood_code of this Hero, in a window that is not on the screen.

    window_test.py PROGRAM [FOLDER]     FOLDER: where pictures go

It makes a repository in the code folder, a job, a server, a context and a scratchpad whose names start with test_, and
takes them away again.
"""
import json, os, re, shutil, subprocess, sys, time, traceback
from concurrent.futures import ThreadPoolExecutor

LIB = os.environ.get("BLOOD_LIB") or os.path.expanduser("~/hero/code/blood_lib")
sys.path.insert(0, f"{LIB}/testing")
from blood_ui import Ui

WINDOW = "test_code_app"
PAGES = ["Today", "Repositories", "IDE", "Diffs", "Search", "Skills", "MCPs", "Contexts", "Books", "Scratchpads", "WebDAV", "Schemas", "Terminal", "Jobs", "Logs", "Docs", "System"]


def command(program, poll=0):
    # Without its clock a window is at rest at once, and a test need not wait a second after each click.
    # The theme that somebody chose is not read and not changed.
    return ["/usr/bin/env", "CODE_PREFS=/dev/null", f"CODE_POLL={poll}", os.path.abspath(program)]


class Window:
    def __init__(self, ui, pictures, name=""): self.ui, self.pictures, self.name, self.n = ui, pictures, name, 0

    def all(self): return self.ui("ui_elements")

    def find(self, role, label, last=False):
        """The id and the place of an element whose label starts like this."""
        hits = re.findall(rf'^(\w+)\s+{role} "(?:[^"]*" = ")?{re.escape(label)}.*?  at (-?\d+),(-?\d+) size (\d+)x(\d+)', self.all(), re.M)
        assert hits, f"no {role} {label!r} in\n{self.all()}"
        return hits[-1 if last else 0]

    def click(self, label, role="button", last=False): self.ui("ui_click", on=self.find(role, label, last)[0])

    def write(self, label, text):
        self.click(label, "text field")
        self.ui("ui_type", text=text)

    def sees(self, *texts):
        for t in texts: assert t in self.all(), f"{t!r} is not in\n{self.all()}"

    def lacks(self, text): assert text not in self.all(), f"{text!r} is still there"

    def picture(self, name):
        self.n += 1
        if self.pictures: open(f"{self.pictures}/{self.name}{self.n:02}_{name}.png", "wb").write(self.ui.picture("ui_screenshot"))

    def key(self, *keys): self.ui("ui_key", keys=list(keys))

    def waits(self, text, seconds=30):
        """For what hero_proc does: the clock of the window asks for it."""
        end = time.time() + seconds
        while text not in self.all():
            assert time.time() < end, f"{text!r} did not come in {seconds} seconds:\n{self.all()}"
            # Time goes on in a window that is not on the screen only while it is used.
            self.key("shift+F5")

    def palette(self, wanted):
        self.key("cmd+k")
        self.ui("ui_type", text=wanted)
        self.key("Enter")


CODE = os.environ.get("PATH_CODE") or os.path.expanduser("~/hero/code")
REPO = f"test_window_{os.getpid()}"
DRIVE = f"test_drive_{os.getpid()}"
FAR = f"test_far_{os.getpid()}"
FOLDER = f"{CODE}/{REPO}"
PADS = os.path.join(os.environ.get("PATH_VAR") or os.path.expanduser("~/hero/var"), "scratchpads")


def git(*args): return subprocess.run(["git", "-C", FOLDER, *args], check=True, capture_output=True, text=True).stdout.strip()


def make_repo():
    """A repository without an origin: nothing of it can leave this machine."""
    os.mkdir(FOLDER)
    git("init", "-q", "-b", "development")
    open(f"{FOLDER}/README.md", "w").write("# A test\n\nOf the window of blood_code.\n")
    open(f"{FOLDER}/lines.txt", "w").write("".join(f"line {i}\n" for i in range(1, 41)))
    git("add", "-A")
    git("commit", "-q", "-m", "first")


def repository(w):
    w.click("Repositories")
    w.write("Filter repos…", REPO)
    w.sees(REPO)
    w.picture("repos")
    # A branch, there and back.
    w.click("development")
    w.click("New branch")
    w.write("Name", "test_side")
    w.key("Enter")
    w.sees("Delete test_side" if git("branch", "--show-current") != "test_side" else "test_side")
    assert git("branch", "--show-current") == "test_side", "a new branch is the one to work on"
    w.picture("branches")
    w.click("Switch")
    assert git("branch", "--show-current") == "development"
    w.click("Delete test_side")
    w.click("Delete", last=True)
    w.lacks("Delete test_side")
    # Tags.
    w.click("More", last=True)
    w.click("Tags")
    w.write("Tags, with commas", "test_tag")
    w.key("Enter")
    w.sees("test_tag")
    w.picture("row")


def files(w):
    w.palette(REPO)
    w.sees("File README.md", "File lines.txt")
    # A new file is made, written and saved.
    w.click("New file")
    w.write("Path in the repository", "src/hello.py")
    w.key("Enter")
    w.click("Text of hello.py", "group")
    w.ui("ui_type", text='print("hello test")')
    w.picture("write")
    w.key("cmd+s")
    w.sees("hello.py is saved")
    assert open(f"{FOLDER}/src/hello.py").read() == 'print("hello test")'
    # What another program wrote is not written over.
    w.click("Edit", last=True)
    w.click("Text of hello.py", "group")
    w.ui("ui_type", text="# mine")
    open(f"{FOLDER}/src/hello.py", "w").write("theirs\n")
    w.key("cmd+s")
    w.sees("was changed by another program")
    assert open(f"{FOLDER}/src/hello.py").read() == "theirs\n"
    w.click("Cancel")
    markdown(w)
    # Committed: with nothing of others, and without a push.
    w.write("Commit message…", "test: a file")
    w.click('Commit"')
    w.sees("Committed as")
    assert git("log", "-1", "--format=%s") == "test: a file" and git("status", "--porcelain") == ""
    w.click("File README.md")
    w.picture("paper")


def markdown(w):
    """Written at the left, read at the right, in the whole window."""
    before = open(f"{FOLDER}/README.md").read()
    w.click("File README.md")
    # It opens side by side: the text, and its page.
    w.find("group", "Text of README.md")
    w.sees("Of the window of blood_code")
    w.key("cmd+b")
    w.lacks('text "Repositories"')
    w.key("cmd+shift+b")
    w.lacks("File README.md")
    w.picture("slim")
    w.key("cmd+shift+b")
    w.key("cmd+b")
    w.sees('text "Repositories"', "File README.md")
    w.key("cmd+shift+f")
    w.lacks("Commit message")
    w.click("Text of README.md", "group")
    w.key("cmd+Down")
    w.ui("ui_type", text="\n## Written now\n\nWith a **bold** word.\n\n```rust\nfn main() {}\n")
    w.sees("Written now", "bold")
    w.picture("both_full")
    w.key("cmd+s")
    w.sees("README.md is saved")
    assert open(f"{FOLDER}/README.md").read() == before + "\n## Written now\n\nWith a **bold** word.\n\n```rust\nfn main() {}\n"
    w.key("Escape")
    w.sees("Commit message")
    w.key("cmd+shift+v")
    w.lacks("Text of README.md")
    w.picture("page")
    alone(w)


def alone(w):
    """The same file in a window of its own, as `Open in its own window` starts it."""
    window = f"{WINDOW}_alone"
    file = json.dumps({"kind": "repo", "name": REPO, "path": "README.md", "look": "both"})
    with Ui() as ui:
        ui("ui_start", window=window, command=[*command(sys.argv[1]), "--file", file])
        try:
            one = Window(ui, w.pictures, "alone")
            one.sees("Written now", "Text of README.md")
            one.lacks("Repositories")
            # The key goes to the field, without the mouse.
            one.key("cmd+e")
            ui("ui_type", text="Alone. ")
            one.key("cmd+s")
            one.picture("alone")
            assert open(f"{FOLDER}/README.md").read().startswith("Alone. # A test")
        finally: ui("ui_stop", window=window)


def differences(w):
    lines = open(f"{FOLDER}/lines.txt").read().split("\n")
    lines[1], lines[35] = "line two", "line thirty-six"
    open(f"{FOLDER}/lines.txt", "w").write("\n".join(lines))
    open(f"{FOLDER}/loose.txt", "w").write("not in git\n")
    w.click("Diffs")
    w.write("Repository", REPO)
    w.key("Enter")
    w.click("Change lines.txt")
    w.sees('"two"', '"thirty-six"')
    w.picture("diffs")
    # One hunk goes back and the other stays.
    w.click("Discard this hunk")
    w.click("Discard", last=True)
    w.lacks('"two"')
    now = open(f"{FOLDER}/lines.txt").read()
    assert "line 2\n" in now and "line thirty-six" in now, now
    w.click("Change loose.txt")
    w.click("Discard file")
    w.click("Discard", last=True)
    assert not os.path.exists(f"{FOLDER}/loose.txt")
    w.click("Commit test: a file")
    w.sees("src")
    w.picture("commit")


def finding(w):
    w.click("Search", last=False)
    w.write("Search in all files…", "line thirty-six")
    w.write("Files, such as", "lines.txt")
    w.key("Enter")
    w.sees(REPO, "1 hit")
    w.picture("search")
    w.click("lines.txt line 36")
    w.sees("Show the 24 lines above", "thirty-six")
    w.picture("hit")


def running(w):
    w.click("Terminal")
    w.write("lab repo list", f"echo {REPO}; sleep 1; echo end_$((40+2))")
    w.key("cmd+Enter")
    w.waits("end_42")
    w.waits("succeeded")
    w.picture("terminal")
    w.click("Open in Jobs")
    w.sees("Copy ID", "end_42")
    w.picture("job")
    w.click("Remove")
    w.click("Remove", last=True)
    w.lacks("end_42")


def experts(w):
    w.click("Skills")
    w.write("Filter skills…", "hero_code")
    w.click("Skill hero_code")
    w.picture("skill")
    w.click("MCPs")
    w.click("New server")
    w.write("Name", REPO)
    w.write("Command with its arguments", "/bin/echo hello")
    w.picture("mcp_new")
    w.click("Save")
    w.sees(REPO, "/bin/echo hello")
    w.click("Test")
    w.picture("mcp")
    w.click(f"Remove {REPO}")
    w.click("Remove", last=True)
    w.lacks("/bin/echo hello")
    w.click("Contexts")
    w.click("New context")
    w.write("Filter; Enter finds", REPO)
    w.click(f"Open folder {REPO}")
    # The whole folder, and one file of it out again: the others stay.
    w.click(f"Tick {REPO}", "switch")
    w.sees("tokens", "TICKED 1")
    w.click(f"Tick {REPO}/lines.txt", "switch")
    w.sees(f"Take out {REPO}/README.md")
    w.lacks(f"Take out {REPO}/lines.txt")
    w.picture("context_tree")
    w.write("Name", REPO)
    w.click("Docs", last=True)
    w.sees("1 file ")
    w.click("Save")
    w.sees(f"Context {REPO}", f"{REPO} is saved")
    w.click("Preview")
    w.sees("Of the window of blood_code")
    w.lacks("line 12")
    w.picture("context")
    w.click(f"Delete {REPO}")
    w.click("Delete", last=True)
    w.lacks(f"Context {REPO}")


def content(w):
    w.click("Scratchpads")
    w.click("New scratchpad")
    w.write("Name", REPO)
    w.key("Enter")
    w.sees(f"Scratchpad {REPO}")
    w.picture("pad")
    w.click("Delete the scratchpad")
    w.click("Delete", last=True)
    w.lacks(f"Scratchpad {REPO}")
    w.click("Schemas")
    w.write("Filter schemas…", "scratchpad")
    w.click("Schema scratchpad of hero_code")
    w.sees("Outline")
    w.picture("schema")
    w.click("Books")
    w.write("Filter…", "/hero_code/docs")
    w.click("Collection ")
    w.picture("book")


def drives(w):
    """The page WebDAV: into a folder, deeper, back, and a file that is read and written there."""
    pad = os.path.join(PADS, f"{DRIVE}")
    os.makedirs(os.path.join(pad, "one/two/three"))
    note = os.path.join(pad, "one/two/three/note.txt")
    with open(note, "w") as f: f.write("deep down\n")
    with open(os.path.join(pad, "one/.quiet"), "w") as f: f.write("x")
    try:
        w.click("WebDAV")
        w.sees("Drive Repositories", "Drive Scratchpads", "Drive Collections", "Folder blood_code")
        # Closing it ends its address, so a drive that somebody has open is left alone.
        if "Open the network drive" in w.all():
            w.click("Open the network drive")
            w.sees("Copy the address", "Close the drive")
            w.picture("open")
            w.click("Close the drive")
            w.click("Close it")
            w.sees("Open the network drive")
        w.click("Drive Collections")
        w.click("Folder docs")
        w.picture("collections")
        w.click("Drive Repositories")
        w.write("Filter…", "blood_code")
        w.click("Folder blood_code")
        w.sees("Folder server", "File Makefile")
        w.lacks("File .gitignore")
        w.picture("repository")
        w.click("Folder server")
        w.click("Folder gen")
        w.sees("File vfs_api.blood")
        w.click("server")
        w.sees("File vfs_live.blood")
        w.click("Up")
        w.sees("Folder server")
        w.click("File README.md")
        w.sees("Side by side")
        w.picture("beside")
        w.click("Drive Scratchpads")
        w.write("Filter…", f"{DRIVE}")
        for name in (f"{DRIVE}", "one"): w.click(f"Folder {name}")
        w.lacks("File .quiet")
        w.click("Show hidden files")
        w.sees("File .quiet")
        for name in ("two", "three"): w.click(f"Folder {name}")
        w.click("File note.txt")
        w.sees("deep down")
        w.click("Edit")
        w.click("Text of note.txt", "group")
        w.ui("ui_type", text="new ")
        w.click("Up")
        w.sees("Text of note.txt")
        w.click("Save")
        w.sees("note.txt is saved")
        assert "new " in open(note).read()
        w.picture("deep")
        # What another program wrote meanwhile is not written over.
        w.click("Edit")
        w.click("Text of note.txt", "group")
        w.ui("ui_type", text="mine ")
        with open(note, "w") as f: f.write("theirs\n")
        w.click("Save")
        w.sees("was changed by another program")
        assert open(note).read() == "theirs\n"
        w.click("Cancel")
        # A folder that is gone: the nearest one that is there.
        shutil.rmtree(os.path.join(pad, "one/two"))
        w.click("Read again")
        w.sees("File .quiet")
        if "conflicts" in w.all() or "Conflicts" in w.all():
            w.click("Conflicts")
            w.sees("Collections with the same name")
            w.picture("conflicts")
    finally: shutil.rmtree(pad)


def far(*args):
    """The Foundry that the window has: the first of these two with a socket for binary calls."""
    sockets = os.path.join(os.environ.get("PATH_SOCKETS") or os.path.expanduser("~/hero/var/sockets"), "local")
    service = next(s for s in ("hero_foundry", "blood_foundry") if os.path.exists(f"{sockets}/{s}/rpc_bin.sock"))
    tool = os.path.expanduser("~/hero/bin/blood_foundry_client")
    return subprocess.run([tool, service, *args], capture_output=True, text=True, check=True).stdout


def foundry(w):
    """A repository of Foundry: made, worked on in the IDE, on a branch, and shown or not."""
    try:
        w.click("Repositories")
        w.click("New in Foundry")
        w.write("Name", FAR)
        w.key("Enter")
        w.sees("Each save is a commit on trunk", "RECENT COMMITS")
        w.click("New file")
        w.write("Path", "notes/one.md")
        w.key("Enter")
        w.click("Text of one.md", "group")
        w.ui("ui_type", text="far away")
        w.key("cmd+s")
        assert far("cat", FAR, "notes/one.md").strip() == "far away"
        w.sees("notes")
        w.picture("ide")
        w.click("New branch")
        w.write("Name", "test_side")
        w.key("Enter")
        w.sees("Each save is a commit on test_side")
        assert "far away" in far("cat", FAR, "notes/one.md")
        w.picture("branch")
        # Each kind is shown or not by itself.
        w.click("Repositories")
        w.write("Filter repos…", FAR)
        w.sees(f"Pull {FAR}")
        w.picture("repos")
        w.click("Foundry")
        w.lacks(f"Pull {FAR}")
        w.click("Foundry")
        w.sees(f"Pull {FAR}")
    finally:
        # Only this test made it, and its name has the number of this process.
        if FAR in far("list"): far("delete", FAR)


def the_end(w):
    """The repository goes the way a person would do it."""
    w.click("Repositories")
    w.write("Filter repos…", REPO)
    w.click("More", last=True)
    w.click("Delete…")
    w.write("Write", REPO)
    w.picture("delete")
    w.click("Delete", last=True)
    w.sees("deleted from this machine")
    assert not os.path.exists(FOLDER)
    w.click("System stats")
    w.sees("Memory")
    w.picture("stats")
    print(w.ui("ui_check"))


def work(name, parts):
    """These parts in a window of their own. Why it failed, or nothing."""
    window = f"{WINDOW}_{name}"
    with Ui() as ui:
        ui("ui_start", window=window, command=command(sys.argv[1], 1000 if name == "clock" else 0))
        w = Window(ui, sys.argv[2] if len(sys.argv) == 3 else "", name)
        try:
            for part in parts:
                begin = time.time()
                part(w)
                print(f"ok: {part.__name__} ({time.time() - begin:.1f} s)", flush=True)
        except Exception:
            w.picture(f"failed_{part.__name__}")
            return f"{part.__name__}: {traceback.format_exc()}"
        finally: ui("ui_stop", window=window)


def main():
    if len(sys.argv) not in (2, 3): sys.exit(__doc__)
    if len(sys.argv) == 3: os.makedirs(sys.argv[2], exist_ok=True)
    make_repo()
    try:
        # Five windows at once: what they do does not touch.
        groups = [("a", [repository, files, differences, finding]), ("b", [experts, content]), ("d", [drives]), ("f", [foundry]), ("clock", [running])]
        with ThreadPoolExecutor() as pool: wrong = [r for r in pool.map(lambda g: work(*g), groups) if r]
        wrong = wrong or [r for r in [work("c", [the_end])] if r]
        if wrong: sys.exit("\n".join(wrong))
    finally:
        # Only this test made it, and its name has the number of this process.
        if os.path.isdir(FOLDER): shutil.rmtree(FOLDER)
    print("ok: the workbench in its window")


if __name__ == "__main__": main()
