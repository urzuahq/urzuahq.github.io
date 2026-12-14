"""Figures for blog/outsourcing-agent-work/.

    python3 -I brand/figures/outsourcing-agent-work.py        # redraws every image

The three arms are those of podio's outsourcing-sweep test plan. The pilot charts' data is
urzuahq/podio docs/findings/outsourcing-sweep/runs.jsonl on findings/outsourcing-sweep-wip at
3c02d3b, copied to brand/figures/data/. A later line for a run replaces an earlier one, and the
excluded run is left out, as in podio's pilot.md. The script checks its paired ratios against
pilot.md's before drawing, so a title cannot drift from the data.

The "At a glance" figures use podio's sweep data at 377e10c (docs/findings/outsourcing-sweep/data/):
per-arm medians and 95% bootstrap intervals (4,000 resamples) of tokens.requester over the
confirmatory P5 and P10 runs, excluded and postfix runs left out, 18 per arm; and the H1a pair
medians of analysis-final.json's social_cost section. The flow is arm C's workflow at N = 10; it
carries no data.
"""

import json
import os
import math
import statistics
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / ".claude" / "skills" / "blog-figures" / "scripts"))

from figure import C, K, font, fruit, rgb  # noqa: E402

OUT = ROOT / "blog" / "outsourcing-agent-work"

# Colour by meaning: orange is checking done by the delegating agent, green is checking done by a reviewer.
ARMS = {
    "title": "Who",
    "accent": "checks",
    "cards": [
        ("ARM A · LOCAL", "Subagent", [
            "A local subagent does the work.",
            "The delegator reviews it and drives the fixes.",
        ], "orange"),
        ("ARM B · MARKET", "Self-check", [
            "A market worker does the work.",
            "The delegator reviews, picks and asks for revisions.",
        ], "orange"),
        ("ARM C · MARKET", "Gated", [
            "A market worker does the work.",
            "A reviewer or council runs the rounds.",
            "The delegator gets the work and the certificate.",
        ], "green"),
    ],
    "source": "Source: podio's outsourcing-sweep test plan",
}

DATA = Path(__file__).resolve().parent / "data" / "outsourcing-pilot-runs.jsonl"

PILOT_ARMS = [
    ("A", "A · local subagent", "orange"),
    ("A'", "A' · plus local reviewer", "orange"),
    ("B", "B · bounty", "orange"),
    ("C1-rereview", "C1 · one reviewer", "green"),
    ("C1+spot-rereview", "C1 + spot check", "green"),
    ("C3-rereview", "C3 · council of 3", "green"),
]

NOTE = "Exploratory pilot. Size M, one fix round, 8 runs per arm. Bar: middle half; tick: median; dot: one run."
SOURCE = "Source: podio pilot, 3c02d3b, 13 Dec 2026"


def arms(path, shape):
    c = C(shape)
    top = c.title(ARMS["title"], accent=ARMS["accent"]) + (40 if shape != "phone" else 32)
    for i, (heading, name, rows, f) in enumerate(ARMS["cards"]):
        if shape == "phone":
            h = 60 + sum(len(c.wrap(r, font("sans", c.px["body"]), 900)) for r in rows) * c.px["body"] * 1.3 + 66
            h = int(h)
            c.card(60, top, 960, h, f"Arm {heading[4]}: {name}", rows, fruit_name=f)
            top += h + 18
        else:
            c.card(60 + i * 502, top, 476, 840, name, rows, heading=heading, fruit_name=f)
    c.source(ARMS["source"])
    c.save(path)


def peak(r):
    return r["tokens"]["delegator"]["peak_context"]


def total_input(r):
    t = r["tokens"]["delegator"]
    return t["uncached_input"] + t["cache_read"] + t["cache_write"]


