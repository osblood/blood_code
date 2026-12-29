# The window

`code_app` shows the service `blood_code` of this Hero. `make run` starts that service, `make app-run` opens the window.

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
| `repos`, `ide`, `experts`, `content`, `runs` | the pages |
| `look`, `text`, `editor` | colors and small pieces, text and code, the editor. From blood_foundry |

`update` runs while the window waits, so work that takes long is a job of hero_proc and the window follows it.

| Variable | What it does |
|---|---|
| `CODE_SERVICE` | another service than `blood_code` |
| `CODE_PREFS` | another file for the chosen theme |
| `CODE_POLL` | milliseconds between two looks at what runs, 3000 without it, 0 for never |

`make app-test PICTURES=<folder>` does the main work in windows that are not on the screen.
`desktop/test/tour.py target/code_app <folder>` takes a picture of every page: dark, light and narrow.
