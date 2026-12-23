"""Figures for blog/podio-code-mode/.

    python3 -I brand/figures/podio-code-mode.py        # redraws every image

Figure 2 is real data: the eight runs of podio's repeat code-mode trial of 23 Dec 2026
(docs/research/code-mode-trial.md in urzuahq/podio at 30c31c0). The other two are diagrams, so they
carry no source line. Content lives in the constants so the wide and phone versions cannot drift.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / ".claude" / "skills" / "blog-figures" / "scripts"))

from figure import C, K, fruit, rgb  # noqa: E402

OUT = ROOT / "blog" / "podio-code-mode"

# Colour by meaning: blue is a tool at work, green is routine and fast, red is a failure.
CHECK = {
    "title": "Forty replies, or",
    "accent": "three lines",
    "left": ("One call at a time", "40 replies, all stay in context"),
    "program": ("One program", "Makes 40 calls and compares them"),
    "back": ("Back to the agent", "3 lines: what needs attention"),
}

# Seconds, each run shown. Code mode is blue; the shell is grey.
RUNS = {
    "title": "Eight runs:",
    "accent": "faster over the network",
    "scale": "Seconds, same scale in both panels",
    "panels": [
        ("Local files", [("Code mode", "blue", [11.7, 11.0]), ("Shell", "grey", [9.0, 80.3])]),
        ("Network: 33 GitHub calls", [("Code mode", "blue", [20.5, 16.3]), ("Shell", "grey", [61.8, 41.8])]),
    ],
    "source": "Source: podio code-mode trial, 23 Dec 2026. Two runs each way, one model, one machine",
}

RETRY = {
    "title": "Retry makes",
    "accent": "one call, not ten",
    "failed": 7,
    "first": ("First run", "9 worked", "1 failed"),
    "again": ("Retry: the same program runs again", "9 answered from the record", "1 made again"),
}


def tile(c, x, y, s, name, text=None, white=False):
    c.d.rounded_rectangle([x * K, y * K, (x + s) * K, (y + s) * K], radius=10 * K, fill=fruit(name), outline=rgb("ink"), width=3 * K)
    if text:
        c.d.text(((x + s / 2) * K, (y + s / 2) * K), text, font=_font("display", c.px["body"]), fill=(255, 255, 255) if white else rgb("ink"), anchor="mm")


def _font(role, px):
    from figure import font
    return font(role, px)


def grid(c, x, y, cols, rows, s, gap, name):
    for r in range(rows):
        for q in range(cols):
            tile(c, x + q * (s + gap), y + r * (s + gap), s, name)
    return y + rows * (s + gap) - gap


def lane_label(c, x, y, text):
    c.label(x, y, text, px=c.px["mono"], fill=rgb("ink"))
    return y + c.px["mono"] + 18


def inner_box(c, x, y, w, name, rows, fruit_name, tiles):
    """A box: display name, a grid of 40 tiles (cols, size, gap, colour) and muted caption rows."""
    cols, s, gap, colour, nrows = tiles
    name_px = max(c.px["body"] + 8, 52 if c.shape != "phone" else 46)
    top = y + 28 + (16 if fruit_name else 0)
    gy = top + name_px * 1.25 + 14
    gend = gy + nrows * (s + gap) - gap
    body = _font("sans", c.px["body"])
    lines = [ln for r in rows for ln in c.wrap(r, body, w - 60)]
    h = (gend + 26 + len(lines) * c.px["body"] * 1.3 + 24) - y
    c.box(x, y, w, h, outline=rgb("ink"), width=3, stripe=fruit_name)
    c.d.text(((x + 30) * K, top * K), name, font=_font("display", name_px), fill=rgb("ink"))
    grid(c, x + 30, gy, cols, nrows, s, gap, colour)
    ty = gend + 26
    for ln in lines:
        c.d.text(((x + 30) * K, ty * K), ln, font=body, fill=rgb("muted"))
        ty += c.px["body"] * 1.3
    return h


def check_forty(path, shape):
    c = C(shape)
    wide = shape != "phone"
    x, w = (110, 1380) if wide else (60, 960)
    s, gap, cols = (60, 6, 20) if wide else (36, 9, 20)
    top = c.title(CHECK["title"], accent=CHECK["accent"]) + (44 if wide else 26)
    h0 = inner_box(c, x, top, w, CHECK["left"][0], [CHECK["left"][1]], None, (cols, s, gap, "blue", 2))
    y = top + h0 + (30 if wide else 22)
    h1 = inner_box(c, x, y, w, CHECK["program"][0], [CHECK["program"][1]], "blue", (cols, s, gap, "blue", 2))
    c.arrow([(x + w / 2, y + h1 + 4), (x + w / 2, y + h1 + (46 if wide else 36))], head=14)
    inner_box(c, x, y + h1 + (50 if wide else 40), w, CHECK["back"][0], [CHECK["back"][1]], "green", (3, s, gap, "green", 1))
    c.save(path)


def runs(path, shape):
    c = C(shape)
    wide = shape != "phone"
    top = c.title(RUNS["title"], accent=RUNS["accent"]) + 20
    x0 = c.margin
    right = c.w - c.margin
    c.label(x0, top, RUNS["scale"], px=c.px["mono"])
    y = top + c.px["mono"] + 40
    body = c.px["body"]
    lab_w = 340 if wide else 316
    val_w = 190 if wide else 170
    scale = (right - x0 - lab_w - val_w) / 85.0
    bar_h = 62 if wide else 54
    row = bar_h + (26 if wide else 30)
    for panel, groups in RUNS["panels"]:
        c.label(x0, y, panel, px=c.px["mono"], fill=rgb("ink"))
        y += c.px["mono"] + 20
        for gname, colour, vals in groups:
            fill = rgb("muted") if colour == "grey" else fruit(colour)
            for i, v in enumerate(vals):
                ty = y + (bar_h - body) / 2 - 6
                c.text(x0, ty, f"{gname} {i + 1}", px=body, fill=rgb("ink"))
                bx, bw = x0 + lab_w, v * scale
                c.d.rectangle([bx * K, y * K, (bx + bw) * K, (y + bar_h) * K], fill=fill, outline=rgb("ink"), width=3 * K)
                c.text(bx + bw + 18, ty, f"{v:.1f} s", px=body)
                y += row
        y += 44 if wide else 36
    c.source(RUNS["source"])
    c.save(path)


def retry(path, shape):
    c = C(shape)
    wide = shape != "phone"
    top = c.title(RETRY["title"], accent=RETRY["accent"], px=68 if wide else 72) + (56 if wide else 26)
    if wide:
        per, s, hgap, vgap = 10, 126, 13, 13
    else:
        per, s, hgap, vgap = 5, 140, 65, 12
    span = per * s + (per - 1) * hgap
    x0 = (c.w - span) / 2
    n, bad, px = 10, RETRY["failed"], c.px["body"]

    def lane(y, label, kind):
        c.label(x0, y, label.upper(), px=c.px["mono"], fill=rgb("ink"))
        y += c.px["mono"] + 18
        for i in range(n):
            r, q = divmod(i, per)
            colour = kind if i + 1 == bad else "green"
            tile(c, x0 + q * (s + hgap), y + r * (s + vgap), s, colour, str(i + 1), white=(colour == "blue"))
        return y + ((n + per - 1) // per) * (s + vgap) - vgap + 22

    def legend(y, items):
        x = x0
        for text, colour in items:
            w = c.d.textlength(text, font=_font("sans", px)) / K + 46 + 44
            if x + w > x0 + span + 1 and x > x0:
                x, y = x0, y + px * 1.45
            c.d.rectangle([x * K, (y + 12) * K, (x + 30) * K, (y + 42) * K], fill=fruit(colour), outline=rgb("ink"), width=3 * K)
            c.text(x + 46, y, text, px=px)
            x += w
        return y + px * 1.45 + 6

    first, again = RETRY["first"], RETRY["again"]
    y = lane(top, first[0], "red")
    y = legend(y, [(first[1], "green"), (first[2], "red")]) + (24 if wide else 4)
    c.arrow([(c.w / 2, y), (c.w / 2, y + (50 if wide else 36))], head=14)
    y = lane(y + (70 if wide else 52), again[0], "blue")
    legend(y, [(again[1], "green"), (again[2], "blue")])
    c.save(path)


def build():
    OUT.mkdir(parents=True, exist_ok=True)
    check_forty(OUT / "forty.jpg", "tall")
    check_forty(OUT / "forty.mobile.jpg", "phone")
    runs(OUT / "runs.jpg", "tall")
    runs(OUT / "runs.mobile.jpg", "phone")
    retry(OUT / "retry.jpg", "wide")
    retry(OUT / "retry.mobile.jpg", "phone")


if __name__ == "__main__":
    build()