FIGURES = [
    {
        "file": "pilot-peak",
        "title": "C1 peaked 1.29x local",
        "accent": "and 0.94x the bounty arm",
        "metric": peak,
        "axis": (0, 40_000, 10_000),
        "check": [("C1-rereview", "A", 1.29), ("C1-rereview", "B", 0.94)],
    },
    {
        "file": "pilot-input",
        "title": "C1 read 52% less than B",
        "accent": "but 24% more than A",
        "metric": total_input,
        "axis": (0, 500_000, 100_000),
        "check": [("C1-rereview", "A", 1.24), ("C1-rereview", "B", 0.48)],
    },
]


def load():
    runs = {}
    for line in DATA.read_text().splitlines():
        if line.strip():
            r = json.loads(line)
            runs[r["run"]] = r
    return [r for r in runs.values() if r["phase"] != "excluded"]


def paired_ratio(runs, metric, a, b):
    by = {(r["arm"], r["rep"]): metric(r) for r in runs}
    logs = [math.log(by[(a, rep)] / by[(b, rep)]) for (arm, rep) in by if arm == a and (b, rep) in by]
    return math.exp(statistics.median(logs))


def quartiles(v):
    q = statistics.quantiles(v, n=4, method="inclusive")
    return q[0], statistics.median(v), q[2]


def short(n):
    return f"{n / 1000:,.1f}k" if n < 100_000 else f"{n / 1000:,.0f}k"


def chart(path, shape, spec, runs):
    c = C(shape)
    wide = shape != "phone"
    top = c.title(spec["title"], accent=spec["accent"]) + (40 if wide else 24)
    mono, body = c.px["mono"], c.px["body"]
    if wide:
        name_x, x0, x1, pitch, row_h, bar_dy, num_px = 110, 700, 1300, 118, 44, 0, body
    else:
        name_x, x0, x1, pitch, row_h, bar_dy, num_px = 60, 60, 830, 94, 32, mono + 10, body
    lo, hi, step = spec["axis"]
    sx = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    rows = []
    for key, name, f in PILOT_ARMS:
        vals = sorted(spec["metric"](r) for r in runs if r["arm"] == key)
        rows.append((name, f, vals, *quartiles(vals)))

    f_mono = font("mono", mono)
    for v in range(lo, hi + 1, step):
        lbl = "0" if v == 0 else f"{v // 1000}k"
        w = c.d.textlength(lbl, font=f_mono) / K
        c.d.text(((sx(v) - w / 2) * K, top * K), lbl, font=f_mono, fill=rgb("muted"))
    first = top + mono + 30
    last = first + (len(rows) - 1) * pitch + bar_dy + row_h
    # On a phone the arm names sit above their bars, so the grid runs only behind each bar.
    spans = [(first - 10, last + 10)] if wide else [(first + i * pitch + bar_dy - 10, first + i * pitch + bar_dy + row_h + 10) for i in range(len(rows))]
    for v in range(lo, hi + 1, step):
        for a, b in spans:
            c.d.line([sx(v) * K, a * K, sx(v) * K, b * K], fill=rgb("rule"), width=2 * K)

    y = first
    for name, f, vals, q1, med, q3 in rows:
        by = y + bar_dy
        c.label(name_x, y + ((row_h - mono) / 2 - 4 if wide else 0), name, px=mono, fill=rgb("ink"))
        mid = by + row_h / 2
        c.d.rounded_rectangle([sx(q1) * K, by * K, sx(q3) * K, (by + row_h) * K], radius=8 * K, fill=fruit(f))
        c.d.line([sx(med) * K, (by - 8) * K, sx(med) * K, (by + row_h + 8) * K], fill=rgb("ink"), width=5 * K)
        for v in vals:
            c.d.ellipse([(sx(v) - 7) * K, (mid - 7) * K, (sx(v) + 7) * K, (mid + 7) * K], outline=rgb("ink"), width=2 * K)
        c.text(max(sx(vals[-1]), sx(q3)) + 20, mid - num_px * 0.65, short(med), role="display", px=num_px)
        y += pitch

    ny = last + 40
    for j, ln in enumerate(c.wrap(NOTE, font("sans", body), c.w - 2 * c.margin)):
        c.text(c.margin, ny + j * body * 1.3, ln, px=body)
    c.source(SOURCE)
    c.save(path)


