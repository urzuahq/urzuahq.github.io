"""Fails when text in a blog figure leaves its canvas or collides with other text.

    python3 -I scripts/check_figures.py

Every script in brand/figures/ is run with FIGURE_DRY_RUN set, so figure.C records the box of each
string it draws and writes no image. The rules live in figure.layout_problems. Three planted canvases
check the rules themselves: an overlap and a note crowding the source line must be caught, and a
clean layout must pass.
"""

import os
import runpy
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
os.chdir(ROOT)
os.environ["FIGURE_DRY_RUN"] = "1"
sys.path.insert(0, str(ROOT / ".claude" / "skills" / "blog-figures" / "scripts"))

import figure  # noqa: E402

problems = []


def planted():
    def canvas(draw):
        c = figure.C("tall")
        draw(c)
        return figure.layout_problems(c.d.boxes, c.w, c.h)

    cases = {
        "overlap": (lambda c: (c.text(110, 300, "Would pass"), c.text(150, 310, "False passes")), True),
        "crowded source": (lambda c: (c.text(110, 1226, "A note just above the source"), c.source("Source: planted")), True),
        "off the canvas": (lambda c: c.text(1500, 300, "Too far right"), True),
        "clean": (lambda c: (c.title("A clean", accent="layout"), c.text(110, 400, "One line"), c.text(110, 470, "Another line"), c.source("Source: planted")), False),
    }
    for name, (draw, should_fail) in cases.items():
        if bool(canvas(draw)) != should_fail:
            problems.append(f"planted '{name}' figure was {'not caught' if should_fail else 'reported'}: the layout check is broken")
    return len(cases)


def run(script):
    # The scripts' own advisories (text below the size floor) go to stderr; they are not this check's.
    err, sys.stderr = sys.stderr, open(os.devnull, "w")
    try:
        for argv in ([str(script)], [str(script), "all"]):
            figure.DRY_RUN.clear()
            sys.argv = argv
            try:
                runpy.run_path(str(script), run_name="__main__")
                break
            except IndexError:
                continue
    finally:
        sys.stderr.close()
        sys.stderr = err
    for path, found in figure.DRY_RUN:
        problems.extend(f"{path.relative_to(ROOT) if path.is_absolute() else path}: {p}" for p in found)
    return len(figure.DRY_RUN)


n_planted = planted()
scripts = sorted((ROOT / "brand" / "figures").glob("*.py"))
canvases = sum(run(s) for s in scripts)
if problems:
    print("FAIL: figure layout")
    for p in problems:
        print(f"  {p}")
    sys.exit(1)
print(f"figures: {canvases} images from {len(scripts)} scripts laid out with no text off the canvas or colliding; planted layouts checked: {n_planted}")
