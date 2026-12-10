"""Figures for blog/skills-are-record-types.

Run: python -I brand/figures/skills-are-record-types.py [name ...]

Every fact in a figure is in the post's text. Each figure has a wide and a phone layout drawn from
one content constant.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / ".claude/skills/blog-figures/scripts"))

from figure import BAND, C, font  # noqa: E402

OUT = ROOT / "blog/skills-are-record-types"


# Colour by meaning, a card is (name, rows, heading, fruit): orange is a proposal that waits for a person's
# decision, yellow what is declared or checked, plain ink what is today or only a finding or not yet shipped.
def card_h(c, w, name, rows, heading=None, fruit_name=None, pad=24):
    cy = 28 + (BAND if fruit_name else 0) + (c.px["mono"] + 14 if heading else 0)
    cy += max(c.px["body"] + 8, 52 if c.shape != "phone" else 46) * 1.25
    body = font("sans", c.px["body"])
    for row in rows:
        cy += len(c.wrap(row, body, w - 60)) * c.px["body"] * 1.3
    return int(cy + pad)


def stack(c, y, cards, x, w, gap, pad=24):
    """Equal-width cards stacked down the canvas; returns the y below the last one."""
    for name, rows, heading, fruit_name in cards:
        h = card_h(c, w, name, rows, heading, fruit_name, pad)
        c.card(x, y, w, h, name, rows, heading=heading, fruit_name=fruit_name)
        y += h + gap
    return y - gap


def pair(c, y, left, right, x, wl, wr, gap):
    """Two cards on one row, equal height, an arrow between; returns the row height."""
    h = max(card_h(c, wl, *left), card_h(c, wr, *right))
    c.card(x, y, wl, h, left[0], left[1], heading=left[2], fruit_name=left[3])
    c.card(x + wl + gap, y, wr, h, right[0], right[1], heading=right[2], fruit_name=right[3])
    c.arrow([(x + wl + 8, y + h / 2), (x + wl + gap - 8, y + h / 2)])
    return h


def side_by_side(c, y, cards, x, w, gap):
    h = max(card_h(c, w, *k) for k in cards)
    for i, (name, rows, heading, fruit_name) in enumerate(cards):
        c.card(x + i * (w + gap), y, w, h, name, rows, heading=heading, fruit_name=fruit_name)
    return y + h


def finish(c, bottom, text, path):
    """Save with the source line, and fail loudly if the content runs into it."""
    c.source(text)
    lines = len(c.wrap(text.upper(), font("mono", c.px["mono"]), c.w - 2 * c.margin))
    top = c.h - 60 - lines * c.px["mono"] * 1.4
    if bottom > top - 20:
        sys.stderr.write(f"figure: {Path(path).name} content ends at {bottom:.0f}px, source line starts at {top:.0f}px\n")
    c.save(path)


# 1. What a skill file is -------------------------------------------------------------------------
KINDS = {
    "title": "A skill is a",
    "accent": "folder",
    "cards": [
        ("Skill", ["A folder named after the skill", "SKILL.md: a header and instructions", "Sometimes scripts beside it"], "A folder", None),
        ("Slash command", ["One Markdown file", "A frontmatter header", "In a folder such as .claude/commands/", "done.md is /done"], "A file", None),
    ],
    "source": "",
}


def kinds(path, shape):
    c = C(shape)
    top = c.title(KINDS["title"], accent=KINDS["accent"], px=76 if shape == "phone" else None) + 30
    if shape != "phone":
        bottom = side_by_side(c, top + 20, KINDS["cards"], 110, 670, 40)
    else:
        bottom = stack(c, top + 20, KINDS["cards"], 60, 960, 40)
    finish(c, bottom, KINDS["source"], path)


# 2. Two shapes 0.4.20 cannot declare -------------------------------------------------------------
SHAPES = {
    "title": "Not declarable:",
    "accent": "two shapes",
    "rows": [
        {
            "label": "A record that is a folder",
            "today": ("One file", ["Each record is one file"]),
            "proposed": ("layout: folder", ["An entry file holds the header", "Other files are attachments", "A missing or unreferenced attachment: a finding"]),
            "ref": "RFC-52",
        },
        {
            "label": "A record named, not numbered",
            "today": ("Prefix + number", ["An identity pattern must capture both"]),
            "proposed": ("from: name", ["The id is the file or folder name", "A pointer reads CMD-done"]),
            "ref": "RFC-54",
        },
    ],
    "source": "RFC-52 and RFC-54, both Draft. Not shipped.",
}


def shapes(path, shape):
    c = C(shape)
    top = c.title(SHAPES["title"], accent=SHAPES["accent"], px=76 if shape == "phone" else None) + (25 if shape != "phone" else 15)
    if shape != "phone":
        c.label(110, top, "Today, 0.4.20")
        c.label(770, top, "Proposed")
        y = top + c.px["mono"] + 30
        for r in SHAPES["rows"]:
            c.label(110, y, r["label"] + " (" + r["ref"] + ")")
            y += c.px["mono"] + 14
            y += pair(c, y, (*r["today"], None, None), (*r["proposed"], None, "orange"), 110, 560, 770, 60) + 14
        bottom = y - 14
    else:
        cards = [
            (r["proposed"][0], ["Today: " + r["today"][1][0].lower(), "Proposed: " + r["proposed"][1][0][0].lower() + r["proposed"][1][0][1:]] + r["proposed"][1][1:], r["label"] + " " + r["ref"], "orange")
            for r in SHAPES["rows"]
        ]
        bottom = stack(c, top, cards, 60, 960, 20, pad=12)
    finish(c, bottom, SHAPES["source"], path)


# 3. Each finding follows from a declaration ------------------------------------------------------
FINDINGS = {
    "title": "Each finding comes from",
    "accent": "a declaration",
    "rows": [
        ("name", ["max_length: 64", "equals: id"], ["Over 64 characters, or not the folder name"]),
        ("description", ["forbid_pattern"], ["Holds an XML tag"]),
        ("layout: folder", ["entry: SKILL.md"], ["A folder with no SKILL.md", "A referenced attachment that is missing"]),
    ],
    "source": "Proposed syntax, RFC-52; findings, MILE-402. Not shipped.",
}


def findings(path, shape):
    c = C(shape)
    top = c.title(FINDINGS["title"], accent=FINDINGS["accent"], px=76 if shape == "phone" else None) + 20
    if shape != "phone":
        c.label(110, top, "Declared")
        c.label(770, top, "Finding")
        y = top + c.px["mono"] + 30
        for name, declared, found in FINDINGS["rows"]:
            y += pair(c, y, (name, declared, None, "yellow"), ("Finding", found, None, None), 110, 560, 770, 60) + 40
        bottom = y - 40
    else:
        cards = [(name, [", ".join(declared)] + ["Finding: " + f[0].lower() + f[1:] for f in found], None, "yellow") for name, declared, found in FINDINGS["rows"]]
        bottom = stack(c, top + 20, cards, 60, 960, 16, pad=12)
    finish(c, bottom, FINDINGS["source"], path)


# 4. What it would not do -------------------------------------------------------------------------
LIMIT = {
    "title": "A check sees shape, not",
    "accent": "whether a skill is good",
    "cards": [
        ("Shape and links", ["The declared header shape", "Links resolve"], "Would check", "yellow"),
        ("Whether it is good", ["A skill can pass every check and still give an agent bad instructions", "RFC-52 non-goals: judging what a record says, running evals, calling a model"], "Would not check", "orange"),
    ],
    "source": "Source: RFC-52, as described in the post.",
}


def limit(path, shape):
    c = C(shape)
    top = c.title(LIMIT["title"], accent=LIMIT["accent"], px=76 if shape == "phone" else None) + 30
    if shape != "phone":
        bottom = side_by_side(c, top + 20, LIMIT["cards"], 110, 670, 40)
    else:
        bottom = stack(c, top + 20, LIMIT["cards"], 60, 960, 40)
    finish(c, bottom, LIMIT["source"], path)


# 5. Where this stands ----------------------------------------------------------------------------
STANDS = {
    "title": "Nothing here has",
    "accent": "shipped",
    "cards": [
        ("RFC-52 and RFC-54", ["Status: Draft. Neither is accepted; an ADR still has to decide each."], "Proposed", "orange"),
        ("MILE-380, 402, 405", ["Status: Planned, Phase 1."], "Planned", "yellow"),
        ("Not in any release", ["Targeted for urzua's R2 release, 23 December 2026."], "Shipped", None),
    ],
    "source": "Source: the proposals, urzuahq/urzua pull request 722.",
}


def stands(path, shape):
    c = C(shape)
    top = c.title(STANDS["title"], accent=STANDS["accent"], px=76 if shape == "phone" else None) + 30
    if shape != "phone":
        bottom = stack(c, top + 20, STANDS["cards"], 110, 1380, 40)
    else:
        bottom = stack(c, top + 20, STANDS["cards"], 60, 960, 30)
    finish(c, bottom, STANDS["source"], path)


FIGURES = {
    "kinds": (kinds, "wide"),
    "shapes": (shapes, "tall"),
    "findings": (findings, "tall"),
    "limit": (limit, "tall"),
    "stands": (stands, "tall"),
}

if __name__ == "__main__":
    for name in sys.argv[1:] or FIGURES:
        fn, wide = FIGURES[name]
        fn(OUT / f"{name}.jpg", wide)
        fn(OUT / f"{name}.mobile.jpg", "phone")