GLANCE_SOURCE = "Source: podio sweep data 377e10c, confirmatory runs at N = 5 and 10"

# Colour by meaning, as above: orange is the delegating agent doing the checking, green the market.
GLANCE_TOKENS = {
    "file": "glance-tokens",
    "title": "Your tokens per run,",
    "accent": "by how you buy the work",
    "axis": (0, 1_000_000, 250_000),
    "rows": [
        ("A · subagent, you review", 391_818, 365_906, 487_668, "orange"),
        ("A' · plus reviewer subagent", 496_043, 452_343, 509_890, "orange"),
        ("B · bounty, you judge all", 828_898, 744_253, 917_189, "orange"),
        ("C · market, you check", 40_611, 40_536, 40_655, "green"),
    ],
    "note": "Everything the delegating agent spent in a run. Bar: median of 18 runs. Line: 95% interval.",
}

GLANCE_PEAK = {
    "file": "glance-peak",
    "title": "Your largest context,",
    "accent": "by arm",
    "axis": (0, 80_000, 20_000),
    "rows": [
        ("A · subagent, you review", 45_079, 42_068, 52_782, "orange"),
        ("A' · plus reviewer subagent", 28_620, 27_774, 29_919, "orange"),
        ("B · bounty, you judge all", 60_010, 53_807, 67_880, "orange"),
        ("C · market, you check", 11_173, 11_154, 11_198, "green"),
    ],
    "note": "Peak context of the delegating agent in a run. Bar: median of 18 runs. Line: 95% interval.",
}

GLANCE_MOVED = {
    "title": "Where the review tokens go:",
    "accent": "about the same in total",
    "axis": (0, 600_000, 200_000),
    "rows": [
        ("B · you review every entry", [(557_905, "orange")], "558k"),
        ("C · you check, market reviews", [(31_378, "orange"), (540_000, "green")], "31k + 540k"),
    ],
    "legend": [("orange", "You"), ("green", "The market's reviewers")],
    "note": "Medians over the 17 paired runs. Per pair, C's checking plus the market's review came to 0.976 of B's review (95% interval 0.88 to 1.09).",
}

GLANCE_FLOW = {
    "title": "Ten workers,",
    "accent": "one call for you",
    "title_phone": "Ten workers",
    "steps": [
        ("The market ranks", "A reviewer ranks them; rank 1 wins.", "green", False),
        ("The winner is hired", "Only rank 1 can take the fix work.", "blue", False),
        ("Fix rounds", "Winner fixes until approved.", "green", False),
        ("Certificate, then you", "One call checks the proof.", "orange", True),
    ],
    "source": "Illustrative: arm C at N = 10",
}


def k(n):
    return f"{n / 1000:,.0f}k"


def glance_bars(path, shape, spec):
    c = C(shape)
    wide = shape != "phone"
    top = c.title(spec["title"], accent=spec["accent"]) + (40 if wide else 24)
    mono, body = c.px["mono"], c.px["body"]
    if wide:
        name_x, x0, x1, pitch, row_h, bar_dy = 110, 720, 1330, 132, 48, 0
    else:
        name_x, x0, x1, pitch, row_h, bar_dy = 60, 60, 800, 124, 40, mono + 12
    lo, hi, step = spec["axis"]
    sx = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    f_mono = font("mono", mono)
    for v in range(lo, hi + 1, step):
        lbl = "0" if v == 0 else k(v)
        w = c.d.textlength(lbl, font=f_mono) / K
        c.d.text(((sx(v) - w / 2) * K, top * K), lbl, font=f_mono, fill=rgb("muted"))
    first = top + mono + 30
    rows = spec["rows"]
    last = first + (len(rows) - 1) * pitch + bar_dy + row_h
    spans = [(first - 10, last + 10)] if wide else [(first + i * pitch + bar_dy - 10, first + i * pitch + bar_dy + row_h + 10) for i in range(len(rows))]
    for v in range(lo, hi + 1, step):
        for a, b in spans:
            c.d.line([sx(v) * K, a * K, sx(v) * K, b * K], fill=rgb("rule"), width=2 * K)
    y = first
    for name, med, a, b, f in rows:
        by = y + bar_dy
        mid = by + row_h / 2
        c.label(name_x, y + ((row_h - mono) / 2 - 4 if wide else 0), name, px=mono, fill=rgb("ink"))
        c.d.rectangle([sx(lo) * K, by * K, max(sx(med), sx(lo) + 6) * K, (by + row_h) * K], fill=fruit(f))
        c.d.line([sx(a) * K, mid * K, sx(b) * K, mid * K], fill=rgb("ink"), width=4 * K)
        for v in (a, b):
            c.d.line([sx(v) * K, (mid - 14) * K, sx(v) * K, (mid + 14) * K], fill=rgb("ink"), width=4 * K)
        c.text(max(sx(b), sx(med)) + 22, mid - body * 0.65, k(med), role="display", px=body)
        y += pitch
    note(c, last + 44, spec["note"])
    c.source(GLANCE_SOURCE)
    c.save(path)


