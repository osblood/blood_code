# Overview

**Blood Code is a workbench for all your code: you see every repository, edit files, look at changes, and build, in one place.** A repository is a folder whose changes are kept, for example with Git.

Blood Code is the native coding workbench for a Hero workstation, written in the Blood language. It brings together your local Git repositories, Foundry repositories, code editor, unified diff viewer, cross-repository search, OSchema browser, AI expert tooling (Skills, MCP servers, and Contexts), documentation collections, scratchpads, VFS network drives, and background job runner behind one fast binary-RPC service (`hcode`) and its screens in Hero Navigator (`hnav`).

> **Part of Hero OS.** [Hero OS](https://bloodos.twin.tf/hero-os/) is all our apps together: one place to work for people and agents, on a machine that is yours. `hcode` is one of them.

## Why we made it

An editor shows one project. But many people work on ten or more at once, and a change goes through three of them. On Monday morning you ask: what did I leave open? What must be pulled? Which build failed? To know it, you go through the folders one by one in a terminal.

Coding agents add to it. They have skills and contexts, which are files that say what an agent should know. These lie in many folders too, and you want to find, read and change them.

## What it does

| Page | What you do there |
|---|---|
| **Today** | see open work, the last commits, and what runs or failed |
| **Repositories** | pull, push and build, one or many at once |
| **IDE** | edit files with colors for the language. Markdown has its page beside it |
| **Diffs** and **Search** | see what changed line by line, and search in all repositories |
| **Skills**, **MCPs**, **Contexts** | keep what your agents know, and the tools that they may use |
| **Terminal**, **Jobs**, **Logs** | run a script, and follow it |
| **Books**, **Schemas**, **Scratchpads** | find manuals and the contracts of services, and keep loose notes |
| **WebDAV** | open your code as a network drive |

<!-- mdbooklet:image width="100%" align="center" caption="Blood Code Today dashboard in hcode_ui: open repositories, six-month commit activity heatmap, and recent commits across the workspace." -->
![Blood Code Today dashboard](./img/01_today.png)

## Where You Open Your Workspace

The screens are in Hero Navigator. The old window is still there, and goes when nobody needs it any more:

1. **Hero Navigator App (`hnav`)** — `hcode` carries its own screens (`services/hero_code/happs2/code/`): Repositories, Changes, Editor, Search, Skills, Contexts, Collections, Schemas, Scratchpads, Drives, Foundry, Jobs, Scripts and Logs. They open next to your other Hero apps, and ask before something that is not saved is left.
2. **The old window (`hcode_ui`)** — A window of its own over the same service. The pictures in this manual that name `hcode_ui` are of it.

## How it fits together

<!-- mdbooklet:image width="100%" align="center" caption="One service for the window, the Navigator and a network drive" -->
![Who uses Blood Code, and what the service works on](svg/parts.svg)

1. You use the Navigator (`hnav`), or the old window `hcode_ui`, for the same work.
2. Both call `hcode`, the service on your Hero. It can read your files and start scripts, so only this Hero and its admins may use it.
3. Your repositories stay where they are, by default in `~/hero/code`. Your other editor and your terminal see the same files.
4. Long work, such as a build, goes to `hero_proc`, the program that runs the jobs of a Hero. It goes on when you close the window.
5. Repositories in Foundry, the store of a Hero, stand beside those in Git. There each save is a commit.
6. Through `hero_router` your code is also a network drive. Its address has a key, and works only on this computer. It stops when you close the drive.

<!-- mdbooklet:image width="100%" align="center" caption="Blood Code running inside Hero Navigator (hnav) via services/hero_code/happs2/code: browsing, filtering, validating, and syncing workspace Skills." -->
![Blood Code Skills view inside Hero Navigator](./img/09_hnav_skills.png)

## What makes it different

- **All repositories, and not one.** Open work, search, pull and build go over all of them.
- **Git and Foundry side by side.** You open and edit both in the same way. Diffs and Search are for Git only.
- **What agents know is part of it.** You tick files and folders for a context, and see about how many tokens that is. A token is a piece of a word, and a model can take only so many.
- **Any app can open your code as a folder**, when it knows WebDAV.
- **It looks before it saves.** When a terminal or an agent changed the file in the meantime, you hear it first.

Others do other things better. An editor such as VS Code has extensions and a debugger. This has neither.

## How far it is

- **It works:** repositories, editor, changes, search, skills, contexts, jobs, logs and the network drive.
- **It is a port of our workbench in Rust, and not all of it is there.** 80 methods answer *not written yet*. Among them are those that make books, and the one that merges a branch.
- **Changes inside a Git submodule are not seen.**
- **No links to share a file.** They need a web server, and this service has none.

Which parts are written is in [Architecture](04_architecture.md).

## Where to go

| You want to | Read |
|---|---|
| install it, and do a first change | [Getting Started](02_getting_started.md) |
| edit and search | [IDE and Search](03_workspace_features/01_ide_and_search.md) |
| look at changes, or work with Foundry | [Git Diffs, History, and Foundry](03_workspace_features/02_git_diffs_and_foundry.md) |
| keep skills and contexts, or open a drive | [Experts, Content, and Drives](03_workspace_features/03_experts_content_and_drives.md) |
| know how it is made | [Architecture](04_architecture.md) |
| find a command or a key | [CLI, Service Operations, and Shortcuts](05_cli_and_service.md) |

<!-- mdbooklet:page-break -->
