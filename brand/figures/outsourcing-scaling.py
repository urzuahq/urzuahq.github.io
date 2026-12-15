"""Scaling figures for blog/outsourcing-agent-work/ (What changes as you scale), also shown in
blog/outsourcing-rank-then-review/.

    python3 -I brand/figures/outsourcing-scaling.py        # redraws every image

Every number is podio's, from the outsourcing sweep at 4ddba2e (confirmatory data unchanged since 377e10c):
- analysis-final.json: family.*.per_N and pooled (H1a, H1b, H2), social_cost.per_N and pairs,
  medians of run_tokens over the primary runs (status sweep, groups P5 and P10, no exclusion).
- run_tokens phase totals plus local_reviewer, averaged over the same primary runs (scale-split).
- analysis-explore.json (final cutoff 2026-12-15T02:18:23Z): strata.panel_size, strata.reviewer_model, cells.X5-adv,
  and the X6-k and chain rows of runs-explore.jsonl.
- Cell F: report section 2.9.
Each chart is drawn tall, phone and as a 1200x675 share image.
"""

import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / ".claude" / "skills" / "blog-figures" / "scripts"))

import figure as _figure  # noqa: E402
from figure import C, K, font, fruit, rgb  # noqa: E402

_figure.SIZES.setdefault("social", (1600, 900))
_figure.MIN_PX.setdefault("social", _figure.MIN_PX["wide"])
_figure.DEFAULT_PX.setdefault("social", dict(_figure.DEFAULT_PX["wide"]))
# 1:1 share images: X crops 1200x675 cards to a square in the feed, cutting off edge labels.
_figure.SIZES.setdefault("square", (1080, 1080))
_figure.MIN_PX.setdefault("square", _figure.MIN_PX["phone"])
_figure.DEFAULT_PX.setdefault("square", dict(_figure.DEFAULT_PX["phone"], title=72))

OUT = ROOT / "blog" / "outsourcing-agent-work"
SHARE = ROOT / "brand" / "social" / "outsourcing-agent-work"
SOURCE = "Testnet, market = our own Claude sessions · podio sweep 4ddba2e"

# Medians per run. Whole run: primary runs per N (9 each). Review: over H1a's pairs (9 at N=5, 8 at N=10).
TOKENS = {
    "title": "Your tokens at five and",
    "accent": "ten workers",
    "max": 700_000,
    "groups": [
        ("Whole run, 5 workers, 9 runs · ratio 0.107", [("A'", 439_241, "orange"), ("C", 40_609, "green")]),
        ("Whole run, 10 workers, 9 runs · ratio 0.080", [("A'", 501_446, "orange"), ("C", 40_613, "green")]),
        ("Review, 5 workers, 9 pairs · ratio 0.060", [("B", 552_275, "orange"), ("C", 31_367, "green")]),
        ("Review, 10 workers, 8 pairs · ratio 0.048", [("B", 647_436, "orange"), ("C", 31_382, "green")]),
    ],
    "note": "Medians per run, task M1. Ratios are medians of paired ratios (H2, H1a), not ratios of the bars. Descriptive per N.",
    "short": "Medians per run, task M1. Ratios: medians of paired ratios. Descriptive.",
}

# (C verification + C market review) / B verification. Per N and pooled: bootstrap 95% interval. F: range.
REVIEW = {
    "title": "Total review work",
    "accent": "against B's own",
    "axis": (0.4, 1.6),
    "ticks": (0.5, 1.0, 1.5),
    "rows": [
        ("5 workers · 9 pairs", 1.057, 0.877, 1.215, "CI"),
        ("10 workers · 8 pairs", 0.892, 0.778, 0.976, "CI"),
        ("Pooled · 17 pairs", 0.976, 0.877, 1.087, "CI"),
        ("F: 10 workers, 4 fix rounds · 9 pairs", 0.78, 0.51, 0.94, "range"),
    ],
    "note": "Your check plus the market's review, over B's own review. Line at 1: same as B. Bars: 95% interval; F: range. Descriptive.",
    "short": "Your check + market review, over B's. 1 = same. Descriptive.",
}

# Exploratory, provisional: (panel size, evaluable runs, median market review, median C check).
PANEL = {
    "title": "Review panel size:",
    "accent": "tokens",
    "rows": [
        (1, 133, 227_897, 30_554),
        (2, 12, 414_741, 47_759),
        (3, 33, 631_489, 30_959),
        (5, 4, 1_045_888, 52_963),
        (7, 3, 1_433_448, 53_287),
        (10, 3, 2_176_539, 53_881),
    ],
    "note": "PROVISIONAL. Log scale. Sizes come from different cells and tasks. Grey: under 10 runs. Must defects let through: 0 at every size.",
    "short": "PROVISIONAL. Log scale; mixed cells and tasks; grey: n under 10. Must defects through: 0.",
}

