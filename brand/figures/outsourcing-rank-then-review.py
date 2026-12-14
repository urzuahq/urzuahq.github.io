"""Figures for blog/outsourcing-rank-then-review/.

    python3 -I brand/figures/outsourcing-rank-then-review.py        # redraws every image

The flow is arm C's three-step workflow at N above 1 in podio's outsourcing-sweep pre-registration
(C's workflow at N > 1, What the delegator sees). It is a diagram, so it carries no data.

The scaling figures come from podio's findings report and data at 377e10c. Workers: analysis-final.json,
social_cost.pairs (medians per N over H1a's pairs) and family per_N (H1a, H2) with social_cost.per_N.
Panel: analysis-explore.json, strata.panel_size.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / ".claude" / "skills" / "blog-figures" / "scripts"))

from figure import C, K, font, fruit, rgb  # noqa: E402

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


SOURCE = "Testnet, market = our own Claude sessions · podio sweep 377e10c"

# Medians per run over H1a's pairs, task M1 only: B's own review, C's check, C's market reviewers.
WORKERS = {
    "title": "Five workers, then",
    "accent": "ten",
    "groups": [
        ("5 workers · 9 pairs", 552_275, 31_367, 532_843),
        ("10 workers · 8 pairs", 647_436, 31_382, 551_687),
    ],
    "axis": (0, 800_000, 100_000),
    "note": "Medians per run, task M1 only. C's two parts are separate medians.",
}

# Paired ratios with bootstrap 95% intervals, per N. Descriptive: two points, no trend fitted.
RATIOS = {
    "title": "Ratios at five and",
    "accent": "ten workers",
    "rows": [
        ("C's check / B's review", [(5, 0.060, 0.056, 0.099), (10, 0.048, 0.041, 0.054)], "orange"),
        ("C's total / A' total", [(5, 0.107, 0.081, 0.139), (10, 0.080, 0.073, 0.085)], "orange"),
        ("Both sides' review / B's", [(5, 1.057, 0.877, 1.215), (10, 0.892, 0.778, 0.976)], "green"),
    ],
    "axis": (0, 1.3),
    "note": "Bars: bootstrap 95% intervals. 1 = same as the other arm. Two points, one task: no trend.",
}

# Exploratory, provisional: (panel size, evaluable runs, median market review, median C check). Accepted % is left off:
# panel 1 pools very different cells and panels 5 to 10 have 2 runs each, so it would show the mix of cells.
PANEL = {
    "title": "More reviewers,",
    "accent": "market pays",
    "rows": [
        (1, 117, 222_392, 30_515),
        (2, 7, 414_940, 43_184),
        (3, 33, 631_489, 30_959),
        (5, 2, 1_049_064, 53_106),
        (7, 2, 1_460_778, 53_363),
        (10, 2, 2_311_983, 53_884),
    ],
    "note": "PROVISIONAL. Sizes come from different cells. Grey: under 10 runs. Must defects let through: 0 at every size.",
}


def k(n):
    return f"{n / 1000:,.0f}k"


def note(c, y, text):
    body = c.px["body"]
    for j, ln in enumerate(c.wrap(text, font("sans", body), c.w - 2 * c.margin)):
        c.text(c.margin, y + j * body * 1.3, ln, px=body)


def bar(c, x0, y, x1, h, f):
    c.d.rectangle([x0 * K, y * K, max(x1, x0 + 6) * K, (y + h) * K], fill=fruit(f))


def legend(c, x, y, items):
    body = c.px["body"]
    wide = c.w > 1200
    for f, name in items:
        w = c.d.textlength(name, font=font("sans", body)) / K
        if x + 50 + w > c.w - c.margin:
            x, y = c.margin, y + body + 24
        c.d.rectangle([x * K, (y + 4) * K, (x + 34) * K, (y + 38) * K], fill=fruit(f) if f else rgb("muted"))
        c.text(x + 48, y - 2, name, px=body)
        x += 48 + w + (56 if wide else 36)
    return y + body + 44


def workers(path, shape):
    s = WORKERS
    c = C(shape)
    wide = shape != "phone"
    mono, body = c.px["mono"], c.px["body"]
    y = c.title(s["title"], accent=s["accent"]) + (36 if wide else 24)
    y = legend(c, c.margin, y, [("orange", "Your side"), ("green", "Market reviewers")])
    x0, x1 = (580, 1180) if wide else (60, 860)
    lo, hi, step = s["axis"]
    sx = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    bh = 56 if wide else 50
    f_mono = font("mono", mono)
    for v in range(lo, hi + 1, step * 2):
        lbl = "0" if v == 0 else k(v)
        w = c.d.textlength(lbl, font=f_mono) / K
        c.d.text(((sx(v) - w / 2) * K, y * K), lbl, font=f_mono, fill=rgb("muted"))
    y += mono + 24
    top = y
    for name, b, mine, mkt in s["groups"]:
        c.label(c.margin, y, name, px=mono, fill=rgb("ink"))
        y += mono + 18
        rows = [("B", [(b, "orange")], k(b)), ("C", [(mine, "orange"), (mkt, "green")], f"{k(mine)} + {k(mkt)}")]
        for arm, parts, lbl in rows:
            if wide:
                c.label(x0 - 60, y + (bh - mono) / 2 - 4, arm, px=mono, fill=rgb("ink"))
            else:
                c.label(x0, y, f"{arm}  {lbl}", px=mono, fill=rgb("ink"))
                y += mono + 12
            x = sx(lo)
            for v, f in parts:
                nx = sx(lo) + (sx(v) - sx(lo)) + (x - sx(lo))
                bar(c, x, y, nx, bh, f)
                x = max(nx, x + 6) + 3
            if wide:
                c.text(x + 18, y + bh / 2 - body * 0.65, lbl, role="display", px=body)
            y += bh + 18
        y += 26
    for v in range(lo, hi + 1, step * 2):
        c.d.line([sx(v) * K, (top - 8) * K, sx(v) * K, (y - 30) * K], fill=rgb("rule"), width=2 * K)
    note(c, y + 6, s["note"])
    c.source(SOURCE)
    c.save(path)


def ratios(path, shape):
    s = RATIOS
    c = C(shape)
    wide = shape != "phone"
    mono, body = c.px["mono"], c.px["body"]
    y = c.title(s["title"], accent=s["accent"]) + (36 if wide else 24)
    x0, x1 = (340, 1080) if wide else (170, 600)
    lo, hi = s["axis"]
    sx = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    f_mono = font("mono", mono)
    for v in (0, 0.5, 1.0):
        lbl = f"{v:g}"
        w = c.d.textlength(lbl, font=f_mono) / K
        c.d.text(((sx(v) - w / 2) * K, y * K), lbl, font=f_mono, fill=rgb("muted"))
    y += mono + 24
    top = y
    pitch = 64 if wide else 58
    marks = []
    for name, pts, f in s["rows"]:
        c.label(c.margin, y, name, px=mono, fill=rgb("ink"))
        yy = y + mono + 10
        for n, m, a, b in pts:
            mid = yy + pitch / 2 - 6
            c.label(x0 - 120, mid - mono / 2 - 4, f"N={n}", px=mono, fill=rgb("muted"))
            marks.append((mid, n, m, a, b, f))
            yy += pitch
        y = yy + 30
    for mid, n, m, a, b, f in marks:
        for v in (0, 0.5, 1.0):
            c.d.line([sx(v) * K, (mid - pitch / 2) * K, sx(v) * K, (mid + pitch / 2) * K], fill=rgb("ink") if v == 1.0 else rgb("rule"), width=(4 if v == 1.0 else 2) * K)
    for mid, n, m, a, b, f in marks:
        c.d.line([sx(a) * K, mid * K, sx(b) * K, mid * K], fill=rgb("ink"), width=4 * K)
        for v in (a, b):
            c.d.line([sx(v) * K, (mid - 12) * K, sx(v) * K, (mid + 12) * K], fill=rgb("ink"), width=4 * K)
        r = 13
        c.d.ellipse([(sx(m) - r) * K, (mid - r) * K, (sx(m) + r) * K, (mid + r) * K], fill=fruit(f), outline=rgb("ink"), width=2 * K)
        c.label(sx(hi) + 30, mid - mono / 2 - 4, f"{m:.3f} ({a:.3f}–{b:.3f})", px=mono, fill=rgb("ink"))
    note(c, y + 4, s["note"])
    c.source(SOURCE)
    c.save(path)


def panel(path, shape):
    import math
    s = PANEL
    c = C(shape)
    wide = shape != "phone"
    mono, body = c.px["mono"], c.px["body"]
    y = c.title(s["title"], accent=s["accent"]) + (30 if wide else 20)
    y = legend(c, c.margin, y, [("green", "Market review"), ("orange", "You check"), (None, "Under 10 runs")])
    x0, x1 = (300, 1420) if wide else (190, 960)
    ytop, ybot = y + 20, y + (480 if wide else 300)
    lo, hi = math.log10(20_000), math.log10(3_000_000)
    sy = lambda v: ybot - (math.log10(v) - lo) / (hi - lo) * (ybot - ytop)
    f_mono = font("mono", mono)
    for v in (30_000, 100_000, 300_000, 1_000_000, 3_000_000):
        c.d.line([x0 * K, sy(v) * K, x1 * K, sy(v) * K], fill=rgb("rule"), width=2 * K)
        lbl = k(v) if v < 1_000_000 else f"{v // 1_000_000}M"
        w = c.d.textlength(lbl, font=f_mono) / K
        c.d.text(((x0 - 18 - w) * K, (sy(v) - mono / 2 - 4) * K), lbl, font=f_mono, fill=rgb("muted"))
    rows = s["rows"]
    step = (x1 - x0) / len(rows)
    xs = [x0 + step * (i + 0.5) for i in range(len(rows))]
    for i, (size, n, mkt, mine) in enumerate(rows):
        thin = n < 10
        for v, f in ((mkt, "green"), (mine, "orange")):
            r = 15
            fill = rgb("muted") if thin else fruit(f)
            c.d.ellipse([(xs[i] - r) * K, (sy(v) - r) * K, (xs[i] + r) * K, (sy(v) + r) * K], fill=fill, outline=fruit(f), width=4 * K)
        if wide or i in (0, 2, 5):
            lbl = k(mkt) if mkt < 1_000_000 else f"{mkt / 1e6:.1f}M"
            w = c.d.textlength(lbl, font=f_mono) / K
            c.d.text(((xs[i] - w / 2) * K, (sy(mkt) - 30 - mono) * K), lbl, font=f_mono, fill=rgb("ink"))
    yy = ybot + 24
    c.label(c.margin, yy, "Panel", px=mono, fill=rgb("ink"))
    c.label(c.margin, yy + mono + 14, "Runs", px=mono, fill=rgb("muted"))
    for i, (size, n, mkt, mine) in enumerate(rows):
        for j, (t, col) in enumerate(((str(size), rgb("ink")), (f"n={n}" if wide else str(n), rgb("muted")))):
            w = c.d.textlength(t, font=f_mono) / K
            c.d.text(((xs[i] - w / 2) * K, (yy + j * (mono + 14)) * K), t, font=f_mono, fill=col)
    note(c, yy + 2 * (mono + 14) + 26, s["note"])
    c.source(SOURCE)
    c.save(path)


def build():
    OUT.mkdir(parents=True, exist_ok=True)
    flow(OUT / "flow.jpg", "tall")
    flow(OUT / "flow.mobile.jpg", "phone")
    for name, draw in (("workers", workers), ("ratios", ratios), ("panel", panel)):
        draw(OUT / f"{name}.jpg", "tall")
        draw(OUT / f"{name}.mobile.jpg", "phone")


if __name__ == "__main__":
    build()
