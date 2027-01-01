# Git Diffs, History, and Foundry Repositories

Blood Code embeds its own `git_work` and `foundry` libraries so inspecting working-tree changes, browsing commit history, discarding individual hunks, and editing Foundry repositories all happen natively without spawning external UI tools.

## Inspecting Changes and Commit History

Open **Changes** at the left (or click **See all differences** under Source control in the editor) to review changes in detail.

<!-- mdbooklet:image width="100%" align="center" caption="Changes: the files of one commit, and a file with what was and what is beside each other." -->
![A commit in Changes](../img/05_changes.png)

### Working-Tree vs. Historical Mode

- **Working tree:** inspect modified, added, deleted, renamed, and untracked files in your working directory.
- **Commit…:** pick a recent commit, or type a hash, to inspect the exact files and hunks touched by that commit.
- **Branch on forge…:** compare with a branch on the forge.
- **Open in editor:** at the top right, to jump directly from reviewing a diff to editing the repository.

<!-- mdbooklet:page-break -->

### Hunk-Level and File-Level Discard

When inspecting local working-tree changes, Blood Code lets you revert mistakes with surgical precision:

- **Discard hunk:** Reverts a single changed hunk while keeping all other hunks in the same file intact.
- **Discard file:** Reverts an entire modified file or deletes a file that was never committed. The question says which of the two it is. Without the Git status that is not known, and the button is off.

> Note: Discarding local changes cannot be undone because uncommitted edits are not stored in Git history.

## Branch and Repository Operations

From the **Repositories** page, you can manage both single repositories and multi-repository batches:

- **Branch management:** On the page of a repository: list local and remote branches, switch branches, create a new branch, or delete a merged branch.
- **Bulk actions:** Select multiple repositories (or click **Changed only**) to pull, push, build, install, or restart services together. The page shows how many repositories have succeeded or failed in `hero_proc`.
- **Tags and visibility:** Assign custom comma-separated tags to organize repositories, or hide archived repositories from your default list.

## Working with Foundry Repositories

Hero Foundry repositories appear alongside local Git repositories on the page **Foundry**, and open in the editor.

| Aspect | Local Git Repository | Foundry Repository |
|---|---|---|
| **Editing** | Full file tree, tabs, and syntax highlighting | Full file tree, tabs, and syntax highlighting |
| **Branches** | Switch or create Git branches from Repositories | Switch or create Foundry branches directly in the editor |
| **Saving edits** | Writes to working tree; commit explicitly via Source Control | Each save creates a new commit directly on the active Foundry branch |
| **Changes and Search** | Yes | The history of commits, on the page Foundry |