# Paired median ratios with bootstrap 95% intervals (report section 2.2).
TESTS = {
    "title": "The three tests,",
    "accent": "by worker count",
    "axis": (0.0, 0.15),
    "ticks": (0.0, 0.05, 0.10, 0.15),
    "panels": [
        ("H1a · your check / B's review", [("5", 0.060, 0.056, 0.099, 9), ("10", 0.048, 0.041, 0.054, 8), ("All", 0.056, 0.049, 0.060, 17)]),
        ("H1b · your check / A' + its reviewer", [("5", 0.086, 0.064, 0.121, 9), ("10", 0.064, 0.060, 0.066, 8), ("All", 0.067, 0.064, 0.086, 17)]),
        ("H2 · your whole run / A''s", [("5", 0.107, 0.081, 0.139, 9), ("10", 0.080, 0.073, 0.085, 9), ("All", 0.084, 0.081, 0.100, 18)]),
    ],
    "note": "Paired median ratios, 95% intervals, n = pairs. Pooled: frozen tests. Per N: descriptive.",
    "short": "Medians of paired ratios, 95% intervals, n = pairs. Pooled: frozen tests. H1b in the post.",
}

# X5-adv, exploratory and provisional: (arm, accepted, evaluable).
ADVERSARIAL = {
    "title": "Adversarial task:",
    "accent": "accepted",
    "rows": [
        ("A · subagent, you review", 41, 41),
        ("A' · plus reviewer subagent", 27, 41),
        ("B · bounty, you judge all", 39, 40),
        ("C · market, you check", 8, 8),
        ("C-council · panel of three", 9, 10),
        ("D · one-shot verdict", 26, 40),
    ],
    "note": "PROVISIONAL. Cell X5-adv, task M2. Acceptance is not quality. Must defects through: 0 in every arm. Grey: n under 10.",
    "short": "PROVISIONAL. Cell X5-adv, task M2. Acceptance is not quality. Must defects through: 0.",
}

# X6-k (exploratory): medians by k over 10 runs per point, task M1: (median rounds, median requester total).
ROUNDS = {
    "title": "Review rounds:",
    "accent": "your tokens",
    "max_x": 11,
    "max_y": 1_600_000,
    "lines": [
        ("A", "orange", [(1, 116_006), (3, 189_046), (4, 269_983), (5, 315_040), (6, 404_181), (8, 597_728), (11, 746_636)]),
        ("A'", "orange", [(1, 169_753), (3, 331_566), (4, 473_093), (5, 613_283), (6, 659_830), (8, 917_253), (11, 1_526_354)]),
        ("B", "orange", [(1, 268_222), (3, 454_495), (4, 663_116), (5, 765_581), (6, 951_035), (8, 1_207_020), (10.5, 1_338_831)]),
    ],
    # C runs from the chain cells (X2-chain, X2-chain-postfix, X2-fresh-chain), one run per point:
    # (rounds, requester total, ended accepted). Runs refused for an unfunded runner, and the one
    # k = 10 run that hit the round cap, are left out, as podio leaves them out of every rate.
    "c": [(3, 39_238, False), (3, 38_674, False), (3, 38_963, False), (4, 39_891, False), (5, 38_518, False), (5, 61_565, True), (5, 61_236, True), (7, 61_514, True), (7, 61_542, True), (7, 61_383, False), (10, 39_774, False), (10, 61_762, False)],
    "note": "PROVISIONAL. Lines join medians of 10 X6-k runs. C dots: one run each, from other cells; filled = accepted. Task M1.",
    "short": "PROVISIONAL. C: one run per dot; filled = accepted.",
}


def kfmt(n):
    if n >= 1_000_000:
        return f"{n / 1e6:.1f}M"
    return f"{n / 1000:,.0f}k"


def square():
    c = C("square")
    c.margin = 60
    return c


def share(c):
    return c.h in (900, 1080)


def wide(c):
    return c.w > 1200


def note(c, y, text):
    body = c.px["body"]
    for j, ln in enumerate(c.wrap(text, font("sans", body), c.w - 2 * c.margin)):
        c.text(c.margin, y + j * body * 1.3, ln, px=body)


def tw(c, s, role="mono", px=None):
    return c.d.textlength(s, font=font(role, px or c.px["mono"])) / K


def mtext(c, x, y, s, fill=None, anchor="l"):
    f = font("mono", c.px["mono"])
    w = tw(c, s)
    x = x - w / 2 if anchor == "c" else x - w if anchor == "r" else x
    c.d.text((x * K, y * K), s, font=f, fill=fill or rgb("ink"))


