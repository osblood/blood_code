# schema_read

Reads `.oschema` for an editor: what a domain declares, on which line, and what is wrong with it.

```blood
let o = schema_read.outline("job/job.oschema", .Some(text), false)   // o.symbols, o.wrong
```

`lex`, `model`, `parse` and `check` are those of the generator in blood_oschema.
