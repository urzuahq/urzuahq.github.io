"""Figures for blog/outsourcing-quality-held/.

    python3 -I brand/figures/outsourcing-quality-held.py      # redraws every image

Data is copied from podio's outsourcing-sweep findings report at 961a86b: H5 from section 2.6,
completion rates from section 2.5.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / ".claude" / "skills" / "blog-figures" / "scripts"))

from figure import C, K, font, fruit, rgb  # noqa: E402

OUT = ROOT / "blog" / "outsourcing-quality-held"
SOURCE = "Source: podio sweep report 961a86b"

H5 = {
    "title": "No more defects got through",
    "accent": "than with delegator review",
    "note": "C minus B. Bar: 95% upper bound. Tick: the 0.10 margin.",
    "axis": (-0.01, 0.12),
    "ticks": [0.0, 0.05, 0.10],
    "margin": 0.10,
    "rows": [
        ("Must defect through", "0/47 vs 0/47", 0.000, 0.054),
        ("False rejection", "1/47 vs 0/47", 0.021, 0.090),
        ("False rejection, post-freeze", "0/47 vs 0/47", 0.000, 0.054),
    ],
    "source": SOURCE + ", section 2.6",
}

DONE = {
    "title": "Fewer council runs finished,",
    "accent": "on small counts",
    "note": "Share of runs completed, with a Wilson 95% interval.",
    "axis": (0.4, 1.0),
    "ticks": [0.4, 0.6, 0.8, 1.0],
    "rows": [
        ("C", "60/62", 0.968, 0.89, 0.991, "green"),
        ("C+spot", "9/10", 0.900, 0.596, 0.982, "green"),
        ("C-council", "8/10", 0.800, 0.49, 0.943, "green"),
        ("D", "27/27", 1.000, 0.875, 1.0, "blue"),
    ],
    "source": SOURCE + ", section 2.5",
}


def scale(c, wide, lo, hi):
    x0, x1 = (110, 1180) if wide else (80, 760)
    return lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0), x0, x1


def axis(c, sx, ticks, top, bottom, fmt):
    f = font("mono", c.px["mono"])
    for v in ticks:
        t = fmt(v)
        w = c.d.textlength(t, font=f) / K
        c.d.text(((sx(v) - w / 2) * K, top * K), t, font=f, fill=rgb("muted"))
        c.d.line([sx(v) * K, (top + c.px["mono"] + 14) * K, sx(v) * K, bottom * K], fill=rgb("rule"), width=2 * K)


def dot(c, x, y, r=15, f="ink"):
    c.d.ellipse([(x - r) * K, (y - r) * K, (x + r) * K, (y + r) * K], fill=rgb("ink") if f == "ink" else fruit(f), outline=rgb("ink"), width=3 * K)


def h5(path, shape):
    c = C(shape)
    wide = shape != "phone"
    spec = H5
    top = c.title(spec["title"], accent=spec["accent"]) + 36
    body, mono = c.px["body"], c.px["mono"]
    sx, x0, x1 = scale(c, wide, *spec["axis"])
    pitch = 200 if wide else 180
    first = top + mono + 50
    last = first + len(spec["rows"]) * pitch - 40
    axis(c, sx, spec["ticks"], top, last, lambda v: f"{v:.2f}")
    mx = sx(spec["margin"])
    y = first
    for name, counts, pt, bound in spec["rows"]:
        c.text(c.margin, y, name, px=body)
        cw = c.d.textlength(counts, font=font("mono", mono)) / K
        by = y + body * 1.3 + 30
        c.d.rounded_rectangle([sx(pt) * K, (by - 9) * K, sx(bound) * K, (by + 9) * K], radius=9 * K, fill=fruit("green"))
        dot(c, sx(pt), by)
        c.d.line([mx * K, (by - 34) * K, mx * K, (by + 34) * K], fill=rgb("ink"), width=5 * K)
        bl = f"bound {bound:.3f}"
        bw = c.d.textlength(bl.upper(), font=font("mono", mono)) / K
        if wide:
            c.label(sx(bound) - bw, by + 22, bl, px=mono, fill=rgb("ink"))
            c.label(c.w - c.margin - cw, y + 4, counts, px=mono, fill=rgb("ink"))
        else:
            c.label(c.margin, by + 22, f"{counts} · {bl}", px=mono, fill=rgb("ink"))
        y += pitch
    if wide:
        c.text(mx - 120, last + 16, "margin 0.10", role="mono", px=mono)
    ny = last + 16 + (mono * 1.5 + 20 if wide else 0)
    for j, ln in enumerate(c.wrap(spec["note"], font("sans", body), c.w - 2 * c.margin)):
        c.text(c.margin, ny + j * body * 1.3, ln, px=body)
    c.source(spec["source"])
    c.save(path)


def done(path, shape):
    c = C(shape)
    wide = shape != "phone"
    spec = DONE
    top = c.title(spec["title"], accent=spec["accent"]) + 36
    body, mono = c.px["body"], c.px["mono"]
    sx, x0, x1 = scale(c, wide, *spec["axis"])
    pitch = 130 if wide else 130
    first = top + mono + 50
    last = first + len(spec["rows"]) * pitch - 30
    axis(c, sx, spec["ticks"], top, last, lambda v: f"{v:.1f}")
    y = first
    for name, counts, rate, lo, hi, f in spec["rows"]:
        c.text(c.margin, y, f"{name}  {counts}", px=body)
        by = y + body * 1.3 + 28
        c.d.rounded_rectangle([sx(lo) * K, (by - 9) * K, sx(hi) * K, (by + 9) * K], radius=9 * K, fill=fruit(f))
        dot(c, sx(rate), by)
        c.text(sx(hi) + 24, by - body * 0.65, f"{rate:.3f}", role="display", px=body)
        y += pitch
    ny = last + 70
    for j, ln in enumerate(c.wrap(spec["note"], font("sans", body), c.w - 2 * c.margin)):
        c.text(c.margin, ny + j * body * 1.3, ln, px=body)
    c.source(spec["source"])
    c.save(path)


def build():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, fn in (("h5", h5), ("completion", done)):
        fn(OUT / f"{name}.jpg", "tall")
        fn(OUT / f"{name}.mobile.jpg", "phone")


if __name__ == "__main__":
    build()