def legend(c, y, items):
    body = c.px["body"]
    x = c.margin
    for f, name in items:
        w = tw(c, name, "sans", body)
        if x + 48 + w > c.w - c.margin:
            x, y = c.margin, y + body + 20
        c.d.rectangle([x * K, (y + 4) * K, (x + 34) * K, (y + 38) * K], fill=rgb("muted") if f is None else fruit(f))
        c.text(x + 48, y - 2, name, px=body)
        x += 48 + w + 48
    return y + body + 36


def head(c, spec):
    return c.title(spec["title"], accent=spec["accent"]) + (30 if wide(c) else 20)


def finish(c, path):
    c.source(SOURCE)
    if c.h == 1080:
        c.save(SHARE / f"{path}-square.png")
    elif c.h == 900:
        path = SHARE / f"{path}.png"
        c.save(path)
        if not os.environ.get("FIGURE_DRY_RUN"):
            from PIL import Image

            Image.open(path).resize((1200, 675), Image.LANCZOS).save(path, optimize=True)
    else:
        c.save(path)


def src_top(c):
    lines = c.wrap(SOURCE.upper(), font("mono", c.px["mono"]), c.w - 2 * c.margin)
    return c.h - 60 - len(lines) * c.px["mono"] * 1.4 - 30


def foot(c, text, short=None):
    """Draws the note just above the source line; returns the y where the chart must end."""
    if share(c) and short:
        text = short
    body = c.px["body"]
    lines = c.wrap(text, font("sans", body), c.w - 2 * c.margin)
    y = src_top(c) - len(lines) * body * 1.3
    note(c, y, text)
    return y - 24


def tokens(c, name):
    s = TOKENS
    y = head(c, s)
    mono = c.px["mono"]
    rows = sum(len(b) for _, b in s["groups"])
    end = foot(c, s["note"], s.get("short"))
    if share(c):
        flat = []
        for g, bars in s["groups"]:
            what, n, ratio = g.split(", ")[0], g.split(", ")[1].split(" ")[0], "paired " + g.split(" · ")[1].split(" ")[-1]
            for arm, v, f in bars:
                flat.append((f"{arm} · {what.lower()}, N={n}", v, f, ratio if arm == "C" else ""))
        if c.h == 1080:
            x0, x1 = c.margin + 300, c.w - c.margin - 230
            sx = lambda v: x0 + v / s["max"] * (x1 - x0)
            pitch = (end - y) / len(flat)
            bh = pitch - 14
            for label, v, f, ratio in flat:
                arm, rest = label.split(" · ")
                what, n = rest.split(", ")
                mtext(c, c.margin, y + bh / 2 - mono / 2 - 4, f"{arm} {what.split()[-1]} {n}")
                c.d.rectangle([x0 * K, y * K, max(sx(v), x0 + 6) * K, (y + bh) * K], fill=fruit(f))
                mtext(c, max(sx(v), x0 + 6) + 12, y + bh / 2 - mono / 2 - 4, kfmt(v) + (f" · {ratio.split()[-1]}" if ratio else ""))
                y += pitch
            finish(c, name)
            return
        x0, x1 = c.margin + 560, c.w - c.margin - 330
        sx = lambda v: x0 + v / s["max"] * (x1 - x0)
        pitch = (end - y) / len(flat)
        bh = pitch - 12
        for label, v, f, ratio in flat:
            mtext(c, c.margin, y + bh / 2 - mono / 2 - 4, label)
            c.d.rectangle([x0 * K, y * K, max(sx(v), x0 + 6) * K, (y + bh) * K], fill=fruit(f))
            mtext(c, max(sx(v), x0 + 6) + 14, y + bh / 2 - mono / 2 - 4, kfmt(v) + (f" · {ratio}" if ratio else ""))
            y += pitch
        finish(c, name)
        return
    per_group = mono + 10
    bh = max(18, min(64, (end - y - len(s["groups"]) * (per_group + 12)) / rows - 6))
    x0 = c.margin + (60 if wide(c) else 50)
    x1 = c.w - c.margin - (180 if wide(c) else 140)
    sx = lambda v: x0 + v / s["max"] * (x1 - x0)
    for g, bars in s["groups"]:
        mtext(c, c.margin, y, g)
        y += per_group
        for arm, v, f in bars:
            mtext(c, c.margin, y + bh / 2 - mono / 2 - 4, arm, fill=rgb("muted"))
            c.d.rectangle([x0 * K, y * K, max(sx(v), x0 + 6) * K, (y + bh) * K], fill=fruit(f))
            mtext(c, max(sx(v), x0 + 6) + 14, y + bh / 2 - mono / 2 - 4, kfmt(v))
            y += bh + 6
        y += 12
    finish(c, name)


