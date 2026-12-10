"""Figures for blog/urzua-0-4-20/. Run from anywhere: python -I brand/figures/urzua-0-4-20.py"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / ".claude" / "skills" / "blog-figures" / "scripts"))

from figure import C  # noqa: E402

OUT = ROOT / "blog" / "urzua-0-4-20"

FOLDERS = {
    "title": "Many folders,",
    "accent": "one numbering",
    "folders": [
        ("docs/adr/2025", "ADR-1", ["Use one id space"]),
        ("docs/adr/2026", "ADR-2", ["Second record"]),
    ],
    "next": ("recursive: true", "Next record", ["One more than the highest number in any folder", "No folder counts from 1"]),
    "source": "Source: the urzua new example in this post, run on the v0.4.20 binary",
}

FORMAT = {
    "title": "A malformed value",
    "accent": "fails CI",
    "steps": [
        ("Declared in config", "field_formats.name", ["pattern: ^[a-z0-9]+(-[a-z0-9]+)*$", "max_length: 64"]),
        ("In the pull request", "name: PDF_Tools", []),
        ("Finding, severity error", "field.value-format", ["field 'name' holds 'PDF_Tools', which does not match pattern"]),
    ],
    "source": "Source: the skill example in this post, run on the v0.4.20 binary",
}

FORMAT_FRUIT = ("yellow", "green", "red")

COMMIT = {
    "title": "Judge a proposal",
    "accent": "against a commit",
    "proposal": ("stdin, nothing is written", "Proposed record", ["name: PDF_Tools"]),
    "commits": [
        ("--at <merge base>", "Base commit", ["Read from it:", "configuration", "authority table", "committed copy", "linked records"]),
        ("--at <tip>", "Tip", ["Read from it:", "configuration", "authority table", "committed copy", "linked records"]),
    ],
    "foot": "Each commit gives its own answer",
    "source": "Source: check --stdin-path with --at, as described in this post",
}


def folders(path):
    c = C("wide")
    c.title(FOLDERS["title"], accent=FOLDERS["accent"])
    h, y0, gap = 270, 240, 40
    for i, (heading, name, rows) in enumerate(FOLDERS["folders"]):
        y = y0 + i * (h + gap)
        c.card(110, y, 640, h, name, rows, heading=heading, fruit_name="green")
        c.arrow([(758, y + h / 2), (892, y + h / 2)])
    c.card(900, y0, 590, 2 * h + gap, FOLDERS["next"][1], FOLDERS["next"][2], heading=FOLDERS["next"][0], fruit_name="yellow")
    c.source(FOLDERS["source"])
    c.save(path)


def folders_mobile(path):
    c = C("phone")
    top = c.title(FOLDERS["title"], accent=FOLDERS["accent"]) + 30
    w, h = 465, 260
    for i, (heading, name, rows) in enumerate(FOLDERS["folders"]):
        x = 60 + i * (w + 30)
        c.card(x, top, w, h, name, rows, heading=heading, fruit_name="green")
        c.arrow([(x + w / 2, top + h + 8), (x + w / 2, top + h + 92)])
    c.card(60, top + h + 100, 960, 330, FOLDERS["next"][1], FOLDERS["next"][2], heading=FOLDERS["next"][0], fruit_name="yellow")
    c.source(FOLDERS["source"])
    c.save(path)


def fmt(path):
    c = C("tall")
    c.title(FORMAT["title"], accent=FORMAT["accent"])
    hs, gap, y = (310, 190, 310), 60, 240
    for i, (heading, name, rows) in enumerate(FORMAT["steps"]):
        h = hs[i]
        c.card(110, y, 1380, h, name, rows, heading=heading, fruit_name=FORMAT_FRUIT[i])
        if i < 2:
            c.arrow([(800, y + h + 6), (800, y + h + gap - 6)])
        y += h + gap
    c.source(FORMAT["source"])
    c.save(path)


def fmt_mobile(path):
    c = C("phone")
    top = c.title(FORMAT["title"], accent=FORMAT["accent"]) + 40
    hs, gap, y = (290, 170, 290), 44, top
    for i, (heading, name, rows) in enumerate(FORMAT["steps"]):
        h = hs[i]
        c.card(60, y, 960, h, name, rows, heading=heading, fruit_name=FORMAT_FRUIT[i])
        if i < 2:
            c.arrow([(540, y + h + 6), (540, y + h + gap - 6)])
        y += h + gap
    c.source(FORMAT["source"])
    c.save(path)


def commit(path):
    c = C("tall")
    c.title(COMMIT["title"], y=90)
    top = round(c.title("", accent=COMMIT["accent"], y=180) + 20)
    ph, pn, pr = COMMIT["proposal"]
    c.card(110, top, 1380, 250, pn, pr, heading=ph, fruit_name="green")
    ay = top + 250
    ch = 520
    cy = ay + 110
    for i, (heading, name, rows) in enumerate(COMMIT["commits"]):
        x = 110 + i * 710
        c.arrow([(x + 335, ay + 8), (x + 335, cy - 8)])
        c.card(x, cy, 670, ch, name, rows, heading=heading, fruit_name="yellow")
    c.label(110, cy + ch + 30, COMMIT["foot"], px=44)
    c.source(COMMIT["source"])
    c.save(path)


def commit_mobile(path):
    c = C("phone")
    top = c.title(COMMIT["title"], accent=COMMIT["accent"]) + 30
    ph, pn, pr = COMMIT["proposal"]
    c.card(60, top, 960, 220, pn, pr, heading=ph, fruit_name="green")
    ay = top + 220
    cy = ay + 90
    w = 465
    for i, (heading, name, rows) in enumerate(COMMIT["commits"]):
        x = 60 + i * (w + 30)
        c.arrow([(x + w / 2, ay + 8), (x + w / 2, cy - 8)])
        c.card(x, cy, w, 480, name, rows, heading=heading, fruit_name="yellow")
    c.label(60, cy + 480 + 24, COMMIT["foot"], px=36)
    c.source(COMMIT["source"])
    c.save(path)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, wide, phone in (("folders", folders, folders_mobile), ("field-formats", fmt, fmt_mobile), ("check-at-commit", commit, commit_mobile)):
        wide(OUT / f"{name}.jpg")
        phone(OUT / f"{name}.mobile.jpg")
