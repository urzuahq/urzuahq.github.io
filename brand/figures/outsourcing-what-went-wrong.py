"""Figures for blog/outsourcing-what-went-wrong/.

    python3 -I brand/figures/outsourcing-what-went-wrong.py        # redraws every image

Numbers are from podio's outsourcing-sweep findings report at 961a86b, section 2.8, last paragraph:
the 24 primary rows that did not end accepted, out of 268 primary rows.
Content lives in the constants so the wide and phone versions cannot drift.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / ".claude" / "skills" / "blog-figures" / "scripts"))

from figure import C, K, font, fruit, rgb  # noqa: E402

OUT = ROOT / "blog" / "outsourcing-what-went-wrong"

# Colour by meaning: green is the certificate check catching a tampered certificate, blue is every other reason.
NOT_ACCEPTED = {
    "title": "Nine of 24 non-accepted runs were",
    "accent": "arm D",
    "rows": [
        ("D, N = 1: no verdict", "blue", 9),
        ("Review file refused", "blue", 5),
        ("Tamper control, refused", "blue", 4),
        ("Tampered push caught", "green", 2),
        ("D: no evaluator named", "blue", 1),
        ("B: dispatch refused", "blue", 1),
        ("C: collect, market 502", "blue", 1),
        ("C-council: false refusal", "blue", 1),
    ],
    "source": "Source: podio report 2.8, 14 Dec 2026",
}


def rect(c, x, y, w, h, fill):
    c.d.rectangle([x * K, y * K, (x + w) * K, (y + h) * K], fill=fill)


def write(c, x, y, s, role, px, fill=None):
    c.d.text((x * K, y * K), s, font=font(role, px), fill=fill or rgb("ink"))


def chart(path, shape):
    c = C(shape)
    top = c.title(NOT_ACCEPTED["title"], accent=NOT_ACCEPTED["accent"]) + 40
    if shape != "phone":
        x0, bar_x, bar_w, bar_h, pitch, name_px, num_px = 110, 800, 600, 70, 110, 44, 48
    else:
        x0, bar_x, bar_w, bar_h, pitch, name_px, num_px = 60, 60, 800, 30, 94, 38, 42
    scale = bar_w / 9
    y = top
    for name, f, value in NOT_ACCEPTED["rows"]:
        if shape != "phone":
            write(c, x0, y + (bar_h - name_px) / 2 - 4, name, "sans", name_px)
            by = y
        else:
            write(c, x0, y, name, "sans", name_px)
            by = y + 52
        rect(c, bar_x, by, value * scale, bar_h, fruit(f))
        if shape != "phone":
            write(c, bar_x + value * scale + 18, by + (bar_h - num_px) / 2 - 6, str(value), "display", num_px)
        else:
            write(c, c.w - c.margin - 30, y - 4, str(value), "display", num_px)
        y += pitch
    c.source(NOT_ACCEPTED["source"])
    c.save(path)


def build():
    OUT.mkdir(parents=True, exist_ok=True)
    chart(OUT / "not-accepted.jpg", "tall")
    chart(OUT / "not-accepted.mobile.jpg", "phone")


if __name__ == "__main__":
    build()
