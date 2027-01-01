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

Verify that the service is healthy before opening a window:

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

Choose the dark or the light theme at the top right. The old window is `hcode_ui`; the walkthrough below shows its pages, and the same pages are in Hero Navigator. Both show the same data.

You can also pass `--light` to `hnav` to start in the light theme.

## Five-Minute Walkthrough

Follow these five steps to get comfortable with the core daily workflow.

### Step 1: Review Your Workspace on Today

The first page (**Overview** in Hero Navigator, **Today** in the old window) summarizes your entire `$PATH_CODE` workspace at a glance:

- The top metric cards show how many repositories have uncommitted changes, how many are behind upstream, and how many `hero_proc` jobs are currently running or failed.
- **Your open work** lists every dirty repository with its active branch and change count — click any row to jump straight into its files.
- **Last commits** shows recent commit activity across all repositories.

### Step 2: Filter and Manage Repositories

Click **Repositories** in the left navigation rail (or press `⌘K` and type `Repositories`).

<!-- mdbooklet:image width="100%" align="center" caption="Repositories view filtered to blood_* repos, showing Local/Foundry/Forge toggles, branch names, dirty badges, and per-repository action buttons." -->
![Repositories view in Blood Code](./img/02_repositories.png)

1. Toggle **Local**, **Foundry**, and **Forge** chips at the top to choose which repository sources appear.
2. Type in **Filter repos…** (for example `blood_`) or enable **Changed only** to narrow the table.
3. Click any repository's branch name to switch branches, create a new branch, or remove an old branch.
4. Use the row action icons on the right to **Pull**, **Push**, **Build**, **Restart**, hide, or open the **More** menu (tags, info, delete). Check multiple rows to run a batch operation across several repositories in parallel via `hero_proc`.

### Step 3: Open and Edit a File in the IDE

Press `⌘K` from anywhere, type a repository name such as `blood_code`, and press `Enter`. Blood Code switches to the **IDE** and loads the repository file tree.

<!-- mdbooklet:image width="100%" align="center" caption="IDE view with README.md open in synchronized side-by-side Markdown mode alongside the file explorer and inline Source Control panel." -->
![IDE side-by-side Markdown editor](./img/03_ide_markdown.png)

1. Click `README.md` in **FILES** — Markdown opens in **Side by side** mode with lockstep scrolling (`⌘⇧V` cycles Code, Side by side, and Preview).
2. Press `⌘E` to edit and `⌘S` to save; Blood Code warns before overwriting external disk changes.
3. Use **SOURCE CONTROL** on the right to enter a message and click **Commit** or **Commit & push**.
   A pull and a push both run `lab` as a job. Both commit what is open first. Where you and the forge changed the same lines, a model merges them and commits that, and a push sends it along: pull first when you want to read it before it goes.

### Step 4: Run a Script and Track Jobs

1. Open **Terminal**, pick an engine (`bash`, `python3`, `node`, `git`, `lab`, or `blood`) and working folder.
2. Enter a command (such as `lab repo list` or `make check`) and press `⌘Enter` to run it via `hero_proc`.
3. Click **Open in Jobs** to inspect live output, copy the job ID, re-run, or stop a running task.

### Step 5: Build an AI Context Bundle

1. Open **Contexts** under **Hero Experts**, click **New context**, and tick directories or files in `$PATH_CODE`.
2. Check the live token estimate, then click **Save** and **Preview** before passing the bundle to an AI agent.

<!-- mdbooklet:page-break -->
