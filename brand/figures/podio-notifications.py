"""Figure for blog/podio-notifications/.

    python3 -I brand/figures/podio-notifications.py        # redraws both images

A diagram, so it carries no source line. Content lives in the constants so the wide and phone
versions cannot drift.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / ".claude" / "skills" / "blog-figures" / "scripts"))

from figure import BAND, C, K, font, fruit, rgb  # noqa: E402

OUT = ROOT / "blog" / "podio-notifications"

# Colour by meaning: blue is a tool at work, yellow is the orchestrator checking, orange is a
# person, green is routine and fast.
PATHS = {
    "title": "A tool needs",
    "accent": "no agent",
    "item": "A new item",
    "tool": [
        ("TOOL", "podio's page", ["Runs your program"], "blue"),
        (None, "You", ["About two minutes after the item"], "orange"),
    ],
    "tag": "No agent",
    "skill": [
        ("SKILL", "Orchestrator", ["Next checks"], "yellow"),
        (None, "Your skill", ["It follows the skill"], "yellow"),
        (None, "You", ["When the orchestrator next checks"], "orange"),
    ],
}


def card_h(c, w, heading, name, rows, band=True):
    name_px = max(c.px["body"] + 8, 52 if c.shape != "phone" else 46)
    body = font("sans", c.px["body"])
    lines = sum(len(c.wrap(r, body, w - 60)) for r in rows)
    return 28 + (BAND if band else 0) + (c.px["mono"] + 14 if heading else 0) + name_px * 1.25 + lines * c.px["body"] * 1.3 + 24


def paths(path, shape):
    c = C(shape)
    wide = shape != "phone"
    m = c.margin
    gap = 60 if wide else 30
    colw = (c.w - 2 * m - gap) / 2
    xs = [m, m + colw + gap]
    y = c.title(PATHS["title"], accent=PATHS["accent"], px=None if wide else 72) + (36 if wide else 26)

    item_h = card_h(c, c.w - 2 * m, None, PATHS["item"], [], band=False)
    c.card(m, y, c.w - 2 * m, item_h, PATHS["item"])
    y += item_h
    stem = 56 if wide else 40
    for x in xs:
        c.arrow([(x + colw / 2, y + 4), (x + colw / 2, y + stem)], head=14)
    y += stem + 8

    link = 52 if wide else 40
    cols = [PATHS["tool"], PATHS["skill"]]
    heights = [[card_h(c, colw, *card[:3]) + (84 if card[1] == "podio's page" else 0) for card in col] for col in cols]
    last = max(heights[0][-1], heights[1][-1])
    for col, hs in zip(cols, heights):
        hs[-1] = last
    skill_ys = [y]
    for h in heights[1][:-1]:
        skill_ys.append(skill_ys[-1] + h + link)
    tool_ys = [y, skill_ys[-1]]

    for col, hs, ys, x in zip(cols, heights, [tool_ys, skill_ys], xs):
        for i, ((heading, name, rows, colour), h) in enumerate(zip(col, hs)):
            c.card(x, ys[i], colw, h, name, rows, heading=heading, fruit_name=colour)
            if i:
                c.arrow([(x + colw / 2, ys[i - 1] + hs[i - 1] + 4), (x + colw / 2, ys[i] - 2)], head=14)

    tag, tpx = PATHS["tag"].upper(), c.px["mono"]
    tw = c.d.textlength(tag, font=font("mono", tpx)) / K
    px0, py0 = xs[0] + 30, tool_ys[0] + heights[0][0] - 28 - tpx - 22
    c.d.rounded_rectangle([px0 * K, py0 * K, (px0 + tw + 36) * K, (py0 + tpx + 22) * K], radius=12 * K, fill=fruit("green"), outline=rgb("ink"), width=3 * K)
    c.d.text(((px0 + 18) * K, (py0 + 9) * K), tag, font=font("mono", tpx), fill=rgb("ink"))
    c.save(path)


def build():
    OUT.mkdir(parents=True, exist_ok=True)
    paths(OUT / "paths.jpg", "tall")
    paths(OUT / "paths.mobile.jpg", "phone")


if __name__ == "__main__":
    build()
