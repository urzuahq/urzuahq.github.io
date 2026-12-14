"""Figures for blog/podio-orchestrator/.

    python3 -I brand/figures/podio-orchestrator.py        # redraws every image

The switch is podio's two strategies for a task, own agents and outsourced, as in podio's
outsourcing-sweep pre-registration (arms A and C). It is a diagram, so it carries no data.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / ".claude" / "skills" / "blog-figures" / "scripts"))

from figure import C, font  # noqa: E402

OUT = ROOT / "blog" / "podio-orchestrator"

# Colour by meaning: orange is the agent that asked for the work, blue a worker, green the market's reviewer.
SWITCH = {
    "title": "One switch,",
    "accent": "two ways",
    "lanes": [
        ("On its own agents", [
            ("Subagent", "Your own subagent does the work.", "blue", False, "Your subagent works"),
            ("You review", "You read the work and drive the fixes.", "orange", True, "You review it"),
        ]),
        ("Outsourced", [
            ("Workers enter", "Several workers on the market each submit.", "blue", False, "Market workers enter"),
            ("Reviewer ranks, fixes", "A market reviewer ranks and runs the fix rounds.", "green", False, "A reviewer ranks, fixes"),
            ("Certificate", "The approval, tied to one commit and payout.", "green", False, "Certificate"),
            ("You check", "One call checks the certificate.", "orange", True, "One call checks it"),
        ]),
    ],
}


def height(c, w, row):
    lines = len(c.wrap(row, font("sans", c.px["body"]), w - 60))
    return 190 + int((lines - 1) * c.px["body"] * 1.35)


def switch(path, shape):
    c = C(shape)
    wide = shape != "phone"
    top = c.title(SWITCH["title"], accent=SWITCH["accent"]) + (30 if wide else 20)
    gap = 24 if wide else 20
    if wide:
        cols = [(110, 560), (730, 760)]
        for (x, w), (lane, steps) in zip(cols, SWITCH["lanes"]):
            c.label(x, top, lane, px=c.px["mono"])
            y = top + c.px["mono"] + 18
            for i, (name, row, f, accent, _) in enumerate(steps):
                h = height(c, w, row)
                c.card(x, y, w, h, name, [row], fruit_name=f, accent=accent)
                if i < len(steps) - 1:
                    c.arrow([(x + w / 2, y + h + 3), (x + w / 2, y + h + gap - 3)], head=12)
                y += h + gap
    else:
        x, w = 60, 960
        y = top
        for lane, steps in SWITCH["lanes"]:
            c.label(x, y, lane, px=c.px["mono"])
            y += c.px["mono"] + 14
            for i, (_, _, f, accent, short) in enumerate(steps):
                h = 120
                c.card(x, y, w, h, short, [], fruit_name=f, accent=accent)
                if i < len(steps) - 1:
                    c.arrow([(x + w / 2, y + h + 3), (x + w / 2, y + h + gap - 3)], head=12)
                y += h + gap
            y += 14
    c.source("Illustrative")
    c.save(path)


def build():
    OUT.mkdir(parents=True, exist_ok=True)
    switch(OUT / "switch.jpg", "tall")
    switch(OUT / "switch.mobile.jpg", "phone")


if __name__ == "__main__":
    build()
