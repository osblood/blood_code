# foundry

The repositories of Foundry from a program: which there are, and their files, branches and commits.

```blood
let .Some(service) = foundry.service_in(sockets) else { return }              // hero_foundry, or else blood_foundry
let to = foundry.connect(sockets, service, foundry.Who {})?                   // a session at hero_router
defer { foundry.disconnect(sockets, to) }
provide { foundry.Repo.Remote(to), foundry.Server.Remote(to) } {
    let p = foundry.place_of("docs@draft")                                    // `docs` alone is the branch trunk
    let old = foundry.entry(p, "a.md")?
    foundry.write(p, "a.md", "new text", old)?                                // refused when somebody changed it since
}
```

- **Every change is a commit** on the branch. A folder is moved or copied file by file, so that is a commit for each
  file; above 200 files it is refused. When it stops halfway, what was done stays, and the history has all of it.
- **Two servers have this contract**, `hero_foundry` in Rust and `blood_foundry`. Only one with a socket for binary
  calls (`rpc_bin.sock`) is seen.
- `api.blood` is written by `scripts/foundry_api.py` from what `../blood_foundry` made of its schemas. A test holds the
  id of each call against the one that the server knows.
