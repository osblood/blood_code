# Editor and Cross-Repository Search

The **Editor** and **Search** pages handle day-to-day reading, writing, and navigation across hundreds of repositories without leaving Hero Navigator.

## Built-In Code Editor

The editor is the one of Hero Navigator. It colors Blood, Rust, Python, JavaScript, Markdown, HTML, CSS, YAML, TOML, `.oschema`, `.otoml`, `.hflow`, and `.hview` files in the light and the dark theme.

<!-- mdbooklet:image width="100%" align="center" caption="A Blood file in the editor, with the tree of files and source control." -->
![Blood source in the editor](../img/04_editor_code.png)

### Editor Modes and Layout Controls

- **Multi-tab editing:** Open several files in tabs across the top bar and switch between them without losing unsaved edits.
- **Markdown side-by-side preview:** Markdown files open with as text; press `⌘⇧V` to go through Editor, Split (text and page beside each other) and Preview.
- **Focus and pop-out windows:**
  - Press `⌘B` to collapse the left navigation rail to icon-only mode.
  - Press `⌘⇧B` to hide or restore the repository file tree.
  - Press `⌘⇧F` to expand the active file across the entire window (the same key brings the rest back).
  - Press `⌘⇧O` to open the active file in a window of its own, or use the right button on a file, **Open in new window**.
- **Safe file writes:** Every save checks the file's modification state on disk so concurrent edits from a terminal or AI agent are never silently overwritten.
- **Editing helpers:** Supports line wrapping, undo/redo (`⌘Z` / `⌘⇧Z`), line commenting (`⌘/`), and block indentation (`Tab` / `⇧Tab`).

## Cross-Repository Search

The **Search** page indexes nothing upfront — it scans tracked files across your local repositories in parallel while respecting `.gitignore` rules, showing each line that matches.

<!-- mdbooklet:image width="100%" align="center" caption="Search: one word in all Blood files of every repository." -->
![Results of Search](../img/06_search.png)

### Narrowing Search Results

| Control | How to use it |
|---|---|
| **Query field** | Enter literal text or a regular expression, then press `Enter` to search. |
| **File glob filter** | Restrict matches to specific filenames or extensions such as `*.blood`, `*.oschema`, or `Makefile`. |
| **Repository picker** | Search **All repositories** at once or scope the query to a single repository. |
| **Capitals count** | Turn case-sensitive matching on or off. |
| **Regular expression** | Interpret the query string as a regular expression. |

Click any hit row to jump straight to that file and line number in the editor, automatically scrolling to the matching line with surrounding context.
