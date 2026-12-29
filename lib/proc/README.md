# proc

hero_proc from a program: submit jobs, follow them, read logs.

```blood
let sids = proc.submit(proc.place(), "my_run", work, 4)?          // `work`: what each job does; 4 at once
let jobs = proc.of_run(proc.open(proc.place())?, "my_run")?
```

`jobs_api` and `logs_api` are written by `oschema gen` from the schemas of hero_proc. `before` is the shape of a job in
hero_proc 0.6.0: `runs` asks in the new way first, then in that one.