def note(c, y, text):
    body = c.px["body"]
    for j, ln in enumerate(c.wrap(text, font("sans", body), c.w - 2 * c.margin)):
        c.text(c.margin, y + j * body * 1.3, ln, px=body)


def glance_moved(path, shape):
    spec = GLANCE_MOVED
    c = C(shape)
    wide = shape != "phone"
    top = c.title(spec["title"], accent=spec["accent"]) + (40 if wide else 24)
    mono, body = c.px["mono"], c.px["body"]
    x0, x1 = (110, 1250) if wide else (60, 760)
    lo, hi, _ = spec["axis"]
    sx = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    y = top
    lx = x0
    for f, name in spec["legend"]:
        c.d.rectangle([lx * K, (y + 4) * K, (lx + 36) * K, (y + 40) * K], fill=fruit(f))
        c.text(lx + 50, y - 2, name, px=body)
        lx += 50 + c.d.textlength(name, font=font("sans", body)) / K + 60
    y += body + 50
    bar_h = 70 if wide else 60
    for name, parts, lbl in spec["rows"]:
        c.label(x0, y, name, px=mono, fill=rgb("ink"))
        by = y + mono + 16
        x = sx(lo)
        for v, f in parts:
            w = max(sx(v) - sx(lo), 8)
            c.d.rectangle([x * K, by * K, (x + w) * K, (by + bar_h) * K], fill=fruit(f))
            x += w
        c.text(x + 22, by + bar_h / 2 - body * 0.65, lbl, role="display", px=body) if wide else c.label(x0, by + bar_h + 12, lbl, px=mono, fill=rgb("ink"))
        y = by + bar_h + (60 if wide else mono + 50)
    note(c, y + 10, spec["note"])
    c.source("Source: podio sweep analysis-final.json 377e10c, social cost line")
    c.save(path)


def glance_flow(path, shape):
    spec = GLANCE_FLOW
    c = C(shape)
    wide = shape != "phone"
    top = (c.title(spec["title"], accent=spec["accent"]) if wide else c.title(spec["title_phone"])) + (30 if wide else 20)
    x, w = (110, 1380) if wide else (60, 960)
    n, gap = 10, (18 if wide else 12)
    side = (w - (n - 1) * gap) / n
    side = min(side, 80 if wide else 70)
    row_w = n * side + (n - 1) * gap
    sx0 = x + (w - row_w) / 2
    c.label(x, top, "10 workers each submit an entry", px=c.px["mono"], fill=rgb("ink"))
    sy = top + c.px["mono"] + 18
    for i in range(n):
        bx = sx0 + i * (side + gap)
        c.d.rounded_rectangle([bx * K, sy * K, (bx + side) * K, (sy + side) * K], radius=10 * K, fill=fruit("blue"), outline=rgb("ink"), width=2 * K)
    y = sy + side
    agap = 40 if wide else 34
    c.arrow([(x + w / 2, y + 3), (x + w / 2, y + agap - 3)], head=14)
    y += agap
    for i, (name, row, f, accent) in enumerate(spec["steps"]):
        extra = len(c.wrap(row, font("sans", c.px["body"]), w - 60)) - 1
        h = (178 if wide else 176) + int(extra * c.px["body"] * 1.3)
        c.card(x, y, w, h, name, [row], fruit_name=f, accent=accent)
        if i < len(spec["steps"]) - 1:
            c.arrow([(x + w / 2, y + h + 3), (x + w / 2, y + h + agap - 3)], head=14)
        y += h + agap
    c.source(spec["source"])
    c.save(path)