def intervals(c, y, rows, lo, hi, ticks, x0, x1, ref=None, pitch=None, value_x=None):
    """Rows of (label, median, a, b, f, grey): a dot with its interval; returns the y below."""
    mono = c.px["mono"]
    sx = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    for t in ticks:
        mtext(c, sx(t), y, f"{t:g}", fill=rgb("muted"), anchor="c")
    y += mono + 18
    pitch = pitch or (62 if wide(c) else 56)
    top = y
    for label, m, a, b, f, grey in rows:
        mid = y + pitch / 2
        mtext(c, c.margin, mid - mono / 2 - 4, label, fill=rgb("muted") if grey else rgb("ink"))
        y += pitch
    for t in ticks:
        c.d.line([sx(t) * K, (top - 6) * K, sx(t) * K, y * K], fill=rgb("rule"), width=2 * K)
    if ref is not None:
        c.d.line([sx(ref) * K, (top - 6) * K, sx(ref) * K, y * K], fill=rgb("ink"), width=4 * K)
    yy = top
    for label, m, a, b, f, grey in rows:
        mid = yy + pitch / 2
        col = rgb("muted") if grey else rgb("ink")
        c.d.line([sx(a) * K, mid * K, sx(b) * K, mid * K], fill=col, width=4 * K)
        for v in (a, b):
            c.d.line([sx(v) * K, (mid - 11) * K, sx(v) * K, (mid + 11) * K], fill=col, width=4 * K)
        r = 12
        c.d.ellipse([(sx(m) - r) * K, (mid - r) * K, (sx(m) + r) * K, (mid + r) * K], fill=rgb("muted") if grey else fruit(f), outline=rgb("ink"), width=2 * K)
        if value_x is not None:
            mtext(c, value_x, mid - mono / 2 - 4, f"{m:.3f}".rstrip("0").rstrip(".") if m >= 0.5 else f"{m:.3f}", fill=col)
        yy += pitch
    return y


def review(c, name):
    s = REVIEW
    y = head(c, s)
    foot_y = foot(c, s["note"], s.get("short"))
    lo, hi = s["axis"]
    x0 = (c.margin + 600) if wide(c) else (c.margin + 20)
    x1 = c.w - c.margin - (150 if wide(c) else 120)
    if wide(c):
        rows = [(f"{lbl}", m, a, b, "green", False) for lbl, m, a, b, _ in s["rows"]]
        y = intervals(c, y, rows, lo, hi, s["ticks"], x0, x1, ref=1.0, pitch=min(100, (foot_y - y - c.px["mono"] - 18) / 4), value_x=x1 + 30)
    else:
        mono = c.px["mono"]
        step = min(mono + 68, (foot_y - y - mono - 10) / len(s["rows"]))
        for lbl, m, a, b, kind in s["rows"]:
            mtext(c, c.margin, y, f"{lbl}: {m:g}")
            y += mono + 8
            y = intervals(c, y - mono - 6, [("", m, a, b, "green", False)], lo, hi, (), x0, x1, ref=1.0, pitch=step - mono - 24) + 16
        for t in s["ticks"]:
            sx = x0 + (t - lo) / (hi - lo) * (x1 - x0)
            mtext(c, sx, y, f"{t:g}", fill=rgb("muted"), anchor="c")
        y += mono + 10
    finish(c, name)


def panel(c, name):
    import math

    s = PANEL
    y = head(c, s)
    y = legend(c, y, [("green", "Market review"), ("orange", "You check"), (None, "Under 10 runs")])
    mono = c.px["mono"]
    x0 = c.margin + (190 if wide(c) else 130)
    x1 = c.w - c.margin - 30
    ytop = y + 24
    ybot = foot(c, s["note"], s.get("short")) - 2 * (mono + 12) - 30
    lo, hi = math.log10(20_000), math.log10(3_000_000)
    sy = lambda v: ybot - (math.log10(v) - lo) / (hi - lo) * (ybot - ytop)
    for v in ((30_000, 100_000, 300_000, 1_000_000, 3_000_000) if ybot - ytop > 300 else (30_000, 300_000, 3_000_000)):
        c.d.line([x0 * K, sy(v) * K, x1 * K, sy(v) * K], fill=rgb("rule"), width=2 * K)
        mtext(c, x0 - 18, sy(v) - mono / 2 - 4, kfmt(v).replace(".0M", "M"), fill=rgb("muted"), anchor="r")
    rows = s["rows"]
    step = (x1 - x0) / len(rows)
    xs = [x0 + step * (i + 0.5) for i in range(len(rows))]
    for i, (size, n, mkt, mine) in enumerate(rows):
        for v, f in ((mkt, "green"), (mine, "orange")):
            r = 14
            c.d.ellipse([(xs[i] - r) * K, (sy(v) - r) * K, (xs[i] + r) * K, (sy(v) + r) * K], fill=rgb("muted") if n < 10 else fruit(f), outline=fruit(f), width=4 * K)
        if wide(c) or i in (0, 2, 5):
            mtext(c, xs[i], sy(mkt) - 28 - mono, kfmt(mkt), anchor="c")
    yy = ybot + 22
    mtext(c, c.margin, yy, "Panel")
    mtext(c, c.margin, yy + mono + 12, "Runs", fill=rgb("muted"))
    for i, (size, n, _, _) in enumerate(rows):
        mtext(c, xs[i], yy, str(size), anchor="c")
        mtext(c, xs[i], yy + mono + 12, str(n), fill=rgb("muted"), anchor="c")
    finish(c, name)


