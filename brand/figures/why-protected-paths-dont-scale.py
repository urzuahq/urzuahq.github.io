"""Figures for blog/why-protected-paths-dont-scale/index.html.

    python3 -I brand/figures/why-protected-paths-dont-scale.py        # redraws every image

Content lives in the constants so the wide and phone versions cannot drift.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / ".claude" / "skills" / "blog-figures" / "scripts"))

from figure import BAND, C, K, font, fruit, rgb  # noqa: E402

OUT = ROOT / "blog" / "why-protected-paths-dont-scale"
LOG = "Source: orchestration log, 28 November to 10 December 2026"

FLOW = {
    "title": "Every protected change waits for",
    "accent": "one person",
    "steps": [
        ("Step 1", "Agent", ["Prepares the patch and stops"]),
        ("Step 2", "Apply card", ["The maintainer applies the patch"]),
        ("Step 3", "Approval", ["The maintainer approves the pull request"]),
    ],
    "source": "",
}

ROLLOUT = {
    "title": "24 of 55 cards were",
    "accent": "one policy, every repository",
    "rows": [
        ("Resize the protected paths", 9),
        ("Review gate, with a redo", 7),
        ("Add a roadmap relation", 5),
        ("Guarded auto-merge", 3),
    ],
    "source": LOG,
}

COST = {
    "title": "The cost was",
    "accent": "55 interruptions",
    "tally": "55 Apply cards, one person",
    "tally_note": "Each one: read a patch, apply it, usually approve the pull request.",
    "total": 55,
    "bars_label": "Time from filed to applied",
    "bars": [("Half within about 12 minutes", 12), ("Three in four within 1.7 hours", 102)],
    "axis": [(0, "0"), (60, "1 h"), (120, "2 h")],
    "axis_max": 120,
    "source": LOG,
}

LOOP = {
    "title": "An agent can change",
    "accent": "its own rules",
    "cards": [
        ("Agent", ["Edits a protected file"]),
        ("Change", ["Switch a check off", "Widen who may merge", "Change what an agent is told"]),
        ("Rules", ["The ones the agent is held to"]),
    ],
    "back": "The gate changing itself",
    "source": "",
}


# Colour by meaning: blue is the agent, orange is what waits for the person, red is the open gap.
STEP_FRUIT = ("blue", "orange", "orange")
LOOP_FRUIT = ("blue", "orange", "orange")


def rect(c, x, y, w, h, fill):
    c.d.rectangle([x * K, y * K, (x + w) * K, (y + h) * K], fill=fill)


def num(c, x, y, s, px):
    c.d.text((x * K, y * K), s, font=font("display", px), fill=rgb("ink"))


def line(c, pts, fill, width=4):
    c.d.line([(x * K, y * K) for x, y in pts], fill=fill, width=width * K)


# -- figure 1: the apply flow ------------------------------------------------------------
def apply_flow(path):
    c = C("wide")
    c.title(FLOW["title"], accent=FLOW["accent"])
    w, gap, y, h = 420, 60, 360, 444
    for i, (heading, name, rows) in enumerate(FLOW["steps"]):
        x = 110 + i * (w + gap)
        c.card(x, y, w, h, name, rows, heading=heading, fruit_name=STEP_FRUIT[i])
        if i < 2:
            c.arrow([(x + w + 8, y + h / 2), (x + w + gap - 8, y + h / 2)])
    c.source(FLOW["source"])
    c.save(path)


def apply_flow_mobile(path):
    c = C("phone")
    top = c.title(FLOW["title"], accent=FLOW["accent"]) + 40
    w, gap = 960, 56
    y = top
    for i, ((heading, name, rows), h) in enumerate(zip(FLOW["steps"], (221, 221, 281))):
        c.card(60, y, w, h, name, rows, heading=heading, fruit_name=STEP_FRUIT[i])
        if i < 2:
            c.arrow([(540, y + h + 6), (540, y + h + gap - 6)])
        y += h + gap
    c.source(FLOW["source"])
    c.save(path)


# -- figure 2: one policy, every repository --------------------------------------------
def rollout(path):
    c = C("wide")
    top = c.title(ROLLOUT["title"], accent=ROLLOUT["accent"]) + 60
    unit = 100  # px per card
    for i, (name, n) in enumerate(ROLLOUT["rows"]):
        y = top + i * 130
        c.text(110, y, name, px=48)
        rect(c, 110, y + 62, n * unit, 44, fruit("orange"))
        num(c, 110 + n * unit + 24, y + 56, str(n), 56)
    c.source(ROLLOUT["source"])
    c.save(path)


def rollout_mobile(path):
    c = C("phone")
    top = c.title(ROLLOUT["title"], accent=ROLLOUT["accent"]) + 40
    unit = 80
    for i, (name, n) in enumerate(ROLLOUT["rows"]):
        y = top + i * 175
        c.text(60, y, name, px=42)
        rect(c, 60, y + 58, n * unit, 50, fruit("orange"))
        num(c, 60 + n * unit + 20, y + 56, str(n), 52)
    c.source(ROLLOUT["source"])
    c.save(path)


# -- figure 3: the cost was interruptions ----------------------------------------------
def tally(c, x, y, per_row, size, gap):
    for i in range(COST["total"]):
        rect(c, x + (i % per_row) * (size + gap), y + (i // per_row) * (size + gap), size, size, fruit("orange"))
    rows = -(-COST["total"] // per_row)
    return y + rows * (size + gap)


def time_bars(c, x, y, width, label_px, bar_h, pitch):
    for i, (label, minutes) in enumerate(COST["bars"]):
        by = y + i * pitch
        c.text(x, by, label, px=label_px)
        rect(c, x, by + label_px + 22, minutes / COST["axis_max"] * width, bar_h, fruit("orange"))
    ay = y + len(COST["bars"]) * pitch
    line(c, [(x, ay), (x + width, ay)], rgb("muted"), 3)
    for minutes, tick in COST["axis"]:
        tx = x + minutes / COST["axis_max"] * width
        line(c, [(tx, ay), (tx, ay + 14)], rgb("muted"), 3)
        off = 0 if minutes == 0 else (-60 if minutes == COST["axis_max"] else -20)
        c.label(tx + off, ay + 22, tick)
    return ay + 70


def cost(path):
    c = C("tall")
    top = c.title(COST["title"], accent=COST["accent"]) + 40
    c.label(110, top, COST["tally"])
    y = tally(c, 110, top + 60, 28, 40, 8)
    for j, ln in enumerate(c.wrap(COST["tally_note"], font("sans", 48), 1380)):
        c.text(110, y + 30 + j * 62, ln, px=48)
    y += 30 + 2 * 62 + 70
    c.label(110, y, COST["bars_label"])
    time_bars(c, 110, y + 70, 1380, 48, 50, 150)
    c.source(COST["source"])
    c.save(path)


def cost_mobile(path):
    c = C("phone")
    top = c.title(COST["title"], accent=COST["accent"]) + 30
    c.label(60, top, COST["tally"])
    y = tally(c, 60, top + 50, 14, 44, 8)
    for j, ln in enumerate(c.wrap(COST["tally_note"], font("sans", 42), 960)):
        c.text(60, y + 20 + j * 55, ln, px=42)
    y += 20 + 2 * 55 + 40
    c.label(60, y, COST["bars_label"])
    time_bars(c, 60, y + 55, 960, 42, 40, 120)
    c.source(COST["source"])
    c.save(path)


# -- figure 4: the gate changes itself -------------------------------------------------
ITEM_GAP = 30


def item_card(c, x, y, w, h, name, rows, fruit_name):
    """A card whose rows are separate items: an ink dash leads each, wrapped lines hang under the text."""
    c.card(x, y, w, h, name, [], fruit_name=fruit_name)
    name_px = max(c.px["body"] + 8, 52 if c.shape != "phone" else 46)
    cy = y + 28 + BAND + name_px * 1.25
    body = font("sans", c.px["body"])
    indent = c.d.textlength("- ", font=body) / K
    for row in rows:
        c.d.text(((x + 30) * K, cy * K), "-", font=body, fill=rgb("ink"))
        for line in c.wrap(row, body, w - 60 - indent):
            c.d.text(((x + 30 + indent) * K, cy * K), line, font=body, fill=rgb("muted"))
            cy += c.px["body"] * 1.3
        cy += ITEM_GAP
    if cy - ITEM_GAP > y + h:
        sys.stderr.write(f"figure: card '{name}' items overflow its box by {cy - ITEM_GAP - (y + h):.0f}px\n")


def loop_card(c, x, y, w, h, i, name, rows):
    if len(rows) > 1:
        item_card(c, x, y, w, h, name, rows, LOOP_FRUIT[i])
    else:
        c.card(x, y, w, h, name, rows, fruit_name=LOOP_FRUIT[i])


def loop(path):
    c = C("tall")
    top = c.title(LOOP["title"], accent=LOOP["accent"]) + 50
    w, gap, h = 420, 60, 690
    hs = (316, 690, 316)
    for i, (name, rows) in enumerate(LOOP["cards"]):
        x = 110 + i * (w + gap)
        loop_card(c, x, top, w, hs[i], i, name, rows)
        if i < 2:
            c.arrow([(x + w + 8, top + 90), (x + w + gap - 8, top + 90)])
    acc = fruit("red")
    by = top + h + 70
    x1, x3 = 110 + w / 2, 110 + 2 * (w + gap) + w / 2
    line(c, [(x3, top + hs[2] + 8), (x3, by), (x1, by)], acc)
    c.arrow([(x1 + 10, by), (x1, by), (x1, top + hs[0] + 8)], fill=acc)
    c.label(x1 + 40, by + 24, LOOP["back"], fill=fruit("red", text=True))
    c.source(LOOP["source"])
    c.save(path)


def loop_mobile(path):
    c = C("phone")
    top = c.title(LOOP["title"], accent=LOOP["accent"]) + 40
    w, gap = 800, 56
    hs = [181, 392, 181]
    y = top
    ys = []
    for (name, rows), h in zip(LOOP["cards"], hs):
        loop_card(c, 60, y, w, h, len(ys), name, rows)
        ys.append((y, h))
        y += h + gap
    for (y0, h0) in ys[:2]:
        c.arrow([(460, y0 + h0 + 6), (460, y0 + h0 + gap - 6)])
    acc = fruit("red")
    rx = 60 + w + 80
    y_mid3 = ys[2][0] + ys[2][1] / 2
    y_mid1 = ys[0][0] + ys[0][1] / 2
    line(c, [(60 + w + 8, y_mid3), (rx, y_mid3), (rx, y_mid1)], acc)
    c.arrow([(rx, y_mid1), (60 + w + 8, y_mid1)], fill=acc)
    c.source(LOOP["source"])
    c.save(path)


if __name__ == "__main__":
    for name, wide, phone in (
        ("apply-flow", apply_flow, apply_flow_mobile),
        ("one-policy-every-repository", rollout, rollout_mobile),
        ("fifty-five-interruptions", cost, cost_mobile),
        ("gate-changes-itself", loop, loop_mobile),
    ):
        wide(OUT / f"{name}.jpg")
        phone(OUT / f"{name}.mobile.jpg")
