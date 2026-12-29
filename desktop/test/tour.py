#!/usr/bin/env python3
"""Every page of the window, dark and light and in a narrow window, as pictures: to look at beside those of hero_code.

    tour.py PROGRAM FOLDER [PAGE...]
"""
import os, sys
from concurrent.futures import ThreadPoolExecutor
from window_test import Window, Ui, WINDOW, PAGES, command


def tour(shade, width, height, program, folder, pages):
    """What the checker of blood-ui-mcp says of each page."""
    window, said = f"{WINDOW}_{shade}", []
    with Ui() as ui:
        ui("ui_start", window=window, command=command(program))
        try:
            w = Window(ui, folder, shade)
            if shade == "light": w.click("Light theme")
            ui("ui_resize", width=width, height=height)
            for n, p in enumerate(PAGES):
                if p not in pages: continue
                # A narrow bar has only pictures: its pages are found by what they say.
                w.click(p)
                w.picture(p.lower())
                said.append(f"{shade} {p}: {ui('ui_check')}")
        finally: ui("ui_stop", window=window)
    return said


def main():
    program, folder, *pages = sys.argv[1:]
    os.makedirs(folder, exist_ok=True)
    with ThreadPoolExecutor() as pool:
        for said in pool.map(lambda x: tour(*x, program, folder, pages or PAGES), [("dark", 1440, 900), ("light", 1440, 900), ("narrow", 960, 900)]): print("\n".join(said))


main()
