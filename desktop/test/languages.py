#!/usr/bin/env python3
"""A file of each language in the IDE, dark and light, as pictures: to look at.

    languages.py PROGRAM FOLDER [FILE...]     FILE: below the code folder. Without: one of each of the languages of Hero
"""
import os, sys
from concurrent.futures import ThreadPoolExecutor
from window_test import Window, Ui, WINDOW, command

FILES = [
    "hero_skills/README.md", "hero_code/crates/hero_code_server/src/db/contexts/model.rs", "blood_code/desktop/editor.blood",
    "hero_code/services/hero_code/oschemas/code/00_schema.oschema", "hero_code/hero_repo.toml", "blood_code/desktop/test/window_test.py",
]


def show(shade, program, folder, files):
    window = f"{WINDOW}_lang_{shade}"
    with Ui() as ui:
        ui("ui_start", window=window, command=command(program))
        try:
            w = Window(ui, folder, shade)
            if shade == "light": w.click("Light theme")
            ui("ui_resize", width=1500, height=900)
            for f in files:
                repo, path = f.split("/", 1)
                w.palette(repo)
                parts = path.split("/")
                for i in range(1, len(parts)): w.click(f"Folder {'/'.join(parts[:i])}\"") if f"Folder {'/'.join(parts[:i + 1])}" not in w.all() and f"File {'/'.join(parts[:i + 1])}" not in w.all() else None
                w.click(f"File {path}\"")
                w.key("cmd+e")
                w.picture(os.path.basename(path))
        finally: ui("ui_stop", window=window)


def main():
    program, folder, *files = sys.argv[1:]
    os.makedirs(folder, exist_ok=True)
    with ThreadPoolExecutor() as pool: list(pool.map(lambda x: show(x, program, folder, files or FILES), ["dark", "light"]))


if __name__ == "__main__": main()
