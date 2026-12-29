# git_work

A working copy, as a program with a window needs it. Looking is done here, without starting `git`. What changes
something (commit, discard, branches, fetch) is done by `git` itself.

```blood
let rules = git_work.ignore_rules()                           // once: the ignore file of this person
let s = git_work.state(path, rules)?                          // branch, ahead, behind and what changed
let commits = git_work.log(path, "", 20)?
let d = git_work.diff_work(path, "src/main.rs", 3)?           // hunks, against the last commit
```

A layer that reaches the package `git` can only be provided in `main`. Use the service `git_work.Look` there.

Changes inside a submodule are not seen.
