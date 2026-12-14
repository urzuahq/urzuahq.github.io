"""Figures for blog/outsourcing-agent-work/.

    python3 -I brand/figures/outsourcing-agent-work.py        # redraws every image

The three arms are those of podio's outsourcing-sweep test plan. The pilot charts' data is
urzuahq/podio docs/findings/outsourcing-sweep/runs.jsonl on findings/outsourcing-sweep-wip at
3c02d3b, copied to brand/figures/data/. A later line for a run replaces an earlier one, and the
excluded run is left out, as in podio's pilot.md. The script checks its paired ratios against
pilot.md's before drawing, so a title cannot drift from the data.
"""

import json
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


if __name__ == "__main__":
    build()
