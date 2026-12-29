#!/usr/bin/env python3
"""Takes slides out of the contract that is copied from hero_code: this service has none. `make contract` runs it.

It stops when hero_code changed a place it knows, so that slides never come back unseen."""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "services/hero_code"


def edit(path, *steps):
    file = ROOT / path
    text = file.read_text()
    for pattern, new in steps:
        text, n = re.subn(pattern, new, text, flags=re.M)
        if n == 0: sys.exit(f"no_slides: {path} has no {pattern!r} any more: look at it")
    file.write_text(text)


def main():
    edit("oschemas/dav/dav.oschema",
         (r"^# gen2=.*\nDavDeckFormat = .*\n\n", ""),
         (r'  # "slides" for slide decks; \?=scratchpad/repo', "  # the kind of a collection; ?=scratchpad/repo"),
         (r"\|slides\|", "|"), (r" \| slides=\[collection,deck\]", ""),
         (r"^DavDeckSlidesRequest = \{\n(?:.*\n)*?\}\n\n", ""), (r"^DavDeckSlidesResult = \{\n(?:.*\n)*?\}\n\n", ""),
         (r"^  deck_slides\(.*\n", ""))
    edit("oschemas/code/code.oschema", (r'"slides" \| ', ""))
    edit("oschemas/collections/collections.oschema", (r'"slides" \| ', ""))
    edit("oschemas/dav/intent.otoml", (r'\n\[\[method\]\]\nname    = "deck_slides"\n(?:(?!\[\[).*\n?)*', ""))
    for name in ("dav/intent", "dav/sentences", "collections/intent"):
        edit(f"oschemas/{name}.otoml", (r'^  ".*\b(?:[Ss]lides?|[Dd]ecks?)\b.*",\n', ""))
    for name in ("slides", "deck"): (ROOT / f"happs/code/views/{name}.hview").unlink()
    edit("happs/code/views/contexts.hview", (r', "slides"\]', "]"), (r', "Slides"\]', "]"))
    edit("happs/code/widgets/frame.hview", (r'"slides", ', ""), (r'^ *CodeNav "Slides".*\n.*\n', ""))
    edit("happs/code/widgets/method_kind.hview", (r', "slides?"', ""))
    edit("happs/code/widgets/ops.hview",
         (r'^ *query decks = .*\n *remote\n', ""), (r'\{id="slides".*?path="slides/"\}, ', ""), (r'root == "slides" \?.*?\) : ', ""))
    left = [str(f.relative_to(ROOT)) for f in ROOT.rglob("*") if f.is_file() and re.search(r"slide", f.read_text(errors="replace"), re.I)]
    if left: sys.exit(f"no_slides: still there in {', '.join(left)}")


main()
