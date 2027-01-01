# CLI, Service Operations, and Shortcuts

This chapter is your quick reference for operating the `hcode` service, launching Blood Code inside Hero Navigator, and mastering keyboard shortcuts.

## System Health and Job Engines

Open the **Service** page to inspect the running `blood_code` server, verify its socket path and uptime, monitor live processor and memory graphs, and see which scripting engines are available on your machine for Scripts and `hero_proc` jobs.

<!-- mdbooklet:image width="100%" align="center" caption="Service: version, socket, code folder, engines, processor and memory." -->
![The page Service](./img/10_service.png)

<!-- mdbooklet:page-break -->

## `hcode` Service CLI

`hcode` implements the standard Hero one-binary lifecycle commands:

| Command | Description |
|---|---|
| `hcode --start` | Start `blood_code` under `hero_proc` (or in `screen` if `hero_proc` is unavailable). |
| `hcode --stop` | Stop the running service gracefully. Running `hero_proc` jobs continue undisturbed. |
| `hcode --restart` | Stop and start the service. |
| `hcode --status [--json]` | Check whether the service is running (exits `0` if running, `3` if stopped). |
| `hcode --health [--json]` | Query the live service over `rpc_bin.sock`. |
| `hcode --logs [-n 200] [-f]` | Show the last `N` lines of service logs or follow them live. |
| `hcode --server` | Run the server in the foreground using `$PATH_VAR/blood_code/blood_code.sqlite`. |
| `hcode --server NAME FILE` | Run an isolated test instance under a custom service name and SQLite database file. |
| `hcode --register` | Register the service with `hero_proc` without starting it. |
| `hcode --delete` | Stop the service and remove its `hero_proc` registration (data and binary remain). |
| `hcode --version` / `--info` | Print service version, commit hash, and identity (`--json` supported). |
| `hcode --meta` | Dump embedded schemas, `happs`, `happs2`, and flows as JSON. |

## Developer `make` Targets

Inside `~/hero/code/blood_code`, standard Blood Makefile targets handle building, testing, and documentation:

| Target | What it runs |
|---|---|
| `make build` / `make release` | Compile `target/hcode` in debug or optimized mode. |
| `make happ` | Open the screens of this checkout in `hnav`. |
| `make happ-test` | Run the main work in the screens (`integration_test/happ_test.py`) against the live service. |
| `make install` | Build `hcode` and install it into `~/hero/bin/`. |
| `make run` | Install and restart `hcode` under `hero_proc`. |
| `make check` | Run `gen`, `gen-check`, `blood lint`, `blood test`, and `blood check`. |
| `make docs-check` / `make docs-build` | Validate and build this manual with `hdocs`. |

## Keyboard Shortcuts

All shortcuts below use `⌘` on macOS and `Ctrl` on Linux:

<!-- mdbooklet:avoid-break-start -->
| Shortcut | Action |
|---|---|
| `⌘K` | Open the command palette to jump to any page or repository |
| `⌘S` | Save the active file |
| `⌘E` | Enter edit mode on the active file |
| `⌘⇧V` | Cycle Markdown view: Code, Side by side, Preview |
| `⌘⇧O` | Pop the active file out into its own window |
| `⌘B` | Toggle the left navigation rail between wide and slim |
| `⌘⇧B` | Show or hide the file tree beside the editor |
| `⌘⇧F` | Toggle fullscreen focus for the open file (the same key leaves it) |
| `⌘Z` / `⌘⇧Z` | Undo and redo in the code editor |
| `⌘/` | Toggle line comments |
| `Tab` / `⇧Tab` | Indent or outdent selected lines |
| `⌘R` | Reload the current page from the service |
| `⌘[` / `⌘]` | Navigate back and forward across visited pages |
| `⌘Enter` | Run the script on the page Scripts |
| `⌘↑` | Move up one folder on the page Drives |
<!-- mdbooklet:avoid-break-end -->
