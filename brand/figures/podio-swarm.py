"""Figures for blog/podio-swarm/.

    python3 -I brand/figures/podio-swarm.py        # redraws every image

The patterns are the three in Letta's "Studying Swarm Architectures", read 30 December 2026, with where
podio stands at 36b921a. The costs are the table in blog/fan-out-scaling/.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / ".claude" / "skills" / "blog-figures" / "scripts"))

from figure import C, K, font, fruit, rgb  # noqa: E402

OUT = ROOT / "blog" / "podio-swarm"

# Colour by meaning: green is the highest speedup in Letta's test, yellow the middle one, orange the lowest.
PATTERNS = {
    "title": "Three swarms,",
    "accent": "and podio",
    "rows": [
        ("Message Board", "Workers talk to each other.", "+42.3% · podio: no", "podio's task agents can't.", "green"),
        ("Dynamic Workflows", "A program starts the workers.", "+32.8% · podio: possible, not used yet", "podio's agents can, four at a time.", "yellow"),
        ("Metaharness", "One orchestrator, separate workers.", "+12.6% · podio: its own shape", "podio adds domain agents between.", "orange"),
    ],
    "source": "Speedups: Letta, Dec 2026. Opus 5.5, one of two tasks",
}

COST = {
    "title": "What coordinating",
    "accent": "costs",
    "n": [1, 3, 5, 10, 20],
    "market": [0.45, 0.45, 0.45, 0.45, 0.45],
    "subagents": [0.15, 0.21, 0.28, 0.53, 0.80],
    "source": "Test network, Dec 2026. Our own workers, their cost left out",
}


def patterns(path, shape):
    c = C(shape)
    phone = shape == "phone"
    x, w = c.margin, c.w - 2 * c.margin
    y = c.title(PATTERNS["title"], accent=PATTERNS["accent"], px=72 if phone else None, y=60 if phone else None) + (24 if phone else 40)
    h, gap = (290, 26) if phone else (310, 28)
    for name, what, stand, detail, col in PATTERNS["rows"]:
        c.card(x, y, w, h, name, [what, detail], heading=stand, fruit_name=col)
        y += h + gap
    c.source(PATTERNS["source"])
    c.save(path)


def cost(path, shape):
    c = C(shape)
    phone = shape == "phone"
    top = c.title(COST["title"], accent=COST["accent"]) + (70 if phone else 60)
    left, right = c.margin + 130, c.w - c.margin - (30 if phone else 330)
    bottom = c.h - (330 if phone else 230)
    px = lambda n: left + (n - 1) / 19 * (right - left)
    py = lambda v: bottom - v / 0.9 * (bottom - top)
    mono = c.px["mono"]
    for v in (0, 0.2, 0.4, 0.6, 0.8):
        c.d.line([left * K, py(v) * K, right * K, py(v) * K], fill=rgb("rule"), width=2 * K)
        c.text(c.margin, py(v) - mono * 0.6, f"${v:.2f}", role="mono", px=mono, fill=rgb("muted"))
    for n in COST["n"]:
        s = str(n)
        tw = c.d.textlength(s, font=font("mono", mono)) / K
        c.text(px(n) - tw / 2, bottom + 22, s, role="mono", px=mono, fill=rgb("muted"))
    c.text(left, bottom + 22 + mono * 1.5, "Number of workers", role="mono", px=mono, fill=rgb("muted"))
    for key, col in (("subagents", "orange"), ("market", "blue")):
        pts = [(px(n), py(v)) for n, v in zip(COST["n"], COST[key])]
        c.d.line([(a * K, b * K) for a, b in pts], fill=fruit(col), width=7 * K)
        for a, b in pts:
            r = 12
            c.d.ellipse([(a - r) * K, (b - r) * K, (a + r) * K, (b + r) * K], fill=fruit(col), outline=rgb("ink"), width=3 * K)
    body = c.px["body"]
    labels = (("Subagents", "$0.80", 0.80), ("Market", "$0.45", 0.45))
    for name, val, v in labels:
        if phone:
            tw = c.d.textlength(f"{name} {val}", font=font("sans", body)) / K
            c.text(right - tw, py(v) - body * 1.7 if name == "Subagents" else py(v) + body * 0.5, f"{name} {val}", px=body)
        else:
            c.text(right + 34, py(v) - body * 0.65, name, px=body)
            c.text(right + 34, py(v) + body * 0.6, val, px=body, fill=rgb("muted"))
    c.source(COST["source"])
    c.save(path)


def build():
    OUT.mkdir(parents=True, exist_ok=True)
    patterns(OUT / "patterns.jpg", "tall")
    patterns(OUT / "patterns.mobile.jpg", "phone")
    cost(OUT / "cost.jpg", "wide")
    cost(OUT / "cost.mobile.jpg", "phone")


if __name__ == "__main__":
    build()
