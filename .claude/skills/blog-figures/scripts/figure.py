"""A small Pillow canvas for blog figures.

    from figure import C
    c = C("wide")                      # or "tall" (1600x1400) or "phone" (1080x1350)
    c.title("Builds finish in", accent="half the time")
    c.card(110, 300, 600, 300, "Reviewer", ["Reads the change", "Approves or asks for more"])
    c.arrow([(710, 450), (890, 450)])
    c.source("Source: build log, 3 March")  # only on a figure of real data
    c.save("out.jpg")

Colours and fonts come from theme.json next to this file (copy theme.example.json).
Everything is drawn at 2x and scaled down on save.
"""

import json
import os
import random
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
THEME_PATH = HERE / "theme.json"
if not THEME_PATH.exists():
    THEME_PATH = HERE / "theme.example.json"
T = json.loads(THEME_PATH.read_text())
K = 2  # supersampling factor
BAND = 16  # height of a card's fruit band; card() moves its content down by the same amount

SIZES = {"wide": (1600, 1000), "tall": (1600, 1400), "phone": (1080, 1350)}
# Minimum text sizes at publish size, so a figure stays readable on a 390px phone.
MIN_PX = {
    "wide": {"title": 68, "body": 48, "mono": 33},
    "tall": {"title": 68, "body": 48, "mono": 33},
    "phone": {"title": 72, "body": 40, "mono": 33},
}
DEFAULT_PX = {
    "wide": {"title": 76, "body": 48, "mono": 33},
    "tall": {"title": 76, "body": 48, "mono": 33},
    "phone": {"title": 84, "body": 42, "mono": 33},
}


# Layout rules for text, in publish pixels: any two lines stacked one above the other keep LINE_GAP
# of clear ink between them, and the source line keeps SOURCE_GAP below everything above it, so it
# reads as a caption and not as the last line of the figure's own text.
LINE_GAP = 4
SOURCE_GAP = 24
# With FIGURE_DRY_RUN set, save() records each canvas here instead of writing a file (scripts/check_figures.py).
DRY_RUN = []


class _Draw(ImageDraw.ImageDraw):
    """ImageDraw that remembers every string it draws, so its layout can be checked."""

    def __init__(self, im):
        super().__init__(im)
        self.boxes = []
        self.role = None

    def text(self, xy, text, *args, **kwargs):
        if str(text).strip():
            fnt = kwargs.get("font") or (args[1] if len(args) > 1 else None)
            anchor = kwargs.get("anchor")
            l, t, r, b = self.textbbox(xy, text, font=fnt, anchor=anchor)
            x0, x1 = l, r
            if not anchor or anchor[0] == "l":
                x0, x1 = xy[0], xy[0] + self.textlength(text, font=fnt)
            self.boxes.append({"ink": (l / K, t / K, r / K, b / K), "run": (x0 / K, x1 / K),
                               "role": self.role, "text": str(text)})
        return super().text(xy, text, *args, **kwargs)


def layout_problems(boxes, w, h):
    """Text that leaves the canvas or collides with other text, as readable sentences.

    Beside each other on one line, two runs of text must not overlap: a line may be drawn in several
    runs (a bold word, then a coloured one) as long as each starts where the last ended. Above or
    below each other, they keep LINE_GAP, or SOURCE_GAP from the source line.
    """
    out = []
    for x in boxes:
        l, t, r, b = x["ink"]
        if l < 0 or t < 0 or r > w or b > h:
            out.append(f"'{x['text']}' leaves the {w}x{h} canvas at ({l:.0f}, {t:.0f}, {r:.0f}, {b:.0f})")
    for i, p in enumerate(boxes):
        for q in boxes[i + 1:]:
            (l1, t1, r1, b1), (l2, t2, r2, b2) = p["ink"], q["ink"]
            gap = max(t2 - b1, t1 - b2)
            if gap < 0:
                if max(q["run"][0] - p["run"][1], p["run"][0] - q["run"][1]) < -1:
                    out.append(f"'{p['text']}' overlaps '{q['text']}'")
                continue
            if max(l2 - r1, l1 - r2) >= 0:
                continue
            need = SOURCE_GAP if (p["role"] == "source") != (q["role"] == "source") else LINE_GAP
            if gap < need:
                out.append(f"'{p['text']}' is {gap:.0f}px above or below '{q['text']}', under the {need}px it needs")
    return out


