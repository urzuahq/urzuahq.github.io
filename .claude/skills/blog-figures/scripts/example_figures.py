"""Two example figures, each with a wide and a phone layout drawn from the same content.

    python3 -I example_figures.py flow out.jpg
    python3 -I example_figures.py flow_mobile out.mobile.jpg
    python3 -I example_figures.py compare out.jpg
    python3 -I example_figures.py compare_mobile out.mobile.jpg

Copy a function as the starting point for a new figure. Keep the content (titles, card text,
numbers, source line) in one constant so the wide and phone versions cannot drift.
"""

import sys
from pathlib import Path

# python3 -I leaves the script's folder off sys.path; add it so figure.py imports.
sys.path.insert(0, str(Path(__file__).resolve().parent))

from figure import C  # noqa: E402

FLOW = {
    "title": "A request becomes a result in",
    "accent": "three steps",
    "steps": [
        ("Step 1", "Ask", ["Say what you need and what counts as done"]),
        ("Step 2", "Work", ["Someone does it and hands it over"]),
        ("Step 3", "Check", ["You review it and accept or send it back"]),
    ],
    "source": "",
}

COMPARE = {
    "title": "Same check,",
    "accent": "two speeds",
    "left": ("Before", "A person reviews it", ["Every change waits for one reviewer", "Hours, sometimes a day"]),
    "right": ("After", "A check runs first", ["Routine changes pass in minutes", "Only the rest wait for a person"]),
    "source": "",
}


# Colour by meaning: each step keeps its own colour in both layouts.
STEP_FRUIT = ("green", "yellow", "orange")


def flow(path):
    c = C("wide")
    c.title(FLOW["title"], accent=FLOW["accent"])
    w, gap, y, h = 420, 70, 300, 440
    for i, (heading, name, rows) in enumerate(FLOW["steps"]):
        x = 110 + i * (w + gap)
        c.card(x, y, w, h, name, rows, heading=heading, fruit_name=STEP_FRUIT[i])
        if i < 2:
            c.arrow([(x + w + 8, y + h / 2), (x + w + gap - 8, y + h / 2)])
    c.source(FLOW["source"])
    c.save(path)


def flow_mobile(path):
    c = C("phone")
    top = c.title(FLOW["title"], accent=FLOW["accent"]) + 30
    w, h, gap = 960, 270, 50
    for i, (heading, name, rows) in enumerate(FLOW["steps"]):
        y = top + i * (h + gap)
        c.card(60, y, w, h, name, rows, heading=heading, fruit_name=STEP_FRUIT[i])
        if i < 2:
            c.arrow([(540, y + h + 6), (540, y + h + gap - 6)])
    c.source(FLOW["source"])
    c.save(path)


def compare(path):
    c = C("wide")
    c.title(COMPARE["title"], accent=COMPARE["accent"])
    for i, (heading, name, rows) in enumerate((COMPARE["left"], COMPARE["right"])):
        c.card(110 + i * 710, 300, 670, 440, name, rows, heading=heading, fruit_name=("orange", "green")[i])
    c.source(COMPARE["source"])
    c.save(path)


def compare_mobile(path):
    c = C("phone")
    top = c.title(COMPARE["title"], accent=COMPARE["accent"]) + 30
    for i, (heading, name, rows) in enumerate((COMPARE["left"], COMPARE["right"])):
        c.card(60, top + i * 440, 960, 420, name, rows, heading=heading, fruit_name=("orange", "green")[i])
    c.source(COMPARE["source"])
    c.save(path)


if __name__ == "__main__":
    globals()[sys.argv[1]](sys.argv[2])
