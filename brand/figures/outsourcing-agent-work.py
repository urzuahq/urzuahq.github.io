"""Figures for blog/outsourcing-agent-work/.

    python3 -I brand/figures/outsourcing-agent-work.py        # redraws every image

The three arms are those of podio's outsourcing-sweep test plan. Content lives in constants so the
wide and phone versions cannot drift.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / ".claude" / "skills" / "blog-figures" / "scripts"))

from figure import C  # noqa: E402

OUT = ROOT / "blog" / "outsourcing-agent-work"

# Colour by meaning: orange is checking done by the delegating agent, green is checking done by a reviewer.
ARMS = {
    "title": "Who",
    "accent": "checks",
    "cards": [
        ("ARM A · LOCAL", "Subagent", [
            "A local subagent does the work.",
            "The delegator reviews it and drives the fixes.",
        ], "orange"),
        ("ARM B · MARKET", "Self-check", [
            "A market worker does the work.",
            "The delegator reviews, picks and asks for revisions.",
        ], "orange"),
        ("ARM C · MARKET", "Gated", [
            "A market worker does the work.",
            "A reviewer or council runs the rounds.",
            "The delegator gets the work and the certificate.",
        ], "green"),
    ],
    "source": "Source: podio's outsourcing-sweep test plan",
}


def arms(path, shape):
    c = C(shape)
    top = c.title(ARMS["title"], accent=ARMS["accent"]) + (40 if shape != "phone" else 32)
    for i, (heading, name, rows, f) in enumerate(ARMS["cards"]):
        if shape == "phone":
            h = 60 + sum(len(c.wrap(r, __import__("figure").font("sans", c.px["body"]), 900)) for r in rows) * c.px["body"] * 1.3 + 66
            h = int(h)
            c.card(60, top, 960, h, f"Arm {heading[4]}: {name}", rows, fruit_name=f)
            top += h + 18
        else:
            c.card(60 + i * 502, top, 476, 840, name, rows, heading=heading, fruit_name=f)
    c.source(ARMS["source"])
    c.save(path)


def build():
    OUT.mkdir(parents=True, exist_ok=True)
    arms(OUT / "arms.jpg", "tall")
    arms(OUT / "arms.mobile.jpg", "phone")


if __name__ == "__main__":
    build()
