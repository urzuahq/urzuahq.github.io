"""Figures for blog/system-0/. Run from the repo root:

    python3 -I brand/figures/system-0.py all

Every fact below is in the post's own text; the wide and phone layouts share the content constants.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / ".claude/skills/blog-figures/scripts"))

from figure import C, K, font, fruit, rgb  # noqa: E402

OUT = ROOT / "blog/system-0"

SYS = ("green", "yellow", "orange")  # System 0, 1, 2: fast, middle, slow

LADDER = {
    "title": "Each hands on only",
    "accent": "what it could not settle",
    "rungs": [
        ("System 0", "urzua", "Does the test exist, and is it linked?", "A fact", "~20 ms"),
        ("System 1", "decision model", "Is this the right test?", "A score", "~1 s"),
        ("System 2", "LLM", "What does this test actually do?", "An explanation", "10 s and up"),
    ],
    "source": "Source: the post. 20 ms measured on a 51-record repository; about 1 s per question; LLM time is typical, not measured.",
}

FLOW = {
    "title": "Each step stops",
    "accent": "a different failure",
    "claim": ['TASK-12 "Refund part of an order" is done.', "Test: tests/refunds.rs::refunds_one_item_of_two"],
    "steps": [
        ("System 0 · a fact", "The test exists and is linked", "Stops the claim that has no test at all."),
        ("System 1 · a score", "Is it the right test? 0.91", "Stops a test that is about something else."),
        ("System 2 · an explanation", "What does it actually do?", "Tells a person what they are about to accept."),
    ],
    "source": "",
}

PLANES = {
    "title": "Records hold the decision; garita returns",
    "accent": "one verdict",
    "gov": ("Governance plane", "The records",
            "With urzua as their engine. People decide here: a record says what was decided, who accepted it and what counts as evidence."),
    "ctl": ("Control plane", "garita",
            "Runs the checks a change's declared risk calls for and returns one verdict."),
    "chips": ["System 0", "System 1", "System 2"],
    "note": "garita has a first release and does not yet read the records or risk classes.",
    "source": "",
}

THREE = {
    "title": "Three steps, fastest first,",
    "accent": "slowest last",
    "steps": [
        ("System 0", "urzua", "Does the test exist, and is it linked?", "A fact", "~20 ms"),
        ("System 1", "decision model", "Is this the right test?", "A score", "~1 s"),
        ("System 2", "LLM", "What does this test actually do?", "An explanation", "10 s and up"),
    ],
    "handoff": "Each hands the next only what it could not settle.",
    "source": "",
}

NUMBERS = {
    "title": "Cheap enough to ask on",
    "accent": "every change",
    "stats": [
        ("20 ms", "urzua checks a 51-record repository", "green"),
        ("~1 s", "per decision-model question", "yellow"),
        ("319", "input tokens for one record-sized question", "yellow"),
        ("58 of 58", "identical answers when 58 questions were replayed twice", "yellow"),
    ],
    "source": "Source: the post. 20 ms is urzua check on decision-agent-kit's 51 records; the rest measured by that project, 17 November 2026.",
}


def lines(c, text, role, px, width):
    return c.wrap(text, font(role, px), width)


def put(c, x, y, text, role, px, fill=None, width=None, lh=1.3):
    """Draw text (wrapped if width is given); return the y below it."""
    c._check("mono" if role == "mono" else "body", px)
    for ln in (lines(c, text, role, px, width) if width else [text]):
        c.d.text((x * K, y * K), ln, font=font(role, px), fill=fill or rgb("ink"))
        y += px * lh
    return y


def need(c, name, y, bottom):
    if y > bottom:
        sys.stderr.write(f"figure: {name} text overflows its box by {y - bottom:.0f}px\n")


def ladder(path):
    c = C("tall")
    top = c.title(LADDER["title"], accent=LADDER["accent"]) + 20
    x, w, h, gap = 110, 1380, 290, 36
    for i, (sysn, kind, ask, ans, t) in enumerate(LADDER["rungs"]):
        y = top + i * (h + gap)
        c.box(x, y, w, h, stripe=SYS[i])
        c.label(x + 30, y + 44, sysn, fill=fruit(SYS[i], text=True))
        put(c, x + 30, y + 90, kind, "display", 48, width=240, lh=1.2)
        c.d.line([(x + 290) * K, (y + 48) * K, (x + 290) * K, (y + h - 28) * K], fill=rgb("rule"), width=3 * K)
        c.label(x + 320, y + 44, "Question")
        e = put(c, x + 320, y + 90, ask, "sans", 48, width=590)
        need(c, ask, e, y + h - 10)
        c.d.line([(x + 940) * K, (y + 48) * K, (x + 940) * K, (y + h - 28) * K], fill=rgb("rule"), width=3 * K)
        c.label(x + 970, y + 44, "Gives you")
        e = put(c, x + 970, y + 90, ans, "display", 48, width=390, lh=1.2)
        e = put(c, x + 970, e + 6, t, "sans", 48, fill=fruit(SYS[i], text=True))
        need(c, ans, e, y + h - 10)
        if i < 2:
            c.arrow([(x + w / 2, y + h + 4), (x + w / 2, y + h + gap - 4)], head=14)
    c.source(LADDER["source"])
    c.save(OUT / "ladder.jpg")


def ladder_mobile(path):
    c = C("phone")
    top = c.title(LADDER["title"], accent=LADDER["accent"], px=72) + 30
    x, w, gap = 60, 960, 24
    y = top
    for i, (sysn, kind, ask, ans, t) in enumerate(LADDER["rungs"]):
        h = 290 if i == 0 else 238
        c.box(x, y, w, h, stripe=SYS[i])
        c.label(x + 30, y + 44, f"{sysn} · {kind}", fill=fruit(SYS[i], text=True))
        e = put(c, x + 30, y + 94, ask, "sans", 40, width=w - 60, lh=1.3)
        c.text(x + 30, e + 12, f"{ans} · ", role="display", px=42)
        off = c.d.textlength(f"{ans} · ", font=font("display", 42)) / K
        c.text(x + 30 + off, e + 12, t, role="display", px=42, fill=fruit(SYS[i], text=True))
        e += 12 + 42 * 1.3
        need(c, sysn, e, y + h - 6)
        if i < 2:
            c.arrow([(540, y + h + 3), (540, y + h + gap - 3)], head=12)
        y += h + gap
    c.source("Source: the post. 20 ms measured on 51 records; about 1 s per question; LLM time is typical.")
    c.save(OUT / "ladder.mobile.jpg")


def flow(path):
    c = C("tall")
    top = c.title(FLOW["title"], accent=FLOW["accent"]) + 30
    c.box(110, top, 1380, 150, fill=rgb("ground"))
    put(c, 140, top + 20, FLOW["claim"][0], "mono", 44, width=1320)
    put(c, 140, top + 80, FLOW["claim"][1], "mono", 44, fill=rgb("muted"), width=1320)
    c.arrow([(800, top + 154), (800, top + 186)], head=14)
    h, gap = 244, 28
    y0 = top + 190
    for i, (head, ask, stop) in enumerate(FLOW["steps"]):
        y = y0 + i * (h + gap)
        c.box(110, y, 1380, h, stripe=SYS[i])
        c.label(140, y + 44, head, fill=fruit(SYS[i], text=True))
        e = put(c, 140, y + 88, ask, "display", 52, width=1320, lh=1.2)
        e = put(c, 140, e + 6, stop, "sans", 48, fill=rgb("muted"), width=1320)
        need(c, head, e, y + h - 10)
        if i < 2:
            c.arrow([(800, y + h + 4), (800, y + h + gap - 4)], head=14)
    c.source(FLOW["source"])
    c.save(OUT / "flow.jpg")


def flow_mobile(path):
    c = C("phone")
    top = c.title(FLOW["title"], accent=FLOW["accent"], px=72) + 24
    c.box(60, top, 960, 178, fill=rgb("ground"))
    e = put(c, 80, top + 16, FLOW["claim"][0], "mono", 36, width=930, lh=1.25)
    e = put(c, 80, e + 6, FLOW["claim"][1], "mono", 36, fill=rgb("muted"), width=930, lh=1.25)
    need(c, "claim", e, top + 172)
    y0 = top + 178 + 26
    c.arrow([(540, top + 182), (540, y0 - 3)], head=12)
    h, gap = 272, 16
    for i, (head, ask, stop) in enumerate(FLOW["steps"]):
        y = y0 + i * (h + gap)
        c.box(60, y, 960, h, stripe=SYS[i])
        c.label(90, y + 42, head, fill=fruit(SYS[i], text=True))
        e = put(c, 90, y + 86, ask, "display", 42, width=900, lh=1.2)
        e = put(c, 90, e + 6, stop, "sans", 40, fill=rgb("muted"), width=900, lh=1.25)
        need(c, head, e, y + h - 8)
        if i < 2:
            c.arrow([(540, y + h + 3), (540, y + h + gap - 3)], head=12)
    c.source(FLOW["source"])
    c.save(OUT / "flow.mobile.jpg")


def planes(path):
    c = C("tall")
    top = c.title(PLANES["title"], accent=PLANES["accent"]) + 30
    x, w = 110, 1380
    gh, gname, gbody = PLANES["gov"]
    c.card(x, top, w, 375, gname, [gbody], heading=gh, fruit_name="orange")
    c.arrow([(800, top + 379), (800, top + 410)])
    ch, cname, cbody = PLANES["ctl"]
    y = top + 414
    c.card(x, y, w, 430, cname, [cbody], heading=ch, fruit_name="blue")
    c.label(x + 30, y + 304, "Checks it runs")
    cx = x + 30
    for chip, fr in zip(PLANES["chips"], SYS):
        c.box(cx, y + 356, 270, 56, radius=12, stripe=None)
        c.d.ellipse([(cx + 16) * K, (y + 372) * K, (cx + 40) * K, (y + 396) * K], fill=fruit(fr), outline=rgb("ink"), width=2 * K)
        c.d.text(((cx + 52) * K, (y + 364) * K), chip, font=font("mono", 33), fill=rgb("ink"))
        cx += 290
    e = put(c, x, y + 458, PLANES["note"], "sans", 48, fill=rgb("muted"), width=w)
    c.source(PLANES["source"])
    c.save(OUT / "planes.jpg")


def planes_mobile(path):
    c = C("phone")
    top = c.title(PLANES["title"], accent=PLANES["accent"], px=72) + 14
    gh, gname, gbody = PLANES["gov"]
    c.card(60, top, 960, 398, gname, [gbody], heading=gh, fruit_name="orange")
    c.arrow([(540, top + 402), (540, top + 422)], head=10)
    ch, cname, cbody = PLANES["ctl"]
    y = top + 426
    c.card(60, y, 960, 410, cname, [cbody], heading=ch, fruit_name="blue")
    cx = 90
    for chip, fr in zip(PLANES["chips"], SYS):
        c.box(cx, y + 336, 280, 56, radius=12)
        c.d.ellipse([(cx + 14) * K, (y + 352) * K, (cx + 36) * K, (y + 374) * K], fill=fruit(fr), outline=rgb("ink"), width=2 * K)
        c.d.text(((cx + 46) * K, (y + 344) * K), chip, font=font("mono", 33), fill=rgb("ink"))
        cx += 300
    put(c, 60, y + 430, PLANES["note"], "sans", 40, fill=rgb("muted"), width=960, lh=1.3)
    c.source(PLANES["source"])
    c.save(OUT / "planes.mobile.jpg")


def numbers(path):
    c = C("tall")
    top = c.title(NUMBERS["title"], accent=NUMBERS["accent"]) + 30
    w, h, gap = 665, 400, 50
    for i, (big, what, fr) in enumerate(NUMBERS["stats"]):
        x = 110 + (i % 2) * (w + gap)
        y = top + (i // 2) * (h + gap)
        c.box(x, y, w, h, stripe=fr)
        put(c, x + 30, y + 52, big, "display", 96, fill=fruit(fr, text=True))
        e = put(c, x + 30, y + 180, what, "sans", 48, fill=rgb("muted"), width=w - 60)
        need(c, big, e, y + h - 10)
    c.source(NUMBERS["source"])
    c.save(OUT / "numbers.jpg")


def numbers_mobile(path):
    c = C("phone")
    top = c.title(NUMBERS["title"], accent=NUMBERS["accent"], px=72) + 30
    y = top
    for big, what, fr in NUMBERS["stats"]:
        h = 178 if len(what) < 40 else 224
        c.box(60, y, 960, h, stripe=fr)
        put(c, 90, y + 34, big, "display", 64, fill=fruit(fr, text=True))
        e = put(c, 90, y + 108, what, "sans", 40, fill=rgb("muted"), width=900, lh=1.25)
        need(c, big, e, y + h - 6)
        y += h + 16
    c.source(NUMBERS["source"])
    c.save(OUT / "numbers.mobile.jpg")


def three(path):
    c = C("tall")
    top = c.title(THREE["title"], accent=THREE["accent"]) + 24
    w, gap, h = 420, 60, 800
    for i, (sysn, kind, ask, ans, t) in enumerate(THREE["steps"]):
        x = 110 + i * (w + gap)
        c.box(x, top, w, h, stripe=SYS[i])
        c.label(x + 30, top + 46, sysn, fill=fruit(SYS[i], text=True))
        e = put(c, x + 30, top + 96, kind, "display", 52, width=w - 60, lh=1.2)
        c.d.line([(x + 30) * K, (e + 12) * K, (x + w - 30) * K, (e + 12) * K], fill=rgb("rule"), width=3 * K)
        c.label(x + 30, e + 30, "Asks")
        e = put(c, x + 30, e + 72, ask, "sans", 48, width=w - 60, lh=1.2)
        c.label(x + 30, top + 500, "Gives")
        e2 = put(c, x + 30, top + 545, ans, "display", 48, width=w - 60, lh=1.15)
        c.label(x + 30, top + 680, "Takes")
        put(c, x + 30, top + 725, t, "display", 52, fill=fruit(SYS[i], text=True), width=w - 60, lh=1.2)
        need(c, ask, e, top + 490)
        need(c, ans, e2, top + 672)
        if i < 2:
            c.arrow([(x + w + 6, top + h / 2), (x + w + gap - 6, top + h / 2)], head=14)
    put(c, 110, top + h + 36, THREE["handoff"], "sans", 48, width=1380, lh=1.2)
    c.source(THREE["source"])
    c.save(OUT / "three.jpg")


def three_mobile(path):
    c = C("phone")
    top = c.title(THREE["title"], accent=THREE["accent"], px=72) + 26
    x, w, gap = 60, 960, 24
    y = top
    for i, (sysn, kind, ask, ans, t) in enumerate(THREE["steps"]):
        h = 302 if i == 0 else 246
        c.box(x, y, w, h, stripe=SYS[i])
        c.label(x + 30, y + 44, f"{sysn} · {kind}", fill=fruit(SYS[i], text=True))
        e = put(c, x + 30, y + 96, ask, "sans", 40, width=w - 60, lh=1.3)
        c.text(x + 30, e + 10, ans, role="display", px=46)
        off = c.d.textlength(ans, font=font("display", 46)) / K + 36
        c.text(x + 30 + off, e + 10, t, role="display", px=46, fill=fruit(SYS[i], text=True))
        need(c, ask, e + 56, y + h - 8)
        if i < 2:
            c.arrow([(540, y + h + 3), (540, y + h + gap - 3)], head=12)
        y += h + gap
    put(c, 60, y + 6, THREE["handoff"], "sans", 40, width=960, lh=1.3)
    c.source(THREE["source"])
    c.save(OUT / "three.mobile.jpg")


ALL = [three, three_mobile, ladder, ladder_mobile, flow, flow_mobile, planes, planes_mobile, numbers, numbers_mobile]

if __name__ == "__main__":
    for fn in (ALL if sys.argv[1] == "all" else [globals()[sys.argv[1]]]):
        fn(None)
