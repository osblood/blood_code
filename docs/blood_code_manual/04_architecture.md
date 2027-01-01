# Architecture

Blood Code is organized as a single-service binary (`hcode`) plus a native GPU desktop client (`hcode_ui`) and an embedded Hero Navigator app (`happs2/code`), all communicating exclusively over Hero's binary RPC socket (`rpc_bin.sock`).

## System Topology

```mindmap
# Blood Code
- Client Surfaces
  - hcode_ui (BloodHeroUI desktop app)
  - hnav (embedded happs2/code .hview app)
  - hcode CLI (--server, --start, --status, --health, --meta)
- Service Layer (hcode --server)
  - Binary RPC over rpc_bin.sock
  - Admin & VFS session authorization via hero_router
  - 21 OSchema domains (209 methods)
  - SQLite + store persistence (blood_code.sqlite)
- Repo-Owned Blood Libraries (lib/)
  - git_work (status, diffs, hunks, history)
  - code_tree (repos, collections, safe paths)
  - code_color (multi-language syntax highlighting)
  - drive (VFS drives, locks, versioned writes)
  - foundry (Foundry repos, branches, commits)
  - proc (hero_proc jobs and structured logs)
  - schema_read (.oschema parser and outline)
  - skill_book (SKILL.md discovery and tags)
- Peer Hero Services
  - hero_router (sessions and WebDAV bridge)
  - hero_proc (async build, git, and script jobs)
  - blood_foundry / hero_foundry (remote repo roots)
```

## Transport, Authorization, and Storage

- **Single binary RPC socket:** `hcode --server` listens on `$PATH_SOCKETS/local/blood_code/rpc_bin.sock`. There is no embedded HTTP server; WebDAV access is delegated to `hero_router`, which translates WebDAV requests into `vfs` RPC calls.
- **Session security:** Because Blood Code reads files and launches scripts, every RPC call requires an admin or local box session verified against `hero_router`. The sole exceptions are `system/ping` (open for health checks) and `vfs/*` (authorized per-session through `hero_router` so tokenized network drives never require admin privileges).
- **Persistence:** Structured records for `collections`, `context`, `mcp`, and `skills` — plus repository visibility, tags, and scratchpad metadata — live in `$PATH_VAR/blood_code/blood_code.sqlite` with a background flush task (`store.keep_on_disk`).
- **Carried metadata:** The `services/hero_code/` contract (all 21 `.oschema` domains and `happs`/`happs2` bundles) is compiled into the `hcode` binary (`server/gen/carried.blood`) so `hcode --meta` and Hero Navigator can inspect it without a source checkout.

## How Blood Code Differs from `hero_code`

Blood Code implements the `hero_code` service contract in Blood while introducing several focused improvements:

- **Binary RPC only (`rpc_bin.sock`):** Blood Code exposes no HTTP server of its own. Files and network drives travel over the shared Hero `vfs` interface, and `hero_router` bridges WebDAV requests when you open a network drive.
- **Built-in `git` domain:** Status, history, commit inspection, branch management, and hunk-level discards run directly inside `blood_code` through its `git_work` library rather than hopping through `hero_system_sal`.
- **First-class Foundry roots:** Repositories hosted in Hero Foundry open in the IDE just like local Git repositories, complete with branch selection and commit-on-save semantics.
- **No Slides surface:** Slide decks are intentionally excluded from both the window and the contract so the workbench stays focused on code, schemas, books, and operational jobs.
- **Blood-aware builds:** Repositories containing a `package.lock` file build with `make`, while Rust and other Hero repositories build with `lab build`.

## Repo-Owned Blood Libraries

Reusable functionality lives in eight standalone Blood packages under `lib/` (listed in `lib.own`) alongside shared packages synced from `blood_lib` via `lib.mk`:

| Library | Responsibility |
|---|---|
| `code_color` | Tokenizing and syntax-coloring Blood, Markdown, HTML, CSS, `.oschema`, `.otoml`, `.hflow`, `.hview`, YAML, and other languages. |
| `code_tree` | Discovering Git repositories and `.collection_*` folders while enforcing strict path containment inside workspace roots. |
| `drive` | Presenting local directories as versioned VFS drives with etag conflict checks, part uploads, locks, and path-traversal guards. |
| `foundry` | Calling the local Hero Foundry service to browse files, switch branches, and commit edits on Foundry repositories. |
| `git_work` | Reading working-copy status, commit history, unified diffs, and hunk ranges directly from Git repositories. |
| `proc` | Submitting background jobs and reading structured log streams from `hero_proc`. |
| `schema_read` | Lexing and parsing `.oschema` files into live outlines and diagnostics for the Schemas page and IDE. |
| `skill_book` | Scanning skill collections on disk, extracting frontmatter descriptions, and managing skill tags. |

## Domain Implementation Coverage

Blood Code carries the complete 21-domain `hero_code` contract (209 methods, without those that every stored type gets, such as get, set and list): **129 methods** are implemented live in Blood today, while **80 methods** return `not written yet` (including six reserved domains kept in the compiled contract for wire compatibility: `build_flow` 6, `docs_build` 12, `mdedit` 11, `publish` 2, `repair` 12, and `repo` 14).

```chart
type   = "bar"
title  = "Live vs. Planned Methods Across Active Blood Code Domains"
height = 420
x      = ["code", "vfs", "git", "file", "scratchpad", "job", "mcp", "skills", "collections", "git_flow", "logs", "system", "oschema", "context", "dav"]

[[series]]
name = "Implemented"
data = [20, 20, 13, 12, 12, 8, 9, 7, 5, 5, 5, 5, 5, 2, 1]

[[series]]
name = "Not yet implemented"
data = [2, 0, 0, 0, 5, 1, 1, 1, 3, 4, 0, 4, 1, 0, 1]
```

<!-- mdbooklet:page-break -->
