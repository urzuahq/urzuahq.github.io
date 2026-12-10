"""Figures for blog/guardrails-follow-risk/index.html.

    python3 -I brand/figures/guardrails-follow-risk.py   (run from the repo root)

Every figure has a wide function and a phone function that share one content constant.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / ".claude" / "skills" / "blog-figures" / "scripts"))

from figure import C, K, font, rgb  # noqa: E402

OUT = ROOT / "blog" / "guardrails-follow-risk"

GAP = {
    "title": "One gap",
    "accent": "stays open",
    "cols": [
        [("Done", "Own identity", ["A GitHub App identity"]), ("Done", "Code-owner review", ["On protected paths"])],
        [("Gap", "Developer's user", ["On their machine"]), ("Gap", "Admin token", ["Agent can reach it"])],
    ],
    "source": "Illustrative",
}

QUESTIONS = {
    "title": "A control must",
    "accent": "earn its weight",
    "items": [
        ("Question 1", "How much damage could it do?", ["A typo in a draft post and a leaked signing key are not the same size."]),
        ("Question 2", "How fast is it caught?", ["Checked on every pull request: minutes. No check: maybe never."]),
        ("Question 3", "How fast is it undone?", ["In git: one revert. A published release or a rotated secret: not."]),
    ],
    "source": "Illustrative",
}

LAYERS = {
    "title": "Guard, detect,",
    "accent": "undo cheaply",
    "items": [
        (None, "Guard: the normal case", ["The harness refuses an edit that accepts a record or writes a protected path."]),
        (None, "Detect: the rest", ["CI checks every pull request. A shell command that changes a protected path is reported, not stopped."]),
        (None, "Undo: cheaply", ["Records and configuration live in git. A bad change is a revert."]),
    ],
    "source": "Illustrative",
}

LOCK = {
    "title": "Lock down what",
    "accent": "does not undo",
    "items": [
        ("A release", ["Goes out to people who install it"]),
        ("A secret", ["Stays exposed until it is rotated"]),
        ("Production data", ["Not always recoverable"]),
    ],
    "decide": ("A person decides", ["An agent does not hold the key"]),
    "source": "Illustrative",
}


def card_h(c, w, name, rows, heading=True, pad=24):
    """Height of a card as C.card lays it out, plus padding."""
    h = 28 + (c.px["mono"] + 14 if heading else 0)
    h += max(c.px["body"] + 8, 52 if c.shape != "phone" else 46) * 1.25
    body = font("sans", c.px["body"])
    for row in rows:
        h += len(c.wrap(row, body, w - 60)) * c.px["body"] * 1.3
    return int(h + pad)


def stack(c, items, top, bottom, w, x, gap=None):
    """Full-width cards from top, spaced evenly down to bottom."""
    hs = [card_h(c, w, n, r, heading=bool(hd)) for hd, n, r in items]
    gap = gap if gap is not None else (bottom - top - sum(hs)) / (len(items) - 1)
    y = top
    for (heading, name, rows), h in zip(items, hs):
        c.card(x, y, w, h, name, rows, heading=heading)
        y += h + gap


def gap_wide(path):
    c = C("wide")
    top = c.title(GAP["title"], accent=GAP["accent"]) + 70
    w = 670
    h = max(card_h(c, w, n, r) for col in GAP["cols"] for _, n, r in col)
    for i, col in enumerate(GAP["cols"]):
        x = 110 + i * 710 + (0 if i == 0 else 10)
        for j, (heading, name, rows) in enumerate(col):
            y = top + j * (h + 130)
            c.card(x, y, w, h, name, rows, heading=heading)
            if j == 0:
                c.arrow([(x + w / 2, y + h + 8), (x + w / 2, y + h + 122)], fill=rgb("accent") if i else None)
    c.source(GAP["source"])
    c.save(OUT / "gap.jpg")


def gap_phone(path):
    c = C("phone")
    top = c.title(GAP["title"], accent=GAP["accent"]) + 40
    y = top
    for i, col in enumerate(GAP["cols"]):
        for j, (heading, name, rows) in enumerate(col):
            h = card_h(c, 960, name, rows, pad=12)
            c.card(60, y, 960, h, name, rows, heading=heading)
            if j == 0:
                c.arrow([(540, y + h + 6), (540, y + h + 44)], fill=rgb("accent") if i else None)
            y += h + (50 if j == 0 else 64)
    c.source(GAP["source"])
    c.save(path)


def rows_wide(content, name):
    c = C("tall")
    top = c.title(content["title"], accent=content["accent"]) + 50
    stack(c, content["items"], top, 1230, 1380, 110)
    c.source(content["source"])
    c.save(OUT / f"{name}.jpg")


def rows_phone(content, name):
    c = C("phone")
    top = c.title(content["title"], accent=content["accent"]) + 40
    stack(c, content["items"], top, 1190, 960, 60)
    c.source(content["source"])
    c.save(OUT / f"{name}.mobile.jpg")


def lock_wide():
    c = C("tall")
    top = c.title(LOCK["title"], accent=LOCK["accent"]) + 50
    w = 680
    items = [(None, n, r) for n, r in LOCK["items"]]
    hs = [card_h(c, w, n, r, heading=False) for _, n, r in items]
    gap = (1230 - top - sum(hs)) / 2
    y, mids = top, []
    for (_, name, rows), h in zip(items, hs):
        c.card(110, y, w, h, name, rows)
        mids.append(y + h / 2)
        y += h + gap
    bottom = y - gap
    dn, drows = LOCK["decide"]
    dx = 110 + w + 80
    dw = 1490 - dx
    dh = card_h(c, dw, dn, drows, heading=False)
    mid = (top + bottom) / 2
    c.box(dx, top, dw, bottom - top)
    ty = mid - dh / 2 + 28
    c.d.text(((dx + 30) * K, ty * K), dn, font=font("display", 52), fill=rgb("ink"))
    ty += 52 * 1.25
    body = font("sans", c.px["body"])
    for row in drows:
        for line in c.wrap(row, body, dw - 60):
            c.d.text(((dx + 30) * K, ty * K), line, font=body, fill=rgb("muted"))
            ty += c.px["body"] * 1.3
    for m in mids:
        c.arrow([(110 + w + 8, m), (dx - 8, m)], fill=rgb("accent"))
    c.source(LOCK["source"])
    c.save(OUT / "lockdown.jpg")


def lock_phone():
    c = C("phone")
    y = c.title(LOCK["title"], accent=LOCK["accent"]) + 40
    items = [(n, r) for n, r in LOCK["items"]] + [LOCK["decide"]]
    for i, (name, rows) in enumerate(items):
        h = card_h(c, 960, name, rows, heading=False)
        c.card(60, y, 960, h, name, rows)
        if i < 3:
            c.arrow([(540, y + h + 6), (540, y + h + 38)], fill=rgb("accent"))
        y += h + 44
    c.source(LOCK["source"])
    c.save(OUT / "lockdown.mobile.jpg")


if __name__ == "__main__":
    gap_wide(None)
    gap_phone(OUT / "gap.mobile.jpg")
    rows_wide(QUESTIONS, "questions")
    rows_phone(QUESTIONS, "questions")
    rows_wide(LAYERS, "layers")
    rows_phone(LAYERS, "layers")
    lock_wide()
    lock_phone()