def tests(c, name):
    s = TESTS
    y = head(c, s)
    lo, hi = s["axis"]
    mono = c.px["mono"]
    x0 = c.margin + (330 if wide(c) else 200)
    x1 = c.w - c.margin - (40 if wide(c) else 30)
    end = foot(c, s["note"], s.get("short"))
    if share(c):
        rows = [(f"{t.split(' ')[0]} · " + (f"N={lbl}" if lbl != "All" else "pooled") + f" · n={n}", m, a, b, "green" if lbl == "All" else "orange", False) for t, pts in s["panels"] if not t.startswith("H1b") for lbl, m, a, b, n in pts]
        intervals(c, y, rows, lo, hi, s["ticks"], c.margin + 410, x1, pitch=(end - y - mono - 18) / len(rows))
        finish(c, name)
        return
    gap = 20
    pitch = min(60, (end - y - 3 * (2 * mono + 22 + gap)) / 9)
    for title, pts in s["panels"]:
        mtext(c, c.margin, y, title)
        y += mono + 4
        rows = [(f"N={lbl} · n={n}" if lbl != "All" else f"Pooled · n={n}", m, a, b, "green" if lbl == "All" else "orange", False) for lbl, m, a, b, n in pts]
        y = intervals(c, y, rows, lo, hi, s["ticks"], x0, x1, pitch=pitch) + gap
    finish(c, name)


def adversarial(c, name):
    s = ADVERSARIAL
    y = head(c, s)
    mono = c.px["mono"]
    rows = s["rows"]
    end = foot(c, s["note"], s.get("short"))
    side = wide(c) or c.h == 1080
    if side:
        x0, x1 = c.margin + (560 if wide(c) else 230), c.w - c.margin - (230 if wide(c) else 130)
        pitch = min(130, (end - y - mono - 18) / len(rows))
        bh = min(56, pitch * 0.6)
    else:
        x0, x1 = c.margin, c.w - c.margin - 200
        pitch = min(104, (end - y - mono - 18) / len(rows))
        bh = pitch - mono - 22
    for t in (0, 50, 100):
        sx = x0 + t / 100 * (x1 - x0)
        mtext(c, sx, y, f"{t}%", fill=rgb("muted"), anchor="c")
    y += mono + 18
    top = y
    for label, acc, n in rows:
        grey = n < 10
        col = rgb("muted") if grey else rgb("ink")
        if side:
            mtext(c, c.margin, y + bh / 2 - mono / 2 - 4, label if wide(c) else label.split(" · ")[0], fill=col)
            by = y
        else:
            mtext(c, c.margin, y, label, fill=col)
            by = y + mono + 10
        w = (x1 - x0) * acc / n
        for t in (0, 50, 100):
            gx = x0 + t / 100 * (x1 - x0)
            c.d.line([gx * K, (by - 4) * K, gx * K, (by + bh + 4) * K], fill=rgb("rule"), width=2 * K)
        c.d.rectangle([x0 * K, by * K, (x0 + max(w, 6)) * K, (by + bh) * K], fill=rgb("muted") if grey else fruit("green" if label.startswith("C") else "blue" if label.startswith("D") else "orange"))
        mtext(c, x1 + 18, by + bh / 2 - mono / 2 - 4, f"{acc}/{n}", fill=col)
        y += pitch
    finish(c, name)


