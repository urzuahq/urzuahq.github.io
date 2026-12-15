"""Figures for blog/outsourcing-exploratory/.

    python3 -I brand/figures/outsourcing-exploratory.py        # redraws every image

Both charts are podio outsourcing-sweep report.md at 4ddba2e, section 3.2 (cells X5-adv and X6-k).
Exploratory and provisional: final data cutoff 2026-12-15T02:18:23Z, no runs in flight.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / ".claude" / "skills" / "blog-figures" / "scripts"))

from figure import C, K, font, fruit, rgb  # noqa: E402

OUT = ROOT / "blog" / "outsourcing-exploratory"

# Colour by meaning: orange is checked by the delegating agent, green by a market reviewer, blue is a one-shot verdict.
ADV = {
    "file": "adversarial-accepted",
    "title": "PROVISIONAL:",
    "accent": "A' and D accepted 65%",
    "rows": [
        ("A", 41, 100.0, "orange"),
        ("A'", 41, 65.9, "orange"),
        ("B", 40, 97.5, "orange"),
        ("C", 8, 100.0, "green"),
        ("C-council", 10, 90.0, "green"),
        ("D", 40, 65.0, "blue"),
    ],
    "note": "Provisional, no test. Cell X5-adv.",
    "source": "Source: podio report 4ddba2e, section 3.2, 15 Dec 2026",
}

MANY = {
    "file": "many-defects-accepted",
    "title": "PROVISIONAL:",
    "accent": "B accepted 72.5%",
    "rows": [
        ("A", 70, 94.3, "orange"),
        ("A'", 70, 98.6, "orange"),
        ("B", 69, 72.5, "orange"),
    ],
    "note": "Provisional, no test. Cell X6-k. B: 4 false rejects, median verification 446K vs 312K and 380K.",
    "source": "Source: podio report 4ddba2e, section 3.2, 15 Dec 2026",
}


def chart(path, shape, spec):
    c = C(shape)
    wide = shape != "phone"
    top = c.title(spec["title"], accent=spec["accent"]) + (50 if wide else 36)
    mono, body = c.px["mono"], c.px["body"]
    if wide:
        name_x, x0, x1, pitch, bh = 60, 330, 1000, 110 if len(spec['rows']) > 3 else 170, 56
    else:
        name_x, x0, x1, pitch, bh = 60, 60, 600, 94, 40
    sx = lambda v: x0 + v / 100 * (x1 - x0)
    f_mono = font("mono", mono)
    rows = spec["rows"]
    last = top + mono + 20 + (len(rows) - 1) * pitch + (0 if wide else mono + 12) + bh
    for v in (0, 25, 50, 75, 100):
        w = c.d.textlength(f"{v}%", font=f_mono) / K
        c.d.text(((sx(v) - w / 2) * K, top * K), f"{v}%", font=f_mono, fill=rgb("muted"))
        c.d.line([sx(v) * K, (top + mono + 10) * K, sx(v) * K, (last + 10) * K], fill=rgb("rule"), width=2 * K)
    y = top + mono + 20
    for name, n, val, f in rows:
        by = y if wide else y + mono + 12
        label = name
        c.label(name_x, y + (bh - mono) / 2 - 4 if wide else y, label, px=mono, fill=rgb("ink"))
        c.d.rounded_rectangle([x0 * K, by * K, sx(val) * K, (by + bh) * K], radius=8 * K, fill=fruit(f))
        c.text(sx(val) + 16, by + (bh - body) / 2 - 6, f"{val:g}% (n={n})", role="display", px=body)
        y += pitch
    ny = last + 36
    for j, ln in enumerate(c.wrap(spec["note"], font("sans", body), c.w - 2 * c.margin)):
        c.text(c.margin, ny + j * body * 1.3, ln, px=body)
    c.source(spec["source"])
    c.save(path)


def build():
    OUT.mkdir(parents=True, exist_ok=True)
    for spec in (ADV, MANY):
        chart(OUT / f"{spec['file']}.jpg", "tall", spec)
        chart(OUT / f"{spec['file']}.mobile.jpg", "phone", spec)


if __name__ == "__main__":
    build()
