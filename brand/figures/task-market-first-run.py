"""Figures for blog/task-market-first-run/.

    python3 -I brand/figures/task-market-first-run.py        # redraws every image

Times are from the public base-sepolia token transfers of the requester and worker wallets
(base-sepolia.blockscout.com, read 10 Dec 2026) and from urzuahq/podio#61. Content lives in the
constants so the wide and phone versions cannot drift.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / ".claude" / "skills" / "blog-figures" / "scripts"))

from figure import C  # noqa: E402

OUT = ROOT / "blog" / "task-market-first-run"

# Colour by meaning: blue is podio (the requester), green the worker, yellow money moving.
RUN = {
    "title": "Posted to paid in",
    "accent": "about a minute",
    "steps": [
        ("18:52:57 · Posted", ["A 0.01 USDC reward leaves podio's wallet"], "blue"),
        ("18:53:12 · Submitted", ["The worker opens a pull request as its entry"], "green"),
        ("18:53:56 · Accepted and paid", ["Accepted by hand; 0.01 USDC to the worker"], "yellow"),
    ],
    "source": "Source: base-sepolia transfers, podio#61, 10 Dec 2026 UTC",
}


def card_h(c, w, rows):
    name_px = max(c.px["body"] + 8, 52 if c.shape != "phone" else 46)
    lines = sum(len(c.wrap(r, c.font_body, w - 60)) for r in rows)
    return 28 + 16 + name_px * 1.25 + lines * c.px["body"] * 1.3 + 28


def run(path, shape):
    from figure import font

    c = C(shape)
    c.font_body = font("sans", c.px["body"])
    top = c.title(RUN["title"], accent=RUN["accent"]) + 40
    x, w, gap = (110, 1380, 40) if shape != "phone" else (60, 960, 30)
    y = top
    for i, (name, rows, f) in enumerate(RUN["steps"]):
        h = card_h(c, w, rows)
        c.card(x, y, w, h, name, rows, fruit_name=f)
        if i < len(RUN["steps"]) - 1:
            c.arrow([(x + w / 2, y + h + 4), (x + w / 2, y + h + gap - 4)])
        y += h + gap
    c.source(RUN["source"])
    c.save(path)


def build():
    OUT.mkdir(parents=True, exist_ok=True)
    run(OUT / "run.jpg", "tall")
    run(OUT / "run.mobile.jpg", "phone")


if __name__ == "__main__":
    build()