def rounds(c, name):
    s = ROUNDS
    y = head(c, s)
    y = legend(c, y, [("orange", "A, A', B: you review"), (None, "C: you check, n=1 each")])
    mono = c.px["mono"]
    x0 = c.margin + (130 if wide(c) else 100)
    x1 = c.w - c.margin - (70 if wide(c) else 50)
    ytop = y + 10
    ybot = foot(c, s["note"], s.get("short")) - 2 * mono - 40
    sx = lambda v: x0 + v / (s["max_x"] + 1) * (x1 - x0)
    sy = lambda v: ybot - v / s["max_y"] * (ybot - ytop)
    for v in ((0, 500_000, 1_000_000, 1_500_000) if ybot - ytop > 220 else (0, 1_000_000)):
        c.d.line([x0 * K, sy(v) * K, x1 * K, sy(v) * K], fill=rgb("rule"), width=2 * K)
        mtext(c, x0 - 16, sy(v) - mono / 2 - 4, "0" if v == 0 else kfmt(v).replace(".0M", "M"), fill=rgb("muted"), anchor="r")
    for t in (1, 3, 5, 7, 9, 11):
        mtext(c, sx(t), ybot + 12, str(t), fill=rgb("muted"), anchor="c")
    mtext(c, x1, ybot + 12 + mono + 10, "review rounds", fill=rgb("muted"), anchor="r")
    for lbl, f, pts in s["lines"]:
        c.d.line([(sx(a) * K, sy(b) * K) for a, b in pts], fill=fruit(f), width=5 * K)
        for a, b in pts:
            r = 8
            c.d.ellipse([(sx(a) - r) * K, (sy(b) - r) * K, (sx(a) + r) * K, (sy(b) + r) * K], fill=fruit(f))
    ends = sorted(((sy(pts[-1][1]), sx(pts[-1][0]), lbl) for lbl, f, pts in s["lines"]), reverse=True)
    last = None
    for ty, tx, lbl in ends:
        ty = ty if last is None else min(ty, last - mono - 8)
        mtext(c, tx + 18, ty - mono / 2 - 4, lbl)
        last = ty
    seen = {}
    for a, b, ok in s["c"]:
        i = seen.get(a, 0)
        seen[a] = i + 1
        cx = sx(a) + (i - 1) * 16
        r = 10
        c.d.ellipse([(cx - r) * K, (sy(b) - r) * K, (cx + r) * K, (sy(b) + r) * K], fill=rgb("muted") if ok else rgb("ground"), outline=fruit("green"), width=4 * K)
    finish(c, name)


# Your tokens by segment: per-run means over the primary runs (9 per arm and N), from run_tokens.
# requester_total = dispatch + review + verify + settle + local_reviewer in every run, so the means stack.
SPLIT = {
    "title": "Your tokens,",
    "accent": "by step",
    "max": 950_000,
    "segments": [("dispatch", "blue"), ("review", "orange"), ("verify", "green"), ("settle", "yellow"), ("own reviewer", "red")],
    "rows": [
        ("A' · N=5", [11_647, 276_252, 0, 0, 158_137]),
        ("B · N=5", [24_056, 479_255, 44_212, 198_470, 0]),
        ("C · N=5", [31_936, 2_623, 22_594, 0, 0]),
        ("A' · N=10", [11_650, 302_412, 0, 0, 203_448]),
        ("B · N=10", [24_077, 581_010, 71_908, 256_131, 0]),
        ("C · N=10", [18_905, 0, 21_591, 0, 0]),
    ],
    "note": "Means per run, 9 runs per arm and N, task M1, so the steps add up to the total; the tokens chart shows medians. H1's check figure is a different cut and is not stacked here.",
    "short": "Means per run, 9 runs each, task M1: the steps add up to the total.",
}

# Market runs (C family, A' left out) by reviewer model, strata.reviewer_model:
# (model, accepted, review invalid, other not accepted, evaluable).
MODELS = {
    "title": "Reviewer model:",
    "accent": "outcomes",
    "rows": [("Sonnet", 141, 7, 26, 174), ("Haiku", 5, 2, 1, 8), ("Opus", 0, 6, 0, 6)],
    "note": "PROVISIONAL. Market runs, mixed cells and tasks. Review invalid: the market refused the review, so no verdict was recorded (Haiku, Opus: a format error); it counts as not accepted. Acceptance is not quality. Must defects through: 0. Grey: n under 10.",
    "short": "PROVISIONAL. Review invalid: the market refused the review, no verdict. Acceptance is not quality.",
}


def stacked_rows(c, y, end, rows, scale, label_w):
    """Horizontal stacked bars; rows are (label, [(value, colour)], right text, grey)."""
    mono = c.px["mono"]
    y += 16
    side = wide(c) or c.h == 1080
    if side:
        x0, x1 = c.margin + (label_w if wide(c) else 300), c.w - c.margin - (190 if wide(c) else 130)
        pitch = min(170, (end - y) / len(rows))
        bh = min(64, pitch * 0.55)
    else:
        x0, x1 = c.margin, c.w - c.margin
        pitch = min(118, (end - y) / len(rows))
        bh = pitch - mono - 24
    for label, parts, right, grey in rows:
        col = rgb("muted") if grey else rgb("ink")
        if side:
            mtext(c, c.margin, y + bh / 2 - mono / 2 - 4, label, fill=col)
            by = y
        else:
            mtext(c, c.margin, y, f"{label} · {right}", fill=col)
            by = y + mono + 10
        x = x0
        for v, f in parts:
            w = (x1 - x0) * v / scale
            if w > 0:
                c.d.rectangle([x * K, by * K, (x + max(w, 3)) * K, (by + bh) * K], fill=fruit(f) if f else rgb("muted"))
                x += max(w, 3)
        if side:
            mtext(c, x + 14, by + bh / 2 - mono / 2 - 4, right, fill=col)
        y += pitch


