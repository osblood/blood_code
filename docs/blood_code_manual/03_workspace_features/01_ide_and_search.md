# IDE and Cross-Repository Search

The **IDE** and **Search** pages handle day-to-day reading, writing, and navigation across hundreds of repositories without leaving the native window.

## Built-In Code Editor

Blood Code renders its own line-by-line code editor on top of BloodHeroUI and the `code_color` syntax library. Because each token is painted directly, syntax highlighting covers Blood, Rust, Python, JavaScript, Markdown, HTML, CSS, YAML, TOML, `.oschema`, `.otoml`, `.hflow`, and `.hview` files with consistent readability in both light and dark themes.

<!-- mdbooklet:image width="100%" align="center" caption="IDE displaying syntax-highlighted Blood source code (server/home.blood) with collapsible file tree, file actions, and inline Source Control." -->
![IDE code editor showing Blood source](../img/04_ide_code.png)

### Editor Modes and Layout Controls

- **Multi-tab editing:** Open several files in tabs across the top bar and switch between them without losing unsaved edits.
- **Markdown side-by-side preview:** Markdown files open with source on the left and rendered typography on the right; press `⌘⇧V` to cycle through Code, Side by side, and Preview.
- **Focus and pop-out windows:**
  - Press `⌘B` to collapse the left navigation rail to icon-only mode.
  - Press `⌘⇧B` to hide or restore the repository file tree.
  - Press `⌘⇧F` to expand the active file across the entire window (`Esc` restores the workspace chrome).
  - Press `⌘⇧O` to open the active file in a window of its own (in Hero Navigator: the right button on a file, **Open in new window**).
- **Safe file writes:** Every save checks the file's modification state on disk so concurrent edits from a terminal or AI agent are never silently overwritten.
- **Editing helpers:** Supports line wrapping, undo/redo (`⌘Z` / `⌘⇧Z`), line commenting (`⌘/`), and block indentation (`Tab` / `⇧Tab`).

## Cross-Repository Search

The **Search** page indexes nothing upfront — it scans tracked files across your local repositories in parallel while respecting `.gitignore` rules, returning syntax-highlighted matches in milliseconds.

<!-- mdbooklet:image width="100%" align="center" caption="Cross-repository Search finding 101 hits across 6,143 Blood files in 466 ms with glob filtering and syntax-highlighted line previews." -->
![Cross-repository Search results](../img/06_search.png)

### Narrowing Search Results

| Control | How to use it |
|---|---|
| **Query field** | Enter literal text or a regular expression, then press `Enter` to search. |
| **File glob filter** | Restrict matches to specific filenames or extensions such as `*.blood`, `*.oschema`, or `Makefile`. |
| **Repository picker** | Search **All repositories** at once or scope the query to a single repository. |
| **`Aa` toggle** | Turn case-sensitive matching on or off. |
| **`.*` toggle** | Interpret the query string as a regular expression. |

Click any hit row to jump straight to that file and line number in the IDE, automatically scrolling to the matching line with surrounding context.
