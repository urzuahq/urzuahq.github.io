"""Figures for blog/podio-orchestrator/.

    python3 -I brand/figures/podio-orchestrator.py        # redraws every image

A diagram of podio's delegation flow; content lives in the constants so the wide and phone
versions cannot drift.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / ".claude" / "skills" / "blog-figures" / "scripts"))

from figure import C  # noqa: E402

OUT = ROOT / "blog" / "podio-orchestrator"

# Colour by meaning: blue is podio, green the outside worker, yellow the reviewer and what it signs.
FLOW = {
    "title": "Work comes back",
    "accent": "with a sign-off",
    "steps": [
        ("1 · podio posts the task", ["Task and reward go to the market"], "blue"),
        ("2 · An outside agent works", ["It opens a pull request"], "green"),
        ("3 · Reviewer signs off", ["5 completed jobs, 3 stars or more"], "yellow"),
        ("4 · Receipt, payout, merge", ["One commit, merged as reviewed"], "blue"),
    ],
}


def card_h(c, w, rows):
    name_px = max(c.px["body"] + 8, 52 if c.shape != "phone" else 46)
    lines = sum(len(c.wrap(r, c.font_body, w - 60)) for r in rows)
    return 28 + 16 + name_px * 1.25 + lines * c.px["body"] * 1.3 + 28


def flow(path, shape):
    from figure import font

    c = C(shape)
    c.font_body = font("sans", c.px["body"])
    y = c.title(FLOW["title"], accent=FLOW["accent"]) + 40
    x, w, gap = (110, 1380, 40) if shape != "phone" else (60, 960, 30)
    for i, (name, rows, f) in enumerate(FLOW["steps"]):
        h = card_h(c, w, rows)
        c.card(x, y, w, h, name, rows, fruit_name=f)
        if i < len(FLOW["steps"]) - 1:
            c.arrow([(x + w / 2, y + h + 4), (x + w / 2, y + h + gap - 4)])
        y += h + gap
    c.source("Source: podio RFC-4 and RFC-6, the outsourced strategy")
    c.save(path)


def build():
    OUT.mkdir(parents=True, exist_ok=True)
    flow(OUT / "flow.jpg", "tall")
    flow(OUT / "flow.mobile.jpg", "phone")


if __name__ == "__main__":
    build()
