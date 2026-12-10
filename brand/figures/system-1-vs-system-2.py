"""Figures for blog/system-1-vs-system-2/.

    python3 -I brand/figures/system-1-vs-system-2.py        # redraws every image

Numbers are from garita PR #156 at 0920c07, spike/system-1-observer: LESSONS.md,
apply-replay-2026-12-10.jsonl and system2-replay-2026-12-10-{sonnet,opus}.jsonl, recomputed from the
JSONL. Content lives in the constants so the wide and phone versions cannot drift.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / ".claude" / "skills" / "blog-figures" / "scripts"))

from figure import C, K, font, fruit, rgb  # noqa: E402

OUT = ROOT / "blog" / "system-1-vs-system-2"
SRC = "Source: garita PR #156, the same 44 Apply cards, threshold 0.5, 10 Dec 2026"
MODELS = ("SubQ Snap", "Sonnet 5.5", "Opus 5.5")

# Colour by meaning, as in part 4: yellow is System 1 and a false pass, green a pass, red a change
# that weakened a guard, blue System 2.

COST = {
    "title": "A year of verdicts:",
    "accent": "12 cents against $12 and $27",
    "unit": "dollars",
    "bars": [("SubQ Snap", "yellow", 0.12, "$0.12"), ("Sonnet 5.5", "blue", 12.07, "$12"), ("Opus 5.5", "blue", 26.58, "$27")],
    "note": "About five Apply cards a day, at list prices. Per verdict: $0.00006, $0.0066 and $0.0146.",
    "source": SRC,
}

SPEED = {
    "title": "The fast check answers",
    "accent": "3 to 4 times sooner",
    "rows": [("SubQ Snap", "yellow", 0.46, 0.66), ("Sonnet 5.5", "blue", 1.37, 1.74), ("Opus 5.5", "blue", 1.70, 3.61)],
    "note": "Bar and number: the median verdict. Tick: the 90th percentile, 0.66 s, 1.74 s and 3.61 s.",
    "source": SRC,
}

MEASURES = {
    "title": "Every guard-weakening card",
    "accent": "held",
    "measures": [
        ("Would pass, of 44", "green", (16, 9, 11)),
        ("False passes", "yellow", (2, 0, 1)),
        ("Person-minutes saved", "green", (13.5, 9, 10)),
    ],
    "note": "Guard-weakening cards passed: none of 13, for all three.",
    "source": SRC,
}


def rect(c, x, y, w, h, fill):
    c.d.rectangle([x * K, y * K, (x + w) * K, (y + h) * K], fill=fill)


def write(c, x, y, s, role, px, fill=None):
    c.d.text((x * K, y * K), s, font=font(role, px), fill=fill or rgb("ink"))


def note(c, y, s, px):
    for j, ln in enumerate(c.wrap(s, font("sans", px), c.w - 2 * c.margin)):
        c.text(c.margin, y + j * px * 1.3, ln, px=px)


def geometry(shape):
    if shape != "phone":
        return dict(x0=110, bar_x=470, bar_w=900, bar_h=80, pitch=130, name_px=40, num_px=52)
    return dict(x0=60, bar_x=60, bar_w=760, bar_h=70, pitch=150, name_px=36, num_px=44)


def labelled_bars(c, top, rows, top_value, shape, marks=None):
    g = geometry(shape)
    y = top
    for name, f, value, text in rows:
        if shape != "phone":
            c.label(g["x0"], y + (g["bar_h"] - g["name_px"]) / 2 - 4, name, px=g["name_px"], fill=rgb("ink"))
            by = y
        else:
            c.label(g["x0"], y, name, px=g["name_px"], fill=rgb("ink"))
            by = y + 54
        w = max(value / top_value * g["bar_w"], 6)
        rect(c, g["bar_x"], by, w, g["bar_h"], fruit(f))
        if marks:
            m = marks.pop(0) / top_value * g["bar_w"]
            x = g["bar_x"] + m
            c.d.line([(x * K, (by - 12) * K), (x * K, (by + g["bar_h"] + 12) * K)], fill=rgb("ink"), width=5 * K)
            w = max(w, m)
        write(c, g["bar_x"] + w + 20, by + (g["bar_h"] - g["num_px"]) / 2 - 6, text, "display", g["num_px"])
        y += g["pitch"]
    return y


# -- figure 1: a year of verdicts --------------------------------------------------------
def cost(path, shape):
    c = C(shape)
    top = c.title(COST["title"], accent=COST["accent"]) + 50
    y = labelled_bars(c, top, COST["bars"], 26.58, shape)
    note(c, y + 20, COST["note"], 48 if shape != "phone" else 40)
    c.source(COST["source"])
    c.save(path)


# -- figure 2: latency -------------------------------------------------------------------
def speed(path, shape):
    c = C(shape)
    top = c.title(SPEED["title"], accent=SPEED["accent"]) + 50
    rows = [(n, f, med, f"{med:.2f} s") for n, f, med, _ in SPEED["rows"]]
    y = labelled_bars(c, top, rows, 4.6, shape, marks=[p90 for *_, p90 in SPEED["rows"]])
    note(c, y + 20, SPEED["note"], 48 if shape != "phone" else 40)
    c.source(SPEED["source"])
    c.save(path)


# -- figure 3: what each would pass and hold ---------------------------------------------
def measures(path, shape):
    c = C(shape)
    top = c.title(MEASURES["title"], accent=MEASURES["accent"]) + 30
    if shape != "phone":
        x0, bar_x, unit, bar_h, pitch, label_px, name_px = 110, 470, 40, 40, 52, 48, 34
    else:
        x0, bar_x, unit, bar_h, pitch, label_px, name_px = 60, 360, 28, 34, 44, 40, 34
    y = top
    for measure, f, values in MEASURES["measures"]:
        c.text(x0, y, measure, px=label_px)
        y += label_px + 22
        for model, v in zip(MODELS, values):
            c.label(x0, y + (bar_h - name_px) / 2 - 4, model, px=name_px)
            if v:
                rect(c, bar_x, y, v * unit, bar_h, fruit(f))
            s = f"{v:g}"
            write(c, bar_x + v * unit + 16, y - 6, s, "display", 46 if shape != "phone" else 40)
            y += pitch
        y += 24 if shape != "phone" else 20
    note(c, y, MEASURES["note"], 48 if shape != "phone" else 40)
    c.source(MEASURES["source"])
    c.save(path)


FIGS = {"cost": cost, "speed": speed, "measures": measures}


def build():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, fn in FIGS.items():
        fn(OUT / f"{name}.jpg", "tall")
        fn(OUT / f"{name}.mobile.jpg", "phone")


if __name__ == "__main__":
    build()
