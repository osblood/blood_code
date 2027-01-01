# Getting Started

This chapter walks you through installing, starting, and using Blood Code in five minutes — from launching the background service to editing files, previewing Markdown, committing changes, and opening the embedded Hero Navigator app.

## Prerequisites

Before starting Blood Code, make sure your Hero workstation has:

- **Blood toolchain** (0.0.29) installed in `~/.local/blood/`.
- **`hero_router` and `hero_proc`** running locally so sessions, background jobs, and VFS network drives work seamlessly.
- **Installed binaries** (`hcode` and `hnav`) in `~/hero/bin/`.

If you are building from source inside `~/hero/code/blood_code`:

```bash
make install   # builds hcode and installs it into ~/hero/bin
make run       # starts (or restarts) the hcode service under hero_proc
```

Verify that the service is healthy before you open the screens:

```bash
hcode --status
hcode --health
```

`hcode --status` prints `hcode: running, in hero_proc` and exits with code `0`.

## Opening the Workbench

Blood Code opens inside Hero Navigator:

```bash
hnav --app ~/hero/code/blood_code/services/hero_code/happs2/code
```

Choose the dark or the light theme at the top right, or start with `--light`.

## Five-Minute Walkthrough

These five steps are the work of a day.

### Step 1: See What Is Open

The first page, **Overview**, shows your whole code folder (`$PATH_CODE`):

- The cards at the top count repositories with changes and those that are behind, builds, books, collections, jobs and skills. A click opens the page.
- **Needs you** lists what went wrong, such as a failed job.
- **Your open work** lists each repository with changes that are not committed or not pushed. Click one to go there.

### Step 2: Filter and Manage Repositories

Click **Repositories** at the left, or press `⌘K` and type its name.

<!-- mdbooklet:image width="100%" align="center" caption="Repositories: each clone with its branch, whether it is in sync, its last build and its tags." -->
![The page Repositories](./img/02_repositories.png)

1. **Cloned here** lists what is on this Hero, **On the forge** what you can clone. Repositories of Foundry have a page of their own, **Foundry**.
2. Type in the filter (for example `blood_`), or press **Changed only**.
3. Click a repository for its page: branches, pull, push, build, tags and delete.
4. Tick several rows to pull, push or build them in one go. Each one is a job in `hero_proc`.

### Step 3: Open and Edit a File

Press `⌘K` anywhere, type the name of a repository such as `blood_code`, and press `Enter`; or pick it at the top of the page **Editor**.

<!-- mdbooklet:image width="100%" align="center" caption="Editor: the files of a repository, README.md, and source control at the right." -->
![A Markdown file in the editor](./img/03_editor_markdown.png)

1. Click `README.md` in **FILES**. `⌘⇧V` goes through Editor, Split and Preview.
2. Type, and press `⌘S` to save. When another program changed the file meanwhile, you are asked first.
3. Under **Source control** at the right, write a message and press **Commit, not pushed** or **Commit and push…**.
   A pull and a push both run `lab` as a job. Both commit what is open first. Where you and the forge changed the same lines, a model merges them and commits that, and a push sends it along unread: pull first when you want to read it before it goes.
   A push also sends a repository that this one depends on, when that one is clean and has commits that the forge does not have. With a token that can only read, it goes to a fork of yours, with a pull request.

While a pull or push of a repository runs, a commit, a discard, a switch of branch, a second push and a delete of it are refused. Try again when the job has ended.

### Step 4: Run a Script and Track Jobs

1. Open **Scripts**, pick an engine (`bash`, `python3`, `node`, `git`, `lab`, or `blood`) and a folder.
2. Write a command, such as `lab repo list` or `make check`, and press `⌘Enter`. It runs in `hero_proc`.
3. Open **Jobs** to read its output, run it again, or stop it.

### Step 5: Build an AI Context Bundle

1. Open **Contexts**, make a new one, and tick folders or files of `$PATH_CODE`.
2. Look at the number of tokens, save, and read the preview before an agent gets it.

<!-- mdbooklet:page-break -->
