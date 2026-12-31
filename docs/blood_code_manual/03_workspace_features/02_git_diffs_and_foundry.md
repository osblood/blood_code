# Git Diffs, History, and Foundry Repositories

Blood Code embeds its own `git_work` and `foundry` libraries so inspecting working-tree changes, browsing commit history, discarding individual hunks, and editing Foundry repositories all happen natively without spawning external UI tools.

## Inspecting Diffs and Commit History

Open **Diffs** from the left rail (or click **See all differences** from the IDE's Source Control panel) to review changes in detail.

<!-- mdbooklet:image width="100%" align="center" caption="Diffs view inspecting a commit in blood_code: changed file list, commit timeline on the left, and unified red/green hunk diff on the right." -->
![Git Diffs and Commit History view](../img/05_diffs_git.png)

### Working-Tree vs. Historical Mode

- **Local changes:** Click **Local changes** to inspect modified, added, deleted, renamed, and untracked files in your working directory.
- **Commit history:** Click any entry in the **COMMITS** list (or enter a Git revision hash in the revision bar and press `Enter`) to inspect the exact files and hunks touched by that commit.
- **Open in IDE:** Click **Open in IDE** in the top-right corner to jump directly from reviewing a diff to editing the repository.

<!-- mdbooklet:page-break -->

### Hunk-Level and File-Level Discard

When inspecting local working-tree changes, Blood Code lets you revert mistakes with surgical precision:

- **Discard this hunk:** Reverts a single changed hunk while keeping all other hunks in the same file intact.
- **Discard file:** Reverts an entire modified file or removes an untracked file after confirmation.

> Note: Discarding local changes cannot be undone because uncommitted edits are not stored in Git history.

## Branch and Repository Operations

From the **Repositories** page, you can manage both single repositories and multi-repository batches:

- **Branch management:** Click a repository's current branch to list local and remote branches, switch branches, create a new branch, or delete a merged branch.
- **Bulk actions:** Select multiple repositories (or click **Changed only**) to pull, push, build, install, or restart services together. A progress banner at the top of the window tracks how many repositories have succeeded or failed in `hero_proc`.
- **Tags and visibility:** Assign custom comma-separated tags to organize repositories, or hide archived repositories from your default list.

## Working with Foundry Repositories

Hero Foundry repositories appear alongside local Git repositories whenever the **Foundry** filter chip is enabled on **Repositories** or in the **IDE**.

| Aspect | Local Git Repository | Foundry Repository |
|---|---|---|
| **IDE editing** | Full file tree, tabs, and syntax highlighting | Full file tree, tabs, and syntax highlighting |
| **Branches** | Switch or create Git branches from Repositories | Switch or create Foundry branches directly in the IDE |
| **Saving edits** | Writes to working tree; commit explicitly via Source Control | Each save creates a new commit directly on the active Foundry branch |
| **Diffs & Search** | Supported in Diffs and workspace Search | Use Foundry commit history in the right-hand IDE panel |