def rgb(key):
    return tuple(T[key])


def fruit(name, text=False):
    """A brand fruit colour from the theme: its mark (stripes, fills, bars) or, with text=True, its darker variant safe for text."""
    f = T.get("fruit", {}).get(name)
    if not f:
        return rgb("accent")
    return tuple(f["text" if text else "mark"])


def font(role, px):
    path = (THEME_PATH.parent / T["fonts_dir"]) / T["fonts"][role]
    try:
        return ImageFont.truetype(str(path), int(px * K))
    except OSError:
        sys.stderr.write(f"figure: font {path} not found, using the default font\n")
        return ImageFont.load_default(int(px * K))


class C:
    def __init__(self, shape="wide", ground=None):
        self.shape = shape
        self.w, self.h = SIZES[shape]
        self.px = DEFAULT_PX[shape]
        self.img = Image.new("RGB", (self.w * K, self.h * K), ground or rgb("ground"))
        self._grain()
        self.d = _Draw(self.img)
        self.margin = 110 if shape != "phone" else 60

    # -- internals -------------------------------------------------------------------------
    def _grain(self):
        amount = T.get("grain", 0)
        if not amount:
            return
        rnd = random.Random(7)
        px = self.img.load()
        for _ in range(self.w * self.h // 3):
            x, y = rnd.randrange(self.w * K), rnd.randrange(self.h * K)
            r, g, b = px[x, y]
            v = rnd.randint(-amount, amount)
            px[x, y] = (max(0, min(255, r + v)), max(0, min(255, g + v)), max(0, min(255, b + v)))

    def _check(self, role, px):
        if px < MIN_PX[self.shape][role]:
            sys.stderr.write(f"figure: {role} text at {px}px is below {MIN_PX[self.shape][role]}px for a {self.shape} figure\n")

    def wrap(self, text, fnt, width):
        words, lines, line = text.split(), [], ""
        for word in words:
            trial = (line + " " + word).strip()
            if self.d.textlength(trial, font=fnt) <= width * K:
                line = trial
            else:
                if line:
                    lines.append(line)
                line = word
        if line:
            lines.append(line)
        return lines

    # -- helpers ---------------------------------------------------------------------------
    def text(self, x, y, s, role="sans", px=None, fill=None):
        px = px or self.px["body"]
        self._check("mono" if role == "mono" else "body", px)
        self.d.text((x * K, y * K), s, font=font(role, px), fill=fill or rgb("ink"))

    def title(self, text, accent=None, y=None, px=None):
        """A claim title; the accent words are italic in the accent colour. Wraps to the canvas."""
        px = px or self.px["title"]
        self._check("title", px)
        y = y if y is not None else (90 if self.shape != "phone" else 80)
        f, fi = font("display", px), font("display_italic", px)
        parts = [(w, False) for w in text.split()] + ([(w, True) for w in accent.split()] if accent else [])
        x, line_h, maxw = self.margin, px * 1.15, self.w - 2 * self.margin
        for word, is_accent in parts:
            fnt = fi if is_accent else f
            ww = self.d.textlength(word + " ", font=fnt) / K
            if x + ww > self.margin + maxw and x > self.margin:
                x, y = self.margin, y + line_h
            self.d.text((x * K, y * K), word, font=fnt, fill=rgb("accent") if is_accent else rgb("ink"))
            x += ww
        return y + line_h

    def label(self, x, y, text, px=None, fill=None):
        """Small uppercase mono label for sections, axes and card headings."""
        self.text(x, y, text.upper(), role="mono", px=px or self.px["mono"], fill=fill or rgb("muted"))

    def box(self, x, y, w, h, fill=None, outline=None, width=3, radius=22, stripe=None):
        """A rounded box; stripe names a fruit colour drawn as a band along its top edge."""
        rect = [x * K, y * K, (x + w) * K, (y + h) * K]
        self.d.rounded_rectangle(rect, radius=radius * K, fill=fill or rgb("box"))
        if stripe:
            self.d.rounded_rectangle([x * K, y * K, (x + w) * K, (y + BAND + radius) * K], radius=radius * K, fill=fruit(stripe))
            self.d.rectangle([x * K, (y + BAND) * K, (x + w) * K, (y + BAND + radius + 2) * K], fill=fill or rgb("box"))
            self.d.line([x * K, (y + BAND) * K, (x + w) * K, (y + BAND) * K], fill=outline or rgb("ink"), width=width * K)
        self.d.rounded_rectangle(rect, radius=radius * K, outline=outline or rgb("ink"), width=width * K)

    def card(self, x, y, w, h, name, rows=(), heading=None, accent=False, fruit_name=None):
        """A named object: optional mono heading, a display-face name, then wrapped sans rows.

        fruit_name gives the card a band of that fruit colour and its heading in the matching text
        colour: use it to say what kind of thing the card is, the same colour for the same meaning.
        accent=True outlines the card in ink at a heavier weight, for the one card the figure is about.
        """
        self.box(x, y, w, h, outline=rgb("ink"), width=5 if accent else 3, stripe=fruit_name)
        cy = y + 28 + (BAND if fruit_name else 0)
        if heading:
            self.label(x + 30, cy, heading, fill=fruit(fruit_name, text=True) if fruit_name else rgb("muted"))
            cy += self.px["mono"] + 14
        name_px = max(self.px["body"] + 8, 52 if self.shape != "phone" else 46)
        self.d.text(((x + 30) * K, cy * K), name, font=font("display", name_px), fill=rgb("ink"))
        cy += name_px * 1.25
        body = font("sans", self.px["body"])
        for row in rows:
            for line in self.wrap(row, body, w - 60):
                self.d.text(((x + 30) * K, cy * K), line, font=body, fill=rgb("muted"))
                cy += self.px["body"] * 1.3
        if cy > y + h:
            sys.stderr.write(f"figure: card '{name}' text overflows its box by {cy - (y + h):.0f}px\n")

    def arrow(self, points, width=4, head=16, fill=None):
        fill = fill or rgb("ink")
        pts = [(px * K, py * K) for px, py in points]
        self.d.line(pts, fill=fill, width=width * K)
        (x1, y1), (x2, y2) = pts[-2], pts[-1]
        dx, dy = x2 - x1, y2 - y1
        n = max((dx * dx + dy * dy) ** 0.5, 1)
        ux, uy = dx / n, dy / n
        h = head * K
        self.d.polygon([(x2, y2), (x2 - ux * h - uy * h * 0.6, y2 - uy * h + ux * h * 0.6), (x2 - ux * h + uy * h * 0.6, y2 - uy * h - ux * h * 0.6)], fill=fill)

    def source(self, text):
        """The mono source line at the foot of a figure of real data. Diagrams carry none."""
        if not text or text.strip().lower().startswith("illustrative"):
            return
        f = font("mono", self.px["mono"])
        lines = self.wrap(text.upper(), f, self.w - 2 * self.margin)
        y = self.h - 60 - len(lines) * self.px["mono"] * 1.4
        self.d.role = "source"
        for line in lines:
            self.d.text((self.margin * K, y * K), line, font=f, fill=rgb("muted"))
            y += self.px["mono"] * 1.4
        self.d.role = None

    def save(self, path, quality=85):
        problems = layout_problems(self.d.boxes, self.w, self.h)
        if os.environ.get("FIGURE_DRY_RUN"):
            DRY_RUN.append((Path(path), problems))
            return Path(path)
        for p in problems:
            sys.stderr.write(f"figure: {Path(path).name}: {p}\n")
        out = self.img.resize((self.w, self.h), Image.LANCZOS)
        path = Path(path)
        if path.suffix.lower() in (".jpg", ".jpeg"):
            out.save(path, "JPEG", quality=quality, optimize=True, progressive=True)
        else:
            out.save(path, optimize=True)
        size = path.stat().st_size
        if size > 500_000:
            sys.stderr.write(f"figure: {path.name} is {size // 1024} KB, over the 500 KB budget\n")
        return path
