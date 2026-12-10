"""Figures for blog/from-protected-paths-to-system-1/.

    python3 -I brand/figures/from-protected-paths-to-system-1.py all
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / ".claude" / "skills" / "blog-figures" / "scripts"))

from figure import BAND, C, K, font, fruit, rgb  # noqa: E402

OUT = ROOT / "blog" / "from-protected-paths-to-system-1"


def center(c, cx, y, s, role, px, fill=None):
    w = c.d.textlength(s, font=font(role, px)) / K
    c.d.text(((cx - w / 2) * K, y * K), s, font=font(role, px), fill=fill or rgb("ink"))


SYSTEMS = {
    "title": "Risk classes set how",
    "accent": "far up",
    "tiers": [
        ("System 2", "LLM inference", []),
        ("System 1", "A decision model", ["Scores each change"]),
        ("System 0", "Fast deterministic checks", ["urzua, linters, tests"]),
    ],
    "source": "",
}


# Colour by meaning, as on the System tags: System 0 green, System 1 yellow, System 2 orange.
SYSTEM_FRUIT = ("orange", "yellow", "green")


def systems(path, shape):
    c = C(shape)
    top = c.title(SYSTEMS["title"], accent=SYSTEMS["accent"]) + 60
    x, w, gap = (110, 1380, 80) if shape == "tall" else (60, 960, 70)
    name_h, row_h = (65, 62) if shape == "tall" else (57, 55)
    y = top
    for i, (heading, name, rows) in enumerate(SYSTEMS["tiers"]):
        h = 28 + BAND + 47 + name_h + len(rows) * row_h + 40
        c.card(x, y, w, h, name, rows, heading=heading, fruit_name=SYSTEM_FRUIT[i])
        if i < 2:
            c.arrow([(x + w / 2, y + h + gap - 6), (x + w / 2, y + h + 6)])
        y += h + gap
    c.source(SYSTEMS["source"])
    c.save(path)


REVERTS = {
    "title": "Reverts per 1,000 changes fell from 4.9 to",
    "accent": "1.6",
    "axis": "Reverts per 1,000 changes",
    "bars": [("June", 4.9), ("October", 1.6)],
    "side": ("Meanwhile", ["Changes merged each month grew more than sevenfold"]),
    "source": "Source: Claude Code team, Our PRs doubled every 45 days, 8 December 2026. Web and desktop, mobile and CLI repositories.",
}


def reverts(path, shape):
    c = C(shape)
    top = c.title(REVERTS["title"], accent=REVERTS["accent"]) + 20
    c.label(c.margin, top, REVERTS["axis"], px=36)
    if shape != "phone":
        base, unit, bw = 720, 56, 190
        xs = [150, 400]
        c.card(850, 400, 640, 300, REVERTS["side"][0], REVERTS["side"][1])
    else:
        base, unit, bw = 790, 50, 260
        xs = [140, 540]
        c.card(60, 880, 960, 220, REVERTS["side"][0], REVERTS["side"][1])
    c.d.line([(c.margin * K, base * K), ((c.w - c.margin if shape == "phone" else 800) * K, base * K)], fill=rgb("ink"), width=3 * K)
    for (name, val), x in zip(REVERTS["bars"], xs):
        bh = val * unit
        c.box(x, base - bh, bw, bh, fill=fruit("red"), outline=fruit("red"), width=1, radius=6)
        center(c, x + bw / 2, base - bh - 80, f"{val}", "display", 60)
        center(c, x + bw / 2, base + 16, name.upper(), "mono", 36, rgb("muted"))
    c.source(REVERTS["source"])
    c.save(path)


FLOW = {
    "title": "Skipping the person takes a",
    "accent": "low-risk score",
    "model": ("System 1", "A decision model", ["Scores each protected diff"]),
    "low": ("Low risk", "Goes through", ["Without the person"]),
    "rest": ("The rest", "Still waits", ["For the person"]),
    "source": "",
}


def flow(path, shape):
    c = C(shape)
    top = c.title(FLOW["title"], accent=FLOW["accent"]) + 30
    if shape == "wide":
        h = 236
        c.card(110, top, 1380, h, FLOW["model"][1], FLOW["model"][2], heading=FLOW["model"][0], fruit_name="yellow")
        y2 = top + h + 90
        c.card(110, y2, 670, h, FLOW["low"][1], FLOW["low"][2], heading=FLOW["low"][0], fruit_name="green")
        c.card(820, y2, 670, h, FLOW["rest"][1], FLOW["rest"][2], heading=FLOW["rest"][0], fruit_name="orange")
        c.arrow([(445, top + h + 6), (445, y2 - 6)], width=6)
        c.arrow([(1155, top + h + 6), (1155, y2 - 6)])
    else:
        h = 216
        c.card(60, top, 960, h, FLOW["model"][1], FLOW["model"][2], heading=FLOW["model"][0], fruit_name="yellow")
        y1, y2 = top + h + 80, top + h + 80 + h + 40
        mb = top + h
        c.card(130, y1, 820, h, FLOW["low"][1], FLOW["low"][2], heading=FLOW["low"][0], fruit_name="green")
        c.card(130, y2, 820, h, FLOW["rest"][1], FLOW["rest"][2], heading=FLOW["rest"][0], fruit_name="orange")
        c.arrow([(90, mb + 6), (90, y1 + 100), (124, y1 + 100)], width=6)
        c.arrow([(990, mb + 6), (990, y2 + 100), (956, y2 + 100)])
    c.source(FLOW["source"])
    c.save(path)


CONDITIONS = {
    "title": "Before go-live, three",
    "accent": "conditions",
    "items": [
        ("Never decides the gate", ["A change to garita's own configuration or the CI workflows stays with a person, whatever the score."]),
        ("Holds when unsure", ["A change the model cannot score with confidence waits for the person."]),
        ("Is measured", ["We count what it let through, what it held back, and how often the person overrode it."]),
    ],
    "source": "",
}


def card_h(c, w, name, rows):
    name_px = max(c.px["body"] + 8, 52 if c.shape != "phone" else 46)
    lines = sum(len(c.wrap(r, font("sans", c.px["body"]), w - 60)) for r in rows)
    return 28 + BAND + name_px * 1.25 + lines * c.px["body"] * 1.3 + 24


# Colour by meaning: the first two hand the change to a person (orange), the third is a count (yellow).
CONDITION_FRUIT = ("orange", "orange", "yellow")


def conditions(path, shape):
    c = C(shape)
    if shape == "phone":
        c.px = {**c.px, "body": 40}
    top = c.title(CONDITIONS["title"], accent=CONDITIONS["accent"]) + 50
    x, w, gap = (110, 1380, 40) if shape == "tall" else (60, 960, 36)
    y = top
    for (name, rows), fruit_name in zip(CONDITIONS["items"], CONDITION_FRUIT):
        h = card_h(c, w, name, rows)
        c.card(x, y, w, h, name, rows, fruit_name=fruit_name)
        y += h + gap
    c.source(CONDITIONS["source"])
    c.save(path)


FIGS = {
    "systems": (systems, "tall"),
    "reverts": (reverts, "wide"),
    "flow": (flow, "wide"),
    "conditions": (conditions, "tall"),
}


def build():
    for name, (fn, wide_shape) in FIGS.items():
        fn(OUT / f"{name}.jpg", wide_shape)
        fn(OUT / f"{name}.mobile.jpg", "phone")


if __name__ == "__main__":
    build()
