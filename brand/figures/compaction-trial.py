"""Figures for blog/compaction-trial/.

    python3 -I brand/figures/compaction-trial.py        # redraws every image

Numbers are from decision-agent-kit at 103c1a6: docs/evidence/ADR-12/list-budget-replay.txt
(the replay of 9 recorded compactions, 727 names used afterwards) and ADR-12's success criteria.
Content lives in the constants so the wide and phone versions cannot drift.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / ".claude" / "skills" / "blog-figures" / "scripts"))

from figure import C, K, font, fruit, rgb  # noqa: E402

OUT = ROOT / "blog" / "compaction-trial"

# Colour by meaning: blue is what the harness's own summary keeps, green the most a list could add
# on top.

REPLAY = {
    "title": "A list could lift the summary",
    "accent": "from 29% to 36% at most",
    "rows": [
        ("Summary alone", "blue", 29),
        ("+ 2,000-char list (trial)", "green", 36),
        ("+ 4,000-char list", "green", 42),
    ],
    "note": "Names used afterwards that the summary held, over 9 recorded compactions. List bars assume every listed name is kept. The trial's target is 34%.",
    "source": "Source: decision-agent-kit ADR-12 replay, 29 Nov 2026",
}


def rect(c, x, y, w, h, fill):
    c.d.rectangle([x * K, y * K, (x + w) * K, (y + h) * K], fill=fill)


def write(c, x, y, s, role, px, fill=None):
    c.d.text((x * K, y * K), s, font=font(role, px), fill=fill or rgb("ink"))


def replay(path, shape):
    c = C(shape)
    top = c.title(REPLAY["title"], accent=REPLAY["accent"]) + 50
    if shape != "phone":
        x0, bar_x, bar_w, bar_h, pitch, name_px, num_px, note_px = 110, 740, 680, 72, 130, 36, 48, 48
    else:
        x0, bar_x, bar_w, bar_h, pitch, name_px, num_px, note_px = 60, 60, 760, 60, 150, 34, 42, 40
    scale = bar_w / 50
    y = top
    for name, f, value in REPLAY["rows"]:
        if shape != "phone":
            c.label(x0, y + (bar_h - name_px) / 2 - 4, name, px=name_px, fill=rgb("ink"))
            by = y
        else:
            c.label(x0, y, name, px=name_px, fill=rgb("ink"))
            by = y + 50
        rect(c, bar_x, by, value * scale, bar_h, fruit(f))
        nx = bar_x + value * scale + 18
        write(c, nx, by + (bar_h - num_px) / 2 - 6, f"{value}%", "display", num_px)
        y += pitch
    ny = y + 10
    for j, ln in enumerate(c.wrap(REPLAY["note"], font("sans", note_px), c.w - 2 * c.margin)):
        c.text(c.margin, ny + j * note_px * 1.3, ln, px=note_px)
    c.source(REPLAY["source"])
    c.save(path)


def build():
    OUT.mkdir(parents=True, exist_ok=True)
    replay(OUT / "replay.jpg", "tall")
    replay(OUT / "replay.mobile.jpg", "phone")


if __name__ == "__main__":
    build()
