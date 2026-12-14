"""Figures for blog/outsourcing-rank-then-review/.

    python3 -I brand/figures/outsourcing-rank-then-review.py        # redraws every image

The flow is arm C's three-step workflow at N above 1 in podio's outsourcing-sweep pre-registration
(C's workflow at N > 1, What the delegator sees). It is a diagram, so it carries no data.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / ".claude" / "skills" / "blog-figures" / "scripts"))

from figure import C  # noqa: E402

OUT = ROOT / "blog" / "outsourcing-rank-then-review"

# Colour by meaning: blue is neutral, green is checking by a market reviewer, orange is checking by the delegating agent.
FLOW = {
    "title": "The delegator acts",
    "accent": "twice",
    "steps": [
        ("Entries · touch 1", "Dispatch; 10 workers each enter.", "blue", True),
        ("Rank", "A reviewer ranks. Rank 1 wins.", "green", False),
        ("Review loop", "Winner fixes, reviewer reviews.", "green", False),
        ("Certificate", "Reviewer approval, on record.", "green", False),
        ("Accept · touch 2", "One call, then check the proof.", "orange", True),
    ],
    "source": "Illustrative",
}


def flow(path, shape):
    c = C(shape)
    top = c.title(FLOW["title"], accent=FLOW["accent"]) + (36 if shape != "phone" else 24)
    x, w, gap = (110, 1380, 34) if shape != "phone" else (60, 960, 22)
    h = 182
    y = top
    for i, (name, row, f, accent) in enumerate(FLOW["steps"]):
        c.card(x, y, w, h, name, [row], fruit_name=f, accent=accent)
        if i < len(FLOW["steps"]) - 1:
            c.arrow([(x + w / 2, y + h + 3), (x + w / 2, y + h + gap - 3)], head=14)
        y += h + gap
    c.source(FLOW["source"])
    c.save(path)


def build():
    OUT.mkdir(parents=True, exist_ok=True)
    flow(OUT / "flow.jpg", "tall")
    flow(OUT / "flow.mobile.jpg", "phone")


if __name__ == "__main__":
    build()
