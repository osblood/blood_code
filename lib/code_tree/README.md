# code_tree

What lies in a folder of code: repositories, collections, and paths that stay inside.

```blood
for path in code_tree.repos("/home/me/code") { .. }           // every repository, also inside a folder of an organization
let path = code_tree.inside(root, "a/../../etc")?             // fails: Outside
let all = code_tree.collections(root)                         // folders with a `.collection_<kind>` file
```

`inside` follows links before it decides. `name_fix` makes names as herolib does.
