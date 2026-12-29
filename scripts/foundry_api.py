#!/usr/bin/env python3
"""Writes lib/foundry/api.blood: the calls of Foundry that we make, from what `oschema` made of its schemas in
../blood_foundry. `make contract` runs it. A call or a type that is gone stops it."""
import re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
MADE = HERE.parent / "blood_foundry/server/gen"
CALLS = {
    "server": ["server_list_repositories", "server_create_repository", "server_delete_repository"],
    "repo": ["repo_list_files", "repo_read_file", "repo_write_file", "repo_create_directory", "repo_delete_file",
             "repo_delete_directory", "repo_move_file", "repo_copy_file", "repo_find_files", "repo_list_branches",
             "repo_create_branch", "repo_delete_branch", "repo_list_commits", "repo_flush", "repo_sync_pull",
             "repo_sync_push"],
}


def main():
    out = ["/// The calls of Foundry that we make. Written by `scripts/foundry_api.py`. Do not edit: it is written again.",
           "namespace foundry", ""]
    ids, traits, types = [], [], {}
    for domain, calls in CALLS.items():
        text = (MADE / f"{domain}_api.blood").read_text()
        known = {m[3]: m[0] for m in re.finditer(r"((?:^///.*\n|^@.*\n)*)^pub (struct|enum) (\w+) \{\n(?:.*\n)*?^\}\n", text, re.M)}
        body = text[text.index("pub service "):]
        lines, asked = [], []
        for call in calls:
            m = re.search(rf"(    @rpcbin\.Op\(.*\n)?    fn {call}\(.*\n", body)
            made = re.search(rf"^// ([0-9a-f]+) {call}$", text, re.M)
            if not m or not made: sys.exit(f"foundry_api: {domain} has no {call} any more")
            lines.append(m[0]); asked.append(m[0].split(f"fn {call}")[1]); ids.append((domain, call, made[1]))
        while asked:
            for name in re.findall(r"\b[A-Z]\w+", asked.pop()):
                if name in known and name not in types:
                    types[name] = known[name]; asked.append(re.sub(r"^\s*///.*$", "", known[name], flags=re.M))
        traits.append(f"@derive(rpcbin.Api)\n@rpcbin.Api(domain: \"{domain}\")\n"
                      f"pub shareable service {domain.capitalize()} {{\n{''.join(lines)}}}\n")
    out += [types[k] for k in sorted(types)] + traits
    out.append("/// What each call is known by: the test holds ours against it.")
    out.append(f"pub const IDS: [(str, str, str); {len(ids)}] = [")
    out += [f'    ("{d}", "{c}", "{i}")' for d, c, i in ids] + ["]", ""]
    file = HERE / "lib/foundry/api.blood"
    file.parent.mkdir(exist_ok=True)
    file.write_text("\n".join(out))


main()
