# build_master

What goes on at the build master ([blood_buildmaster](https://forge.ourworld.tf/blood_code/blood_buildmaster), behind https://builds.twin.tf), from a program.
It is on another Hero. The calls are packed and go over `rpc_bin.sock`: our own hero_router carries them there.

```blood
let at = build_master.open(router, build_master.HERO)?          // a session at that Hero; `local` is the one of this machine
defer { build_master.close(router, at) }
provide { build_master.ReleasesCalls.Remote(at) } {
    for b in build_master.ReleasesCalls.branches_state()? { ... }
}
```

- **Our router must know that Hero** (a remote with its key), and its router must let ours in.
- `api.blood` is written by `make clients` from the schemas in `../blood_buildmaster`. The id of a method comes from the
  shape of its types: when the build master gets a new field, it does not know our calls any more. Then `make clients`, and build again.
- Every session that is opened is closed: a router keeps them otherwise until they end by themselves.