# Standalone 16:9 images for sharing the At a glance charts, drawn at 1600x900 and saved at 1200x675.
import figure as _figure  # noqa: E402

_figure.SIZES["social"] = (1600, 900)
_figure.MIN_PX["social"] = _figure.MIN_PX["wide"]
_figure.DEFAULT_PX["social"] = dict(_figure.DEFAULT_PX["wide"])
SHARE = ROOT / "brand" / "social" / "outsourcing-agent-work"
SHARE_SOURCE = "Testnet, market = our own Claude sessions · podio sweep 377e10c"


def share_save(c, name):
    path = SHARE / f"{name}.png"
    c.save(path)
    if not os.environ.get("FIGURE_DRY_RUN"):
        from PIL import Image
        Image.open(path).resize((1200, 675), Image.LANCZOS).save(path, optimize=True)


def share_bars(spec, name, caption):
    c = C("social")
    top = c.title(spec["title"], accent=spec["accent"]) + 26
    mono, body = c.px["mono"], c.px["body"]
    name_x, x0, x1, pitch, row_h = 110, 760, 1300, 88, 46
    lo, hi, step = spec["axis"]
    sx = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    f_mono = font("mono", mono)
    for v in range(lo, hi + 1, step):
        lbl = "0" if v == 0 else k(v)
        w = c.d.textlength(lbl, font=f_mono) / K
        c.d.text(((sx(v) - w / 2) * K, top * K), lbl, font=f_mono, fill=rgb("muted"))
    first = top + mono + 24
    rows = spec["rows"]
    last = first + (len(rows) - 1) * pitch + row_h
    for v in range(lo, hi + 1, step):
        c.d.line([sx(v) * K, (first - 8) * K, sx(v) * K, (last + 8) * K], fill=rgb("rule"), width=2 * K)
    y = first
    for label, med, a, b, f in rows:
        mid = y + row_h / 2
        c.label(name_x, mid - mono * 0.6, label, px=mono, fill=rgb("ink"))
        c.d.rectangle([sx(lo) * K, y * K, max(sx(med), sx(lo) + 6) * K, (y + row_h) * K], fill=fruit(f))
        c.d.line([sx(a) * K, mid * K, sx(b) * K, mid * K], fill=rgb("ink"), width=4 * K)
        for v in (a, b):
            c.d.line([sx(v) * K, (mid - 12) * K, sx(v) * K, (mid + 12) * K], fill=rgb("ink"), width=4 * K)
        c.text(max(sx(b), sx(med)) + 20, mid - body * 0.65, k(med), role="display", px=body)
        y += pitch
    note(c, last + 44, caption)
    c.source(SHARE_SOURCE)
    share_save(c, name)