def split(c, name):
    s = SPLIT
    y = head(c, s)
    y = legend(c, y, [(f, n) for n, f in s["segments"]])
    end = foot(c, s["note"], s.get("short"))
    rows = [(lbl, list(zip(v, (f for _, f in s["segments"]))), kfmt(sum(v)), False) for lbl, v in s["rows"]]
    stacked_rows(c, y, end, rows, s["max"], 300)
    finish(c, name)


def models(c, name):
    s = MODELS
    y = head(c, s)
    y = legend(c, y, [("green", "accepted"), ("yellow", "review invalid"), (None, "not accepted")])
    end = foot(c, s["note"], s.get("short"))
    rows = [(f"{m} · n={n}", [(a, "green"), (inv, "yellow"), (other, None)], f"{a}/{n}", n < 10) for m, a, inv, other, n in s["rows"]]
    rows = [(l, [(v / n, f) for v, f in parts], r, g) for (l, parts, r, g), (_, _, _, _, n) in zip(rows, s["rows"])]
    stacked_rows(c, y, end, rows, 1, 300)
    finish(c, name)


CHARTS = [
    ("scale-tokens", tokens),
    ("scale-review", review),
    ("scale-panel", panel),
    ("scale-tests", tests),
    ("scale-adversarial", adversarial),
    ("scale-rounds", rounds),
    ("scale-split", split),
    ("scale-models", models),
]


# Stat tiles for the At a glance share image: (big figure, short label). The page carries the full labels.
STATS = [
    ("92% fewer", "of your tokens vs subagent + reviewer · frozen test"),
    ("94% fewer", "tokens to check than judging every entry · frozen test"),
    ("0 of 47", "runs let a must-fix defect through; B: 0 too · estimate"),
    ("about 5x", "smaller largest context than B, median · descriptive"),
    ("11% less", "review, both sides, vs B; 10 workers only; 6% more at 5"),
]
STATS_LINE = "Tiles 1, 2, 4: your side. Review on both sides is about B's: it moves to the market."


def stats():
    c = C("social")
    y = 70
    end = foot(c, STATS_LINE)
    cols, gap = 3, 24
    w = (c.w - 2 * c.margin - (cols - 1) * gap) / cols
    h = (end - y - gap) / 2
    big = 64
    for i, (fig_, label) in enumerate(STATS):
        r, col = divmod(i, cols)
        x = c.margin + col * (w + gap)
        ty = y + r * (h + gap)
        c.box(x, ty, w, h, fill=rgb("box"), outline=rgb("rule"), width=2, radius=14)
        c.text(x + 24, ty + 14, fig_, role="display", px=big)
        lines = c.wrap(label, font("mono", c.px["mono"]), w - 48)
        if 14 + big * 1.3 + len(lines) * c.px["mono"] * 1.3 + 14 > h:
            sys.exit(f"stats: tile {fig_!r} label does not fit: {len(lines)} lines, h={h:.0f}")
        for j, ln in enumerate(lines):
            mtext(c, x + 24, ty + 14 + big * 1.3 + j * c.px["mono"] * 1.3, ln, fill=rgb("muted"))
    finish(c, "stats")


# The headline visual: title, four stat tiles, the flow at ten workers and the honest footer.
# Variants: (width, height, centre column width or None, title px, big px, mono px, file targets).
HERO = {
    "title": "Outsource the work and its review.",
    "accent": "Check one certificate.",
    "tiles": [
        ("92% fewer", "of your tokens vs a subagent + reviewer"),
        ("94% fewer", "tokens to check than judging every entry"),
        ("0 of 47", "runs let a must-fix defect through; B: 0 too"),
        ("about 5x", "smaller largest context than B (median)"),
    ],
    "flow": ["10 entries", "Reviewer ranks", "Rank 1 fixes", "Certified", "You: one call"],
    "foot": [
        "Token tiles: your side. Review on both sides, pooled: about B's (0.976). It moved to the market.",
        "Testnet · tested: 92%, 94% (17-18 pairs) · 0 of 47: estimate · 5x: descriptive",
        "urzuahq.github.io/blog/outsourcing-agent-work",
        "Data: podio sweep 377e10c",
    ],
}
HERO_SHAPES = {
    "hero_x": (1600, 900, 900, 54, 54, 26, 2),
    "hero_og": (1200, 627, None, 48, 44, 22, 4),
    "hero_sq": (1080, 1080, None, 64, 60, 30, 2),
}
for _k, (_w, _h, _c, _t, _b, _m, _cols) in HERO_SHAPES.items():
    _figure.SIZES[_k] = (_w, _h)
    _figure.MIN_PX[_k] = {"title": _t, "body": _m, "mono": _m}
    _figure.DEFAULT_PX[_k] = {"title": _t, "body": _m, "mono": _m}


