# The window

The happ `services/hero_code/happs2/code`, shown by hnav, takes the place of this window. On the day that this folder goes:

1. delete `ui/`; `repo.mk` then no longer makes or installs `hcode_ui`
2. take the members that are named above `Workspace` out of `workspace.blood`, and `code_color` out of `lib.own`, `.gitignore`, `README.md` and `lib/`
3. `~/.local/blood/blood pkg lock`, `make build test lint`
4. take the chapter parts marked "old window" out of `docs/blood_code_manual`
5. remove `~/hero/bin/hcode_ui` on each Hero that has it

`hcode_ui` shows the service `blood_code` of this Hero. `make run` starts that service, `make ui-run` opens the window.

It has the pages of hero_code, without Slides: Repositories, IDE, Diffs, Skills, MCPs, Contexts, Books, Scratchpads, WebDAV,
Schemas, Terminal, Jobs, Logs, Docs and System. New here are **Today** (open work, commits of half a year),
**Search** in all repositories at once, and `⌘K` to go anywhere.

| File | What it holds |
|---|---|
| `main` | the program, its session, and what happens when the service is away |
| `model` | what the window knows, and every message |
| `update` | what each message does |
| `dialogs` | every dialog: what is in it, how it looks, what it does |
| `window` | the frame: the bar at the left, the head, the stats |
| `repos`, `ide`, `experts`, `choosing`, `content`, `runs` | the pages. `choosing` is Contexts, with its tree to tick |
| `far` | repositories of Foundry, which kinds are shown, and the network drive of hero_router |
| `look`, `text` | colors and small pieces, text and code. From blood_foundry |
| `editor` | the field in which one writes a file |

The editor is drawn here, line by line, because a field of the toolkit has one color for all its text. It has wrapped lines,
undo, notes, steps in and out, and accents. Markdown shows as code, side by side with its page, or as the page; the two
halves scroll together. Markdown opens side by side.
`⌘⇧F` gives the open file the whole window, `Esc` gives it back. `⌘⇧O` gives it a window of its own: that is this program
again, with `--file`. `⌘B` makes the bar at the left slim, `⌘⇧B` takes the files away. All keys are on the page Docs.

`update` runs while the window waits, so work that takes long is a job of hero_proc and the window follows it.

| Variable | What it does |
|---|---|
| `CODE_SERVICE` | another service than `blood_code` |
| `CODE_PREFS` | the name before `.bar` and `.show`, the files for the bar and the kinds of repositories |
| `HERO_THEME_ENV` | another file for light or dark, which all Blood windows share: `~/.config/hero-blood/theme.env` |
| `CODE_POLL` | milliseconds between two looks at what runs, 3000 without it, 0 for never |

`make ui-test PICTURES=<folder>` does the main work in windows that are not on the screen.
`ui/test/languages.py target/hcode_ui <folder>` takes a picture of a file in each language.
`ui/test/tour.py target/hcode_ui <folder>` takes a picture of every page: dark, light and narrow.

## Repositories in git and in Foundry

**Local**, **Foundry** and **Forge** are on or off each by itself, and the choice is kept. The IDE has the first two. A
repository of Foundry opens in the IDE like one in git. It has a choice of branches there, its last commits at the right,
and no changes that wait: each save is a commit. Diffs and Search are for git only.

## The page WebDAV

It goes through the interface `vfs` of the server, the same way as hero_router: a drive at the left, then folder in
folder. A click opens a folder or a file, the path above leads back, and ⌘↑ goes one folder up. A file is written only
over the version that was opened.

**Open the network drive** asks hero_router for an address, for the Finder and every other program on this computer. The
address has a key in it, stays the same after a restart, and never works again once the drive is closed.
