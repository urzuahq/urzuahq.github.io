"""Figure for blog/agent-github-identity/.

    python3 -I brand/figures/agent-github-identity.py        # redraws both images

A diagram, so it carries no source line. Content lives in the constants so the wide and phone
versions cannot drift. Colour by meaning: blue is a tool acting, green is routine, orange needs a
person, yellow is checked.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / ".claude" / "skills" / "blog-figures" / "scripts"))

from figure import C, K, BAND, font, rgb  # noqa: E402

OUT = ROOT / "blog" / "agent-github-identity"

FIG = {
    "title": "Two names:",
    "accent": "the App and you",
    "lanes": [
        ("An agent", [
            ("Its own App", None, "blue"),
            ("One-hour token", None, "green"),
            ("Opens the pull request", "Recorded as the App", "green"),
        ]),
        ("You", [
            ("Your passkey", None, "orange"),
            ("Your own GitHub token", None, "orange"),
            ("Merges the exact commit shown", "Recorded as you", "yellow"),
        ]),
    ],
}


def lines_for(c, w, name, note):
    name_px = 48 if c.shape != "phone" else 44
    nl = c.wrap(name, font("display", name_px), w - 60)
    ml = c.wrap(note, font("sans", c.px["body"]), w - 60) if note else []
    return name_px, nl, ml


def need(c, w, name, note):
    name_px, nl, ml = lines_for(c, w, name, note)
    return BAND + 26 + len(nl) * name_px * 1.25 + (8 + len(ml) * c.px["body"] * 1.3 if ml else 0) + 30


def step(c, x, y, w, h, name, note, colour):
    name_px, nl, ml = lines_for(c, w, name, note)
    c.box(x, y, w, h, outline=rgb("ink"), width=3, stripe=colour)
    cy = y + BAND + 26
    f = font("display", name_px)
    for line in nl:
        c.d.text(((x + 30) * K, cy * K), line, font=f, fill=rgb("ink"))
        cy += name_px * 1.25
    fb = font("sans", c.px["body"])
    for line in ml:
        c.d.text(((x + 30) * K, (cy + 8) * K), line, font=fb, fill=rgb("muted"))
        cy += c.px["body"] * 1.3


def draw(path, shape):
    c = C(shape)
    wide = shape != "phone"
    if wide:
        top = c.title(FIG["title"], accent=FIG["accent"]) + 50
        x0, total, gap = 60, 1480, 80
        w = (total - 2 * gap) / 3
        y = top
        for lane, steps in FIG["lanes"]:
            h = max(340, *(need(c, w, n, t) for n, t, _ in steps))
            c.label(x0, y, lane, px=c.px["mono"] + 7, fill=rgb("ink"))
            y += c.px["mono"] + 40
            for i, (name, note, colour) in enumerate(steps):
                x = x0 + i * (w + gap)
                step(c, x, y, w, h, name, note, colour)
                if i < 2:
                    c.arrow([(x + w + 12, y + h / 2), (x + w + gap - 12, y + h / 2)], head=16)
            y += h + 110
    else:
        top = c.title(FIG["title"], y=80)
        top = c.title("", accent=FIG["accent"], y=top - c.px["title"] * 0.15 - 0) + 36
        x0, gap = 50, 60
        w = (1080 - 2 * x0 - gap) / 2
        hs = [max(270, *(need(c, w, lane_steps[i][0], lane_steps[i][1]) for _, lane_steps in FIG["lanes"])) for i in range(3)]
        for col, (lane, steps) in enumerate(FIG["lanes"]):
            x = x0 + col * (w + gap)
            y = top
            c.label(x, y, lane, px=c.px["mono"] + 4, fill=rgb("ink"))
            y += c.px["mono"] + 30
            for i, (name, note, colour) in enumerate(steps):
                step(c, x, y, w, hs[i], name, note, colour)
                if i < 2:
                    c.arrow([(x + w / 2, y + hs[i] + 6), (x + w / 2, y + hs[i] + 50)], head=14)
                y += hs[i] + 56
    c.save(path)


def build():
    OUT.mkdir(parents=True, exist_ok=True)
    draw(OUT / "identity.jpg", "tall")
    draw(OUT / "identity.mobile.jpg", "phone")


if __name__ == "__main__":
    build()
