# Experts, Content, Schemas, and WebDAV Drives

Beyond repositories and code editing, Blood Code unifies the knowledge assets that power Hero agents, documentation pipelines, and service contracts.

## Skills, MCP Servers, and Contexts

The group **Agents** at the left, with **Contexts** above it, has the three tools used to configure and feed AI assistants:

- **Skills:** Discovers every `.collection_skills` directory across your repositories, displays skill descriptions and tags, filters by tag/technology/collection, validates skill metadata, syncs skill repositories, and opens `SKILL.md` files in the editor.
- **MCP servers:** Lists configured Model Context Protocol servers, lets you add or import new server entries (command + arguments), toggle servers on or off, export configurations, and run a built-in **Test** check directly from the UI.
- **Contexts:** Provides an interactive file-and-folder checkbox tree over `$PATH_CODE` with live token counting. Tick a directory and untick individual files inside it, then save and preview the assembled context bundle.

## OSchema Explorer

The **Schemas** page scans every repository under `$PATH_CODE` for `.oschema` service contracts and parses them with Blood Code's `schema_read` library.

<!-- mdbooklet:image width="100%" align="center" caption="Schemas: the contract of the domain git, with the look-up above it." -->
![The page Schemas](../img/07_schemas.png)

- **Filter across all repos:** Type a domain or keyword (such as `git` or `scratchpad`) to locate matching schemas across the entire fleet.
- **Outline view:** Inspect every `enum`, `struct`, root object, and RPC method with its fields and line numbers, alongside any parser diagnostics.
- **Look up a type or method:** type its name to see what it is and where it stands.
- **The text:** read and edit the `.oschema` file itself.

## Books and Scratchpads

- **Collections:** Automatically discovers every `.collection_docs` folder across your repositories so you can see all documentation collections and book counts in one place.
- **Scratchpads:** Manages lightweight working folders stored under `$PATH_VAR/scratchpads` for notes, temporary scripts, and prototypes outside of Git repositories.

## Drives

Because Blood Code speaks binary RPC only, it exposes workspace files through the standard Hero `vfs` domain across three virtual drives:

1. **Repositories** — Every repository under `$PATH_CODE` (`.git` is read-only; top-level repository folders cannot be created or deleted through VFS).
2. **Scratchpads** — All scratchpads under `$PATH_VAR/scratchpads`.
3. **Collections** — Discovered Hero collections across repositories. **Overview** says when two have the same name.

<!-- mdbooklet:image width="100%" align="center" caption="Drives: a repository as a folder, and the button for the network drive." -->
![The page Drives](../img/08_drives.png)

**Show in the file manager** opens the folder that you look at in the Finder, or in the file manager of Linux, when the drive is on this computer.

### Mounting a Network Drive

Press **Open as a network drive** on the page **Drives** to ask `hero_router` (`router.drive_open`) for a local tokenized WebDAV URL. You can mount that address in macOS Finder or any WebDAV client on your machine. The URL remains valid across restarts until you close the drive, which immediately revokes the access key.