def hero(shape, out):
    w, h, centre, tpx, big, mono, cols = HERO_SHAPES[shape]
    c = C(shape)
    left = (w - centre) / 2 if centre else (60 if w < 1100 else 60)
    right = w - left
    c.margin = left
    fm = font("mono", mono)
    y = c.title(HERO["title"], accent=HERO["accent"], y=36 if h < 700 else 48, px=tpx) + 6
    gap = 14
    rows = (len(HERO["tiles"]) + cols - 1) // cols
    tw_ = (right - left - (cols - 1) * gap) / cols
    lab = [c.wrap(t[1], fm, tw_ - 32) for t in HERO["tiles"]]
    th = 12 + big * 1.15 + max(len(l) for l in lab) * mono * 1.25 + 14
    for i, (fig_, _) in enumerate(HERO["tiles"]):
        r, col = divmod(i, cols)
        x, ty = left + col * (tw_ + gap), y + r * (th + gap)
        c.box(x, ty, tw_, th, fill=rgb("box"), outline=rgb("rule"), width=2, radius=12)
        c.text(x + 16, ty + 10, fig_, role="display", px=big, fill=rgb("ink"))
        for j, ln in enumerate(lab[i]):
            c.d.text(((x + 16) * K, (ty + 12 + big * 1.15 + j * mono * 1.25) * K), ln, font=fm, fill=rgb("muted"))
    y += rows * (th + gap) + 4
    steps = HERO["flow"]
    n = len(steps)
    agap = 22
    cw = (right - left - (n - 1) * agap) / n
    wrapped = [c.wrap(t, fm, cw - 16) for t in steps]
    ch = max(len(l) for l in wrapped) * mono * 1.25 + 18
    for i, lines in enumerate(wrapped):
        x = left + i * (cw + agap)
        f = "blue" if i == 0 else "orange" if i == n - 1 else "green"
        c.box(x, y, cw, ch, fill=rgb("box"), outline=fruit(f), width=3, radius=10)
        for j, ln in enumerate(lines):
            lw = c.d.textlength(ln, font=fm) / K
            c.d.text(((x + (cw - lw) / 2) * K, (y + 9 + j * mono * 1.25) * K), ln, font=fm, fill=rgb("ink"))
        if i < n - 1:
            c.arrow([(x + cw + 2, y + ch / 2), (x + cw + agap - 2, y + ch / 2)], width=3, head=8)
    y += ch + 14
    for j, line in enumerate(HERO["foot"]):
        for ln in c.wrap(line, fm, right - left):
            c.d.text((left * K, y * K), ln, font=fm, fill=rgb("ink") if j == 0 else rgb("muted"))
            y += mono * 1.3
    if y > h - 16:
        sys.exit(f"hero {shape}: content ends at {y:.0f}, past {h - 16}")
    if centre:
        # Outside the 1:1 crop: the ten entries on the left and the certificate on the right.
        side = (w - centre) / 2
        sq, g = 34, 12
        gx = (side - (2 * sq + g)) / 2
        gy = (h - (5 * sq + 4 * g)) / 2
        for i in range(10):
            r, col = divmod(i, 2)
            bx, by = gx + col * (sq + g), gy + r * (sq + g)
            c.d.rounded_rectangle([bx * K, by * K, (bx + sq) * K, (by + sq) * K], radius=6 * K, fill=fruit("blue"))
        cx, cy, cr = w - side / 2, h / 2, 70
        c.d.ellipse([(cx - cr) * K, (cy - cr) * K, (cx + cr) * K, (cy + cr) * K], outline=fruit("green"), width=8 * K)
        c.d.line([((cx - 32) * K, (cy + 2) * K), ((cx - 8) * K, (cy + 26) * K), ((cx + 34) * K, (cy - 24) * K)], fill=fruit("green"), width=10 * K)
    c.save(out)
    if out.suffix == ".png" and not os.environ.get("FIGURE_DRY_RUN"):
        from PIL import Image

        Image.open(out).save(out, optimize=True)


def build():
    OUT.mkdir(parents=True, exist_ok=True)
    SHARE.mkdir(parents=True, exist_ok=True)
    for name, draw in CHARTS:
        draw(C("tall"), OUT / f"{name}.jpg")
        draw(C("phone"), OUT / f"{name}.mobile.jpg")
        draw(C("social"), name)
        draw(square(), name)
    stats()
    hero("hero_x", OUT / "hero.jpg")
    hero("hero_sq", OUT / "hero.square.jpg")
    hero("hero_x", SHARE / "hero-x.png")
    hero("hero_og", SHARE / "hero-linkedin.png")
    hero("hero_sq", SHARE / "hero-square.png")
    hero("hero_og", ROOT / "assets" / "og" / "outsourcing-agent-work-hero.jpg")


if __name__ == "__main__":
    build()
