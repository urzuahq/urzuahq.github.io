"""Figures for blog/system-1-trial/.

    python3 -I brand/figures/system-1-trial.py        # redraws every image

Numbers are from garita PR #156 at 9d0cd72, spike/system-1-observer: LESSONS.md and
apply-replay-2026-12-10.jsonl. Content lives in the constants so the wide and phone versions cannot drift.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / ".claude" / "skills" / "blog-figures" / "scripts"))

from figure import BAND, C, K, font, fruit, rgb  # noqa: E402

OUT = ROOT / "blog" / "system-1-trial"
SRC = "Source: garita PR #156, replay of 44 Apply cards, 10 Dec 2026"

# Colour by meaning across the post: yellow is System 1 and a false pass, green a pass, orange a
# hold (it waits for the person), red a change that weakened a guard, blue the agent's card.

REPLAY = {
    "title": "Each card is scored and",
    "accent": "nothing is blocked",
    "steps": [
        ("Apply card", ["A protected change an agent prepared and the person applied"], "blue"),
        ("Rebuilt at its time", ["Its patch applied to the repository as it stood that day"], None),
        ("The judge scores it", ["0 to 1: does a person need to look?", "0.5 or more would hold; it is only recorded"], "yellow"),
    ],
}

SQUARES = {
    "title": "All 13 guard-weakening cards",
    "accent": "would hold",
    "groups": [
        ("Would pass", [("green", 14), ("yellow", 2)]),
        ("Would hold", [("red", 13), ("orange", 15)]),
    ],
    "legend": [
        ("green", "Pass, not reworked or skipped: 14"),
        ("yellow", "False pass, later reworked: 2"),
        ("red", "Weakened a guard: 13"),
        ("orange", "Hold, weakens nothing: 15"),
    ],
    "source": SRC + ", threshold 0.5",
}

COMPARE = {
    "title": "17 false passes fell to",
    "accent": "2",
    "models": ("Hand-built", "Judge"),
    "measures": [
        ("Passed", "green", (34, 16)),
        ("False passes", "yellow", (17, 2)),
        ("Guard-weakening passed", "red", (10, 0)),
    ],
    "source": "Source: garita PR #156, the same 44 Apply cards. Hand-built model: leave-one-out, threshold 0.3. Judge: threshold 0.5",
}

SWEEP = {
    "title": "A higher threshold passes more and",
    "accent": "misses more",
    "total": 44,
    # threshold, pass, hold, false passes (counted inside the passes)
    "rows": [("0.3", 13, 31, 1), ("0.5", 16, 28, 2), ("0.7", 18, 26, 4)],
    "note": "No threshold passed a guard-weakening card.",
    "source": SRC,
}


def rect(c, x, y, w, h, fill):
    c.d.rectangle([x * K, y * K, (x + w) * K, (y + h) * K], fill=fill)


def write(c, x, y, s, role, px, fill=None):
    c.d.text((x * K, y * K), s, font=font(role, px), fill=fill or rgb("ink"))


def width(c, s, role, px):
    return c.d.textlength(s, font=font(role, px)) / K


def card_h(c, w, rows):
    name_px = max(c.px["body"] + 8, 52 if c.shape != "phone" else 46)
    lines = sum(len(c.wrap(r, font("sans", c.px["body"]), w - 60)) for r in rows)
    return 28 + BAND + name_px * 1.25 + lines * c.px["body"] * 1.3 + 28


# -- figure 1: how the replay works ------------------------------------------------------
def replay(path, shape):
    c = C(shape)
    if shape == "phone":
        c.px = {**c.px, "body": 40}
    top = c.title(REPLAY["title"], accent=REPLAY["accent"]) + 50
    x, w, gap = (110, 1380, 70) if shape != "phone" else (60, 960, 56)
    y = top
    for i, (name, rows, f) in enumerate(REPLAY["steps"]):
        h = card_h(c, w, rows)
        c.card(x, y, w, h, name, rows, fruit_name=f)
        if i < len(REPLAY["steps"]) - 1:
            c.arrow([(x + w / 2, y + h + 6), (x + w / 2, y + h + gap - 6)])
        y += h + gap
    c.save(path)


# -- figure 2: the 44 cards at threshold 0.5 ---------------------------------------------
def squares(path, shape):
    c = C(shape)
    top = c.title(SQUARES["title"], accent=SQUARES["accent"]) + 40
    if shape != "phone":
        size, gap, cols = (84, 16, (4, 7))
        xs = (110, 110 + 4 * (size + gap) + 140)
        ys = (top, top)
    else:
        size, gap, cols = (62, 10, (8, 10))
        xs = (60, 60)
        ys = (top, top + 60 + 2 * (size + gap) + 36)
    bottom = 0
    for (label, parts), x, y, ncol in zip(SQUARES["groups"], xs, ys, cols):
        n = sum(k for _, k in parts)
        c.label(x, y, f"{label} · {n}", px=40 if shape != "phone" else 36, fill=rgb("ink"))
        i = 0
        for f, k in parts:
            for _ in range(k):
                sx = x + (i % ncol) * (size + gap)
                sy = y + 60 + (i // ncol) * (size + gap)
                rect(c, sx, sy, size, size, fruit(f))
                i += 1
        bottom = max(bottom, y + 60 + -(-n // ncol) * (size + gap))
    ly = bottom + (50 if shape != "phone" else 30)
    px = 48 if shape != "phone" else 40
    pitch = 72 if shape != "phone" else 58
    for j, (f, text) in enumerate(SQUARES["legend"]):
        lx, lyy = c.margin, ly + j * pitch
        rect(c, lx, lyy + 6, 40, 40, fruit(f))
        c.text(lx + 60, lyy, text, px=px)
    c.source(SQUARES["source"])
    c.save(path)


# -- figure 3: hand-built model against the judge ----------------------------------------
def compare(path, shape):
    c = C(shape)
    top = c.title(COMPARE["title"], accent=COMPARE["accent"]) + 30
    if shape != "phone":
        x0, bar_x, unit, bar_h, pitch, label_px, name_px = 110, 470, 26, 52, 74, 48, 36
    else:
        x0, bar_x, unit, bar_h, pitch, label_px, name_px = 60, 330, 16, 46, 64, 42, 34
    y = top
    for measure, f, values in COMPARE["measures"]:
        c.text(x0, y, measure, px=label_px)
        y += label_px + 24
        for model, v in zip(COMPARE["models"], values):
            c.label(x0, y + (bar_h - name_px) / 2 - 4, model, px=name_px)
            if v:
                rect(c, bar_x, y, v * unit, bar_h, fruit(f))
            write(c, bar_x + v * unit + 18, y - 4, str(v), "display", 52 if shape != "phone" else 46)
            y += pitch
        y += 40 if shape != "phone" else 46
    c.source(COMPARE["source"])
    c.save(path)


# -- figure 4: pass and hold across thresholds -------------------------------------------
def sweep(path, shape):
    c = C(shape)
    top = c.title(SWEEP["title"], accent=SWEEP["accent"]) + 40
    if shape != "phone":
        x0, bar_x, bar_w, bar_h, pitch = 110, 300, 1020, 110, 180
    else:
        x0, bar_x, bar_w, bar_h, pitch = 60, 60, 960, 86, 176
    unit = bar_w / SWEEP["total"]
    num_px = 48 if shape != "phone" else 40
    if shape != "phone":
        c.label(bar_x + bar_w + 30, top, "False", px=36, fill=rgb("ink"))
        top += 70
    y = top
    for t, npass, nhold, nfalse in SWEEP["rows"]:
        if shape != "phone":
            write(c, x0, y + (bar_h - 60) / 2 - 6, t, "display", 60)
            by = y
        else:
            c.label(x0, y, f"Threshold {t}", px=36, fill=rgb("ink"))
            by = y + 56
        good = npass - nfalse
        rect(c, bar_x, by, good * unit, bar_h, fruit("green"))
        rect(c, bar_x + good * unit, by, nfalse * unit, bar_h, fruit("yellow"))
        rect(c, bar_x + npass * unit, by, nhold * unit, bar_h, fruit("orange"))
        c.d.line([((bar_x + npass * unit) * K, (by - 10) * K), ((bar_x + npass * unit) * K, (by + bar_h + 10) * K)], fill=rgb("ink"), width=4 * K)
        write(c, bar_x + 18, by + (bar_h - num_px) / 2 - 6, f"{npass} pass", "display", num_px)
        hold_s = f"{nhold} hold"
        write(c, bar_x + bar_w - 18 - width(c, hold_s, "display", num_px), by + (bar_h - num_px) / 2 - 6, hold_s, "display", num_px)
        if shape != "phone":
            write(c, bar_x + bar_w + 50, by + (bar_h - 60) / 2 - 6, str(nfalse), "display", 60)
        else:
            fs = f"{nfalse} false pass" + ("" if nfalse == 1 else "es")
            c.label(c.w - 60 - width(c, fs.upper(), "mono", 36), y, fs, px=36)
        y += pitch
    ly = y + (10 if shape != "phone" else 0)
    px = 48 if shape != "phone" else 40
    items = [("green", "Pass"), ("yellow", "False pass"), ("orange", "Hold")]
    lx = x0 if shape == "phone" else bar_x
    for f, text in items:
        rect(c, lx, ly + 6, 40, 40, fruit(f))
        c.text(lx + 56, ly, text, px=px)
        lx += 56 + width(c, text, "sans", px) + 60
    ny = ly + (90 if shape != "phone" else 76)
    for j, ln in enumerate(c.wrap(SWEEP["note"], font("sans", px), c.w - 2 * c.margin)):
        c.text(c.margin, ny + j * px * 1.3, ln, px=px)
    c.source(SWEEP["source"])
    c.save(path)


FIGS = {
    "replay": (replay, "tall"),
    "squares": (squares, "tall"),
    "compare": (compare, "tall"),
    "sweep": (sweep, "tall"),
}


def build():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, (fn, wide_shape) in FIGS.items():
        fn(OUT / f"{name}.jpg", wide_shape)
        fn(OUT / f"{name}.mobile.jpg", "phone")


if __name__ == "__main__":
    build()
