"""Extrusion-ready contours for the movable type on the two presses."""

import json

import skia as sk

from film.punch import run, sort


def plate_text():
    return {"first": "HUGE SUCCESS.", "last": "FANTASTIC"}


def types(path):
    runs = {}
    outlines = {}
    for name, text in plate_text().items():
        _, width, chars = run(text, "b", 5 if name == "first" else 8)
        runs[name] = [width, chars]
        for char, _, _ in chars:
            if char == " " or char in outlines:
                continue
            outline = sk.Simplify(sort(char, "b")[0])
            commands = []
            for verb, ps in outline:
                offset = 0 if int(verb) == 0 else 1
                commands.append(
                    [int(verb), *[z for pt in ps[offset:] for z in (pt.x(), pt.y())]]
                )
            outlines[char] = commands
    path.write_text(json.dumps([outlines, runs]), encoding="ascii")
