"""Figures for blog/outsourcing-verification-cost/.

    python3 -I brand/figures/outsourcing-verification-cost.py        # redraws every image

Numbers are from podio's outsourcing-sweep report (docs/findings/outsourcing-sweep/report.md at
961a86b): section 2.1 for the three tests, 2.2 for N = 5 and N = 10, and 2.3 for the social cost line.
Per-pair ratios are from podio's analysis-final.json (docs/findings/outsourcing-sweep/data/ at 268ef7f).
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / ".claude" / "skills" / "blog-figures" / "scripts"))

from figure import C, K, font, fruit, rgb  # noqa: E402

OUT = ROOT / "blog" / "outsourcing-verification-cost"
SOURCE = "Source: podio sweep report 961a86b, 14 Dec 2026"

# Each row: label, median ratio, interval low, interval high, the line it had to beat.
TESTS = {
    "file": "tests",
    "title": "Checking the certificate cost",
    "accent": "about 6% of reviewing it",
    "rows": [
        ("H1a · C vs B, checking", 0.056, 0.049, 0.060, 0.20),
        ("H1b · C vs A', checking", 0.067, 0.064, 0.086, 0.20),
        ("H2 · C vs A', all spend", 0.084, 0.081, 0.100, 1.00),
    ],
    "note": "Dot: median paired ratio. Bar: 95% interval. Tick: the line to stay under. N of 5 and 10 pooled.",
}

# Shares of B's verification cost; bars, so the market's part shows stacked on the requester's.
SOCIAL = {
    "file": "moved",
    "title": "The review moved to the market,",
    "accent": "it did not vanish",
    "rows": [
        ("B · delegator reviews", [(1.0, "orange")], "1.00"),
        ("C · delegator checks", [(0.056, "blue")], "0.06"),
        ("C · plus market review", [(0.976, "green")], "0.98"),
    ],
    "note": "Share of B's review tokens, medians over 17 pairs. Blue: the delegating agent checking. Green: checking plus the market's reviewers, median per pair.",
}


PAIRS = {
    "title": "Pair by pair: checking stayed small,",
    "accent": "total review did not",
    "panels": [
        ("C checking / B reviewing (H1a)", 0.0, 0.35, (0, 0.1, 0.2, 0.3), 0.20, "blue", {
            "N = 5": [0.059, 0.060, 0.292, 0.056, 0.068, 0.090, 0.053, 0.056, 0.099],
            "N = 10": [0.058, 0.050, 0.058, 0.038, 0.041, 0.049, 0.045, 0.047],
        }),
        ("C checking + market review / B reviewing", 0.5, 1.5, (0.5, 1.0, 1.5), 1.0, "green", {
            "N = 5": [1.048, 1.100, 1.440, 1.057, 1.215, 1.028, 0.664, 0.877, 1.106],
            "N = 10": [0.888, 1.087, 0.896, 0.726, 0.738, 0.965, 0.829, 0.976],
        }),
    ],
    "note": "One dot per pair, 17 pairs. Ticks: the 0.20 line and break-even.",
    "source": "Source: podio sweep data 268ef7f, analysis-final.json",
}


def pairs(path, shape):
    c = C(shape)
    wide = shape != "phone"
    top = c.title(PAIRS["title"], accent=PAIRS["accent"]) + (40 if wide else 24)
    mono = c.px["mono"]
    f_mono = font("mono", mono)
    lx = c.margin
    x0, x1 = (330, 1440) if wide else (220, 1000)
    y = top
    for title, lo, hi, ticks, line, colour, rows in PAIRS["panels"]:
        sx = lambda v, lo=lo, hi=hi: x0 + (v - lo) / (hi - lo) * (x1 - x0)
        c.label(lx, y, title, px=mono, fill=rgb("ink"))
        y += mono + 26
        for v in ticks:
            t = f"{v:g}"
            w = c.d.textlength(t, font=f_mono) / K
            c.d.text(((sx(v) - w / 2) * K, y * K), t, font=f_mono, fill=rgb("muted"))
        y += mono + 30
        for name, vals in rows.items():
            mid = y + 20
            c.label(lx, mid - mono * 0.6, name, px=mono, fill=rgb("muted"))
            c.d.line([sx(lo) * K, mid * K, sx(hi) * K, mid * K], fill=rgb("rule"), width=2 * K)
            c.d.line([sx(line) * K, (mid - 26) * K, sx(line) * K, (mid + 26) * K], fill=rgb("ink"), width=4 * K)
            r = 11 if wide else 10
            for v in vals:
                c.d.ellipse([(sx(v) - r) * K, (mid - r) * K, (sx(v) + r) * K, (mid + r) * K], fill=fruit(colour), outline=rgb("ink"), width=2 * K)
            y += 80 if wide else 70
        y += 40 if wide else 20
    note(c, y, PAIRS["note"])
    c.source(PAIRS["source"])
    c.save(path)


def rect(c, x, y, w, h, fill):
    c.d.rectangle([x * K, y * K, (x + w) * K, (y + h) * K], fill=fill)


def frame(c, spec, wide):
    top = c.title(spec["title"], accent=spec["accent"]) + (50 if wide else 30)
    if wide:
        return top, dict(name_x=110, x0=760, x1=1420, pitch=150, bar_h=56, dy=0)
    return top, dict(name_x=60, x0=60, x1=900, pitch=150, bar_h=48, dy=c.px["mono"] + 14)


def note(c, y, text):
    body = c.px["body"]
    for j, ln in enumerate(c.wrap(text, font("sans", body), c.w - 2 * c.margin)):
        c.text(c.margin, y + j * body * 1.3, ln, px=body)


def tests(path, shape):
    c = C(shape)
    wide = shape != "phone"
    top, g = frame(c, TESTS, wide)
    lo, hi = 0.0, 0.3
    sx = lambda v: g["x0"] + (v - lo) / (hi - lo) * (g["x1"] - g["x0"])
    f_mono = font("mono", c.px["mono"])
    for v in (0, 0.1, 0.2, 0.3):
        lbl = f"{v:g}"
        w = c.d.textlength(lbl, font=f_mono) / K
        c.d.text(((sx(v) - w / 2) * K, top * K), lbl, font=f_mono, fill=rgb("muted"))
    y = top + c.px["mono"] + 40
    for name, med, a, b, line in TESTS["rows"]:
        c.label(g["name_x"], y + (0 if not wide else 8), name, px=c.px["mono"], fill=rgb("ink"))
        by = y + g["dy"]
        mid = by + g["bar_h"] / 2
        c.d.line([sx(lo) * K, mid * K, sx(hi) * K, mid * K], fill=rgb("rule"), width=2 * K)
        if line <= hi:
            c.d.line([sx(line) * K, (by - 6) * K, sx(line) * K, (by + g["bar_h"] + 6) * K], fill=rgb("ink"), width=4 * K)
        c.d.rounded_rectangle([sx(a) * K, (mid - 12) * K, sx(b) * K, (mid + 12) * K], radius=8 * K, fill=fruit("blue"))
        r = 9
        c.d.ellipse([(sx(med) - r) * K, (mid - r) * K, (sx(med) + r) * K, (mid + r) * K], fill=rgb("ink"))
        c.text(sx(b) + 18, mid - c.px["body"] * 0.65, f"{med:.3f}", role="display", px=c.px["body"])
        if line > hi:
            off = f"line: {line:g}, off scale"
            w = c.d.textlength(off.upper(), font=f_mono) / K
            c.label(sx(hi) - w, by + g["bar_h"] + 4, off)
        y += g["pitch"]
    note(c, y + 30, TESTS["note"])
    c.source(SOURCE)
    c.save(path)


def moved(path, shape):
    c = C(shape)
    wide = shape != "phone"
    top, g = frame(c, SOCIAL, wide)
    span = g["x1"] - g["x0"] - (0 if wide else 120)
    y = top + 20
    for name, parts, label in SOCIAL["rows"]:
        c.label(g["name_x"], y + (0 if not wide else 12), name, px=c.px["mono"], fill=rgb("ink"))
        by = y + g["dy"]
        x = g["x0"]
        for share, colour in parts:
            w = max(share * span, 6)
            rect(c, x, by, w, g["bar_h"], fruit(colour))
            x += w
        c.text(x + 18, by + g["bar_h"] / 2 - c.px["body"] * 0.65, label, role="display", px=c.px["body"])
        y += g["pitch"]
    note(c, y + 10, SOCIAL["note"])
    c.source(SOURCE)
    c.save(path)


def build():
    OUT.mkdir(parents=True, exist_ok=True)
    tests(OUT / "tests.jpg", "tall")
    tests(OUT / "tests.mobile.jpg", "phone")
    moved(OUT / "moved.jpg", "tall")
    moved(OUT / "moved.mobile.jpg", "phone")
    pairs(OUT / "pairs.jpg", "tall")
    pairs(OUT / "pairs.mobile.jpg", "phone")


if __name__ == "__main__":
    build()