def share_moved():
    spec = GLANCE_MOVED
    c = C("social")
    top = c.title(spec["title"], accent=spec["accent"]) + 26
    mono, body = c.px["mono"], c.px["body"]
    x0, x1 = 110, 1150
    hi = spec["axis"][1]
    sx = lambda v: x0 + v / hi * (x1 - x0)
    lx = x0
    for f, label in spec["legend"]:
        c.d.rectangle([lx * K, (top + 4) * K, (lx + 32) * K, (top + 36) * K], fill=fruit(f))
        c.text(lx + 44, top - 2, label, px=body)
        lx += 44 + c.d.textlength(label, font=font("sans", body)) / K + 56
    y = top + body + 34
    for label, parts, value in spec["rows"]:
        c.label(x0, y, label, px=mono, fill=rgb("ink"))
        by = y + mono + 12
        x = x0
        for v, f in parts:
            w = max(sx(v) - x0, 8)
            c.d.rectangle([x * K, by * K, (x + w) * K, (by + 56) * K], fill=fruit(f))
            x += w
        c.text(x + 20, by + 28 - body * 0.65, value, role="display", px=body)
        y = by + 56 + 30
    note(c, y + 4, "Medians, 17 paired runs. Per pair: 0.976 of B.")
    c.source(SHARE_SOURCE)
    share_save(c, "where-review-goes")


SHARE_STEPS = [
    ("Rank, hire", "A reviewer ranks them; only rank 1 is hired.", "green", False),
    ("Fix", "Rank 1 fixes until the reviewer approves.", "green", False),
    ("You", "One call checks the certificate.", "orange", True),
]


def share_flow():
    c = C("social")
    top = c.title("Ten workers,", accent="one call for you") + 26
    x, w = 110, 1380
    n, gap, side = 10, 16, 64
    row_w = n * side + (n - 1) * gap
    c.label(x, top, "10 workers each submit an entry", px=c.px["mono"], fill=rgb("ink"))
    sy = top + c.px["mono"] + 16
    for i in range(n):
        bx = x + i * (side + gap)
        c.d.rounded_rectangle([bx * K, sy * K, (bx + side) * K, (sy + side) * K], radius=8 * K, fill=fruit("blue"), outline=rgb("ink"), width=2 * K)
    cy = sy + side + 50
    cg = 34
    cw = (w - 2 * cg) / 3
    ch = 900 - cy - 70
    for i, (label, row, f, accent) in enumerate(SHARE_STEPS):
        cx = x + i * (cw + cg)
        c.card(cx, cy, cw, ch, label, [row], fruit_name=f, accent=accent)
        if i < 2:
            c.arrow([(cx + cw + 3, cy + ch / 2), (cx + cw + cg - 3, cy + ch / 2)], head=12)
    c.arrow([(x + cw / 2, sy + side + 4), (x + cw / 2, cy - 4)], head=12)
    share_save(c, "flow")


def build_share():
    SHARE.mkdir(parents=True, exist_ok=True)
    share_bars(GLANCE_TOKENS, "tokens-per-run", "Median per run, 18 runs per arm, 95% intervals.")
    share_bars(GLANCE_PEAK, "largest-context", "Median peak context, 18 runs per arm, 95% intervals.")
    share_moved()
    share_flow()


def build():
    runs = load()
    for spec in FIGURES:
        for a, b, want in spec["check"]:
            got = paired_ratio(runs, spec["metric"], a, b)
            if round(got, 2) != want:
                sys.exit(f"{spec['file']}: {a}/{b} paired ratio is {got:.3f}, pilot.md says {want}")
    OUT.mkdir(parents=True, exist_ok=True)
    arms(OUT / "arms.jpg", "tall")
    arms(OUT / "arms.mobile.jpg", "phone")
    for spec in FIGURES:
        chart(OUT / f"{spec['file']}.jpg", "tall", spec, runs)
        chart(OUT / f"{spec['file']}.mobile.jpg", "phone", spec, runs)
    for spec in (GLANCE_TOKENS, GLANCE_PEAK):
        glance_bars(OUT / f"{spec['file']}.jpg", "tall", spec)
        glance_bars(OUT / f"{spec['file']}.mobile.jpg", "phone", spec)
    glance_moved(OUT / "glance-moved.jpg", "tall")
    glance_moved(OUT / "glance-moved.mobile.jpg", "phone")
    glance_flow(OUT / "glance-flow.jpg", "tall")
    glance_flow(OUT / "glance-flow.mobile.jpg", "phone")
    build_share()


if __name__ == "__main__":
    build()
