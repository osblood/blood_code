# Overview

Blood Code is the native coding workbench for a Hero workstation, written in the Blood language. It brings together your local Git repositories, Foundry repositories, code editor, unified diff viewer, cross-repository search, OSchema browser, AI expert tooling (Skills, MCP servers, and Contexts), documentation collections, scratchpads, VFS network drives, and background job runner behind one fast binary-RPC service (`hcode`) and two desktop interfaces (`hcode_ui` and Hero Navigator `hnav`).

> **Part of Hero OS.** [Hero OS](https://bloodos.twin.tf/hero-os/) is all our apps together: one place to work for people and agents, on a machine that is yours. `hcode` is one of them.

<!-- mdbooklet:image width="100%" align="center" caption="Blood Code Today dashboard in hcode_ui: open repositories, six-month commit activity heatmap, and recent commits across the workspace." -->
![Blood Code Today dashboard](./img/01_today.png)

## What Blood Code Does

Blood Code replaces scattered terminal windows and browser tabs with a single workspace centered on `$PATH_CODE` (by default `~/hero/code`). Every action runs against your live local repositories and delegates long-running tasks — pulls, pushes, builds, and scripts — to `hero_proc` so the UI never freezes and jobs continue even if you close the window.

| Capability | What you can do with it |
|---|---|
| **Today & Repositories** | See dirty repositories, ahead/behind status, a six-month commit heatmap, and run bulk Pull, Push, Build, Install, or Restart actions across Local, Foundry, and Forge repos. |
| **Native IDE & Markdown** | Browse repository trees, edit files with syntax highlighting, preview Markdown side by side with synchronized scrolling, and commit directly from the inline Source Control pane. |
| **Git Diffs & History** | Inspect working-tree changes or any historical commit, review unified red/green hunks, and discard a single hunk or untracked file safely. |
| **Cross-Repository Search** | Search across every tracked file in your entire workspace with glob filters, case toggles, and regular expressions in under a second. |
| **Hero Experts** | Browse and edit agent Skills, manage and test MCP server configurations, and assemble token-estimated AI Context bundles from cherry-picked files and folders. |
| **Content, Schemas & Drives** | Discover `.collection_docs` books, manage Scratchpads, inspect parsed `.oschema` outlines across repositories, and mount `Repositories`, `Scratchpads`, and `Collections` over WebDAV via `vfs`. |
| **Terminal, Jobs & Logs** | Run scripts in `bash`, `python3`, `node`, `git`, `lab`, or `blood` through `hero_proc`, monitor live job status, and filter structured service logs. |

## Two Ways to Open Your Workspace

Blood Code ships with two complementary desktop experiences backed by the exact same `blood_code` binary-RPC service:

1. **Dedicated Native Workbench (`hcode_ui`)** — A standalone GPU-rendered BloodHeroUI window tuned for fast keyboard-first engineering. It adds the **Today** dashboard, workspace-wide **Search**, `⌘K` command palette, pop-out single-file editor windows (`⌘⇧O`), and live CPU/memory sparklines.
2. **Hero Navigator App (`hnav`)** — Blood Code embeds its declarative `.hview` application inside `services/hero_code/happs2/code/`, letting you open Repositories, Editor, Skills, Contexts, Books, Schemas, and Operations directly inside Hero Navigator alongside your other Hero apps.

<!-- mdbooklet:image width="100%" align="center" caption="Blood Code running inside Hero Navigator (hnav) via services/hero_code/happs2/code: browsing, filtering, validating, and syncing workspace Skills." -->
![Blood Code Skills view inside Hero Navigator](./img/09_hnav_skills.png)

<!-- mdbooklet:page-break -->

## How Blood Code Differs from `hero_code`

Blood Code implements the `hero_code` service contract in Blood while introducing several focused improvements:

- **Binary RPC only (`rpc_bin.sock`):** Blood Code exposes no HTTP server of its own. Files and network drives travel over the shared Hero `vfs` interface, and `hero_router` bridges WebDAV requests when you open a network drive.
- **Built-in `git` domain:** Status, history, commit inspection, branch management, and hunk-level discards run directly inside `blood_code` through its `git_work` library rather than hopping through `hero_system_sal`.
- **First-class Foundry roots:** Repositories hosted in Hero Foundry open in the IDE just like local Git repositories, complete with branch selection and commit-on-save semantics.
- **No Slides surface:** Slide decks are intentionally excluded from both the window and the contract so the workbench stays focused on code, schemas, books, and operational jobs.
- **Blood-aware builds:** Repositories containing a `package.lock` file build with `make`, while Rust and other Hero repositories build with `lab build`.

<!-- mdbooklet:page-break -->
