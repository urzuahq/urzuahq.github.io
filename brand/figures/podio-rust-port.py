"""Figures for blog/podio-rust-port/.

    python3 -I brand/figures/podio-rust-port.py        # redraws every image

Numbers are from GitHub, read 10 December 2026: the merge times of urzuahq/podio pull requests merged
on 10 December (UTC), and the shadow preview in podio#59 and docs/cutover.md. Content lives in the
constants so the wide and phone versions cannot drift.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / ".claude" / "skills" / "blog-figures" / "scripts"))

from figure import C, K, font, fruit, rgb  # noqa: E402

OUT = ROOT / "blog" / "podio-rust-port"

# Colour by meaning: green a merged pull request or a matching answer, yellow a difference that is
# expected, red a difference that must be explained or fixed before the switch.

HOURS = {
    "title": "24 pull requests merged",
    "accent": "in four and a half hours",
    "rows": [("13:00", 1), ("14:00", 7), ("15:00", 4), ("16:00", 10), ("17:00", 1), ("18:00", 1)],
    "note": "Merged on 10 December, by hour (UTC). First at 13:35, last at 18:04. Ports, tests and the records that planned them.",
    "source": "Source: merge times of urzuahq/podio #35 to #60, read 10 Dec 2026",
}

SHADOW = {
    "title": "26 read commands asked of both engines:",
    "accent": "20 answered the same",
    "groups": [("green", 20), ("yellow", 4), ("red", 2)],
    "legend": [
        ("green", "Same answer: 20"),
        ("yellow", "The old build lacks the command: 4"),
        ("red", "A real difference to fix first: 2"),
    ],
    "source": "Source: podio#59 and docs/cutover.md, preview on a copy of the store, 10 Dec 2026",
}


def rect(c, x, y, w, h, fill):
    c.d.rectangle([x * K, y * K, (x + w) * K, (y + h) * K], fill=fill)


def write(c, x, y, s, role, px, fill=None):
    c.d.text((x * K, y * K), s, font=font(role, px), fill=fill or rgb("ink"))


def note(c, y, s, px):
    for j, ln in enumerate(c.wrap(s, font("sans", px), c.w - 2 * c.margin)):
        c.text(c.margin, y + j * px * 1.3, ln, px=px)


def hours(path, shape):
    c = C(shape)
    top = c.title(HOURS["title"], accent=HOURS["accent"]) + 40
    if shape != "phone":
        x0, bar_x, unit, bar_h, pitch, name_px, num_px = 110, 330, 95, 70, 104, 40, 52
    else:
        x0, bar_x, unit, bar_h, pitch, name_px, num_px = 60, 250, 64, 60, 88, 36, 44
    y = top
    for label, n in HOURS["rows"]:
        c.label(x0, y + (bar_h - name_px) / 2 - 4, label, px=name_px, fill=rgb("ink"))
        rect(c, bar_x, y, n * unit, bar_h, fruit("green"))
        write(c, bar_x + n * unit + 20, y + (bar_h - num_px) / 2 - 6, str(n), "display", num_px)
        y += pitch
    note(c, y + 20, HOURS["note"], 48 if shape != "phone" else 40)
    c.source(HOURS["source"])
    c.save(path)


def shadow(path, shape):
    c = C(shape)
    top = c.title(SHADOW["title"], accent=SHADOW["accent"]) + 50
    size, gap, cols, x = (84, 16, 13, 110) if shape != "phone" else (78, 12, 10, 60)
    i = 0
    for f, k in SHADOW["groups"]:
        for _ in range(k):
            rect(c, x + (i % cols) * (size + gap), top + (i // cols) * (size + gap), size, size, fruit(f))
            i += 1
    y = top + -(-i // cols) * (size + gap) + 50
    px, pitch = (48, 72) if shape != "phone" else (40, 58)
    for j, (f, text) in enumerate(SHADOW["legend"]):
        rect(c, c.margin, y + j * pitch + 6, 40, 40, fruit(f))
        c.text(c.margin + 60, y + j * pitch, text, px=px)
    c.source(SHADOW["source"])
    c.save(path)


FIGS = {"hours": hours, "shadow": shadow}


def build():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, fn in FIGS.items():
        fn(OUT / f"{name}.jpg", "tall")
        fn(OUT / f"{name}.mobile.jpg", "phone")


if __name__ == "__main__":
    build()
