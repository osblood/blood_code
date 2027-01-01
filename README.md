# blood_code

The workbench of a Hero, written in the language Blood: repositories, files, changes, jobs, logs, skills, contexts and
scratchpads, as a service and as a window. It is a port of hero_code, and speaks binary RPC only.

```bash
make            # shows all it can do
make check      # what must be good before a push
make run        # builds the server, installs it as hcode, and starts it under hero_proc
make ui-run     # the window, on that server
make ui-test     # the main work in the window, off the screen
```

It needs Blood 0.0.29, and `blood_lib`, `blood_oschema` and `hero_code` beside this repo.

| Folder | What it holds |
|---|---|
| `server` | the program: `<domain>_live.blood` are the methods |
| [ui](ui/README.md) | the window (`hcode_ui`), a program of its own, made with BloodHeroUI |
| `services/hero_code` | the contract, copied from hero_code with `make contract`, without slides. Do not edit it here, except the domain `git` |
| `integration_test` | the service that runs here, with what it makes taken away again |

## Libraries of our own

What Blood did not have is ported from Rust, as libraries that another program can use too. They are in Git here, and
`lib.own` names them. The others in `lib/` come from blood_lib with `make libs`.

| Library | What it does |
|---|---|
| [code_color](lib/code_color/README.md) | colors for code: Markdown, HTML, CSS, oschema, otoml, hflow, hview, YAML and more, on top of `syntax` |
| [code_tree](lib/code_tree/README.md) | finds repositories and collections, and keeps paths inside a folder |
| [drive](lib/drive/README.md) | folders of this disk as a drive: pages, versions, uploads in parts, locks, and nothing that leads out |
| [foundry](lib/foundry/README.md) | the repositories of Foundry: files, branches, commits |
| [git_work](lib/git_work/README.md) | state, history, differences and hunks of a working copy |
| [proc](lib/proc/README.md) | jobs and logs of hero_proc |
| [schema_read](lib/schema_read/README.md) | reads `.oschema` for an editor: outline and errors |
| [skill_book](lib/skill_book/README.md) | skills on disk, with their tags |

## What is different from hero_code

- **The domain `git` is ours.** hero_code sends git work to hero_system_sal. The window needs status, history and
  hunks at once, so they are methods here.
- **There are no slides**, not in the window and not in the contract: `scripts/no_slides.py` takes them out after each copy.
- **Files go over `vfs`, not over HTTP.** `vfs` is the interface that all services of a Hero share (hero_lib_osis,
  `services/vfs`). This program offers three drives with it: `repos`, `scratchpads` and `collections`. hero_router
  makes WebDAV of that interface: the page WebDAV opens its network drive, which is at an address with a key on this
  computer only (`router.drive_open` of hero_router). The features `blocks` and `changes` are not offered. The first level of a drive, a repository or a scratchpad itself, is not made, moved or
  deleted through it, and `.git` is only read.
- **Repositories of Foundry are a root like any other.** The calls of `file` take `{kind: "foundry", name: "docs@draft"}`
  and ask the Foundry of this machine, for the one who called. Each change is a commit there. `file_grep` and
  `dir_archive` are not there for them.
- **Share links are not served.** They need HTTP, and this program has one binary socket.
- A repository with a `package.lock` of Blood is built with its own `make`, others with `lab build`.
- Changes inside a git submodule are not seen.

**Not written yet,** 80 methods. They answer *not written yet*:

| Domain | Methods |
|---|---|
| `build_flow` | `artifacts_install`, `build`, `run_list`, `run_logs`, `run_status`, `session_sync` |
| `code` | `bulk ci_fix`, `ci_fix` |
| `collections` | `find`, `get`, `registered` |
| `dav` | `list of sid` |
| `docs_build` | `book_create`, `book_get`, `book_meta_set`, `book_search`, `book_share`, `chapter_add`, `chapter_rename`, `chapter_reorder`, `ensure`, `overview`, `rebuild`, `status` |
| `git_flow` | `ai_status`, `merge_branch`, `worktree_create`, `worktree_merge` |
| `job` | `watch` |
| `mcp` | `endpoints` |
| `mdedit` | `doc_check`, `doc_close`, `doc_diff`, `doc_edit`, `doc_open`, `doc_resolve`, `doc_save`, `doc_watch`, `tree_unwatch`, `tree_watch`, `tree_watch_start` |
| `oschema` | `generate` |
| `publish` | `publish_expose_and_announce`, `publish_inspect` |
| `repair` | `act`, `close`, `diff`, `get`, `grant`, `job`, `open`, `park`, `renew`, `revoke`, `stop`, `takeover` |
| `repo` | `branch_push`, `branches`, `clone`, `commit_status`, `commit_status_many`, `create`, `default_branch_set`, `delete`, `info`, `list`, `rename`, `search`, `user`, `web_url` |
| `scratchpad` | `explorer_url`, `mcp`, `share_create`, `share_list`, `share_revoke` |
| `skills` | `fix` |
| `system` | `autoupdate_get`, `autoupdate_run`, `autoupdate_set`, `autoupdate_tick` |

This is research: no Hero runs on it.

## Licence

Apache License 2.0, see [LICENSE](LICENSE). Copyright 2026 Incubaid NV, Belgium. What comes from others is in [NOTICE](NOTICE).
