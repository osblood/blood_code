# skill_book

Skills on disk: a Markdown file, with a TOML file of the same name beside it that says what it is for.

```blood
let all = skill_book.read("/home/me/code/hero_skills/skills", "skills")
skill_book.tag(all[0], ["core", "tool"])?                     // written in the TOML file; the rest of it stays
```
