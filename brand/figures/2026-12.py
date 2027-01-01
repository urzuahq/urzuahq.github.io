"""Figures for blog/2026-12/ (What changed in December 2026).

    /path/to/python -I brand/figures/2026-12.py all

Wide and phone layouts of each figure share their content constants, so they cannot drift.
Colour by meaning: blue is a tool as the actor; green is no breaking change, or passes on its own;
yellow is checked; orange needs a person; red is a failure or a gap.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / ".claude" / "skills" / "blog-figures" / "scripts"))

from figure import C, fruit, rgb  # noqa: E402

OUT = ROOT / "blog" / "2026-12"
SOURCE = "Source: release notes and tags, read 1 Jan 2027"

# (day, tool, version, breaking). Breaking is True where the release notes carry a Breaking Changes section;
# None where there are no release notes to read (platform and agent-cli-kit tags).
RELEASES = [
    (1, "urzua", "v0.4.18", False),
    (1, "garita", "v0.3.0", True),
    (2, "urzua", "v0.4.19", False),
    (2, "garita", "v0.3.1", False),
    (7, "urzua", "v0.4.20", False),
    (8, "garita", "v0.4.0", True),
    (9, "decision-agent-kit", "v0.1.0", False),
    (7, "platform", "v0.7.0", None),
    (8, "platform", "v0.8.0", None),
    (8, "platform", "v0.9.0", None),
    (8, "platform", "v0.10.0", None),
    (9, "platform", "v0.10.1", None),
    (9, "platform", "v0.11.0", None),
    (10, "urzua", "v0.4.21", False),
    (10, "urzua", "v0.4.22", False),
    (12, "urzua", "v0.4.23", True),
    (12, "urzua", "v0.4.24", False),
    (14, "urzua", "v0.4.25", False),
    (14, "urzua", "v0.4.26", False),
    (15, "urzua", "v0.4.27", False),
    (15, "urzua", "v0.4.28", False),
    (16, "urzua", "v0.4.29", False),
    (18, "urzua", "v0.4.30", False),
    (23, "urzua", "v0.5.0", True),
    (24, "urzua", "v0.5.1", False),
    (24, "urzua", "v0.5.2", False),
    (28, "urzua", "v0.5.3", False),
    (30, "urzua", "v0.5.4", False),
    (30, "urzua", "v0.5.5", False),
    (31, "urzua", "v0.5.6", False),
    (16, "garita", "v0.6.2", False),
    (16, "garita", "v0.6.3", False),
    (16, "decision-agent-kit", "v0.2.0", False),
    (22, "garita", "v0.6.4", False),
    (22, "decision-agent-kit", "v0.3.0", False),
    (22, "platform", "v0.11.3", None),
    (7, "agent-cli-kit", "v1.1.1", None),
    (10, "agent-cli-kit", "v1.2.0", None),
    (22, "agent-cli-kit", "v1.3.0", None),
    (16, "ui-kit", "v1.0.0 to v1.13.0", False),
    (22, "ui-kit", "v1.14.0", False),
    (23, "garita", "v0.6.5", False),
    (24, "garita", "v0.7.0", True),
    (24, "ui-kit", "v1.15.0", False),
    (25, "garita", "v0.7.1", False),
    (25, "decision-agent-kit", "v0.3.1", False),
    (25, "platform", "v0.11.6", None),
    (28, "platform", "v0.11.7", None),
    (29, "platform", "v0.11.8", None),
    (23, "platform", "v0.11.4", None),
    (23, "platform", "v0.11.5", None),
    (10, "garita", "v0.5.0", True),
    (10, "garita", "v0.5.1", False),
    (10, "garita", "v0.6.0", True),
    (10, "garita", "v0.6.1", False),
    (11, "platform", "v0.11.1", None),
    (12, "platform", "v0.11.2", None),
]
# A release that stands for several versions released together: how many.
GROUPS = {"v1.0.0 to v1.13.0": 14}
ONE_LABEL = {"platform", "agent-cli-kit"}
# Rows whose labels all sit over the line, so sparse tools take less height.
ABOVE_ONLY = {"decision-agent-kit", "agent-cli-kit", "ui-kit", "platform"}
# Phone rows of one tool that share a row: same colour, consecutive days.
PHONE_SPANS = {"urzua": [(1, 2), (14, 18), (23, 31)], "garita": [(16, 23), (24, 25)], "ui-kit": [(22, 24)]}
# Tags of a ONE_LABEL tool share one wide label unless more than a week separates them.
# Releases that share the previous cluster's label on the wide timeline, where their own would run off the canvas.
JOIN_LABEL = {("urzua", 14), ("urzua", 15), ("urzua", 16), ("urzua", 18), ("urzua", 24), ("urzua", 28), ("urzua", 30), ("urzua", 31), ("garita", 23), ("garita", 24), ("garita", 25), ("ui-kit", 24)}
TOOLS = ["urzua", "garita", "decision-agent-kit", "agent-cli-kit", "ui-kit", "platform", "podio"]
VERSIONS = sum(GROUPS.get(r[2], 1) for r in RELEASES)
assert VERSIONS == 70, VERSIONS
TIMELINE = {
    "title": "70 versions",
    "accent": "in 31 days",
    "legend": [
        ("green", "No breaking change"),
        ("orange", "Breaking change"),
        ("yellow", "Tag, no release"),
        ("group", f"{max(GROUPS.values())} releases in one day"),
    ],
    "podio": "In development. No release yet",
}


def dot(c, x, y, r, name, ring=False, pill=0):
    """A release dot. A pill is wider by 2 * pill: a marker that stands for several versions."""
    d = c.d
    box = [(x - r - pill) * 2, (y - r) * 2, (x + r + pill) * 2, (y + r) * 2]
    shape = d.rounded_rectangle if pill else d.ellipse
    extra = {"radius": r * 2} if pill else {}
    if ring:
        shape(box, fill=rgb("box"), outline=rgb("ink"), width=6, **extra)
    else:
        shape(box, fill=fruit(name), outline=rgb("ink"), width=5, **extra)


def colour(brk):
    return "yellow" if brk is None else "orange" if brk else "green"


def clusters(tool, xd, spacing=26):
    """Releases of one tool whose dots would touch share one label: (xs, versions, colours)."""
    out = []
    placed = {}
    per_day = {}
    for r in RELEASES:
        if r[1] == tool:
            per_day[r[0]] = per_day.get(r[0], 0) + 1
    last_day = None
    for day, t, ver, brk in sorted((r for r in RELEASES if r[1] == tool), key=lambda r: r[0]):
        i = placed.get(day, 0)
        placed[day] = i + 1
        # Same-day dots centre on their date; a dot that would touch the previous one moves right.
        x = xd(day) + (i - (per_day[day] - 1) / 2) * spacing
        joins = out and ((tool in ONE_LABEL and day - last_day <= 7) or day == last_day or (tool, day) in JOIN_LABEL)
        gap = spacing if joins else spacing + 12
        if out and x < out[-1][0][-1] + gap:
            x = out[-1][0][-1] + gap
        if joins:
            out[-1][0].append(x)
            out[-1][1].append(ver)
            out[-1][2].append(colour(brk))
        else:
            out.append(([x], [ver], [colour(brk)]))
        last_day = day
    return out


def cluster_label(versions):
    if len(versions) == 1:
        return versions[0]
    return f"{versions[0].split(' to ')[0]} to {versions[-1].split(' to ')[-1]}"


def timeline():
    import figure

    c = C("tall")
    top = c.title(TIMELINE["title"], accent=TIMELINE["accent"])
    x0, day_w = 720, 25.65
    xd = lambda day: x0 + (day - 1) * day_w
    f33 = figure.font("mono", 33)
    # A label's text sits 68 above its line or 18 below it. Rows with labels on both sides need room for
    # both, and the gap between one row's lower labels and the next row's upper ones must be wider than
    # either label's gap to its own dots, so a label reads as belonging to the line it is nearest.
    up = {t: 15 if t == "podio" else 57 for t in TOOLS}
    down = {t: 15 if t == "podio" or t in ABOVE_ONLY else 55 for t in TOOLS}
    cys = [top + 95]
    for prev, tool in zip(TOOLS, TOOLS[1:]):
        cys.append(cys[-1] + max(104, down[prev] + up[tool] + 36))
    right = xd(31)
    label_right = 1540
    for tool, cy in zip(TOOLS, cys):
        c.box(110, cy - 42, 520, 84, stripe=None)
        c.d.rounded_rectangle([110 * 2, (cy - 42) * 2, (110 + 14) * 2, (cy + 42) * 2], radius=14, fill=fruit("blue"))
        c.text(150, cy - 22, tool, role="mono", px=40, fill=rgb("ink"))
        if tool == "podio":
            c.text(x0 - 40, cy - 22, TIMELINE["podio"], role="mono", px=40, fill=rgb("muted"))
        else:
            c.d.line([x0 * 2, cy * 2, right * 2, cy * 2], fill=rgb("rule"), width=6)
    for tool, cy in zip(TOOLS, cys):
        groups = clusters(tool, xd)
        labels = []
        for xs, vers, cols in groups:
            for x, ver, col in zip(xs, vers, cols):
                dot(c, x, cy, 15 if len(xs) == 1 else 12, col, pill=12 if ver in GROUPS else 0)
            w = c.d.textlength(cluster_label(vers), font=f33) / 2
            labels.append([(xs[0] + xs[-1]) / 2 - w / 2, w])
        if tool in ABOVE_ONLY:
            # A label that would touch the next one moves left of it.
            nxt = label_right + 24
            for lab in reversed(labels):
                lab[0] = min(lab[0], nxt - 24 - lab[1])
                nxt = lab[0]
        edge = {}
        for k, (left, w) in enumerate(labels):
            below = tool not in ABOVE_ONLY and k % 2 == 1
            left = min(left, label_right - w)
            if tool not in ABOVE_ONLY:
                left = max(left, edge.get(below, 0) + 24)
                edge[below] = left + w
            c.text(left, cy + 18 if below else cy - 68, cluster_label(groups[k][1]), role="mono", px=33, fill=rgb("ink"))
    ay = cys[-1] + 52
    c.d.line([x0 * 2, ay * 2, right * 2, ay * 2], fill=rgb("ink"), width=4)
    for day in (1, 8, 15, 22):
        x = xd(day)
        c.d.line([x * 2, ay * 2, x * 2, (ay + 14) * 2], fill=rgb("ink"), width=4)
        s = f"DEC {day}"
        w = c.d.textlength(s, font=f33) / 2
        c.text(x - w / 2, ay + 24, s, role="mono", px=33, fill=rgb("muted"))
    ly = ay + 90
    x = 110
    for name, text in TIMELINE["legend"]:
        group = name == "group"
        sym = 70 if group else 50
        width = sym + int(c.d.textlength(text, font=f33) / 2)
        if x + width > 1490:
            x, ly = 110, ly + 52
        if group:
            dot(c, x + 24, ly + 20, 14, "green", pill=10)
        else:
            dot(c, x + 20, ly + 20, 14, name, ring=name is None)
        c.text(x + sym, ly + 2, text, role="mono", px=33, fill=rgb("ink"))
        x += width + 40
    c.source(SOURCE)
    c.save(OUT / "timeline.jpg")


def timeline_mobile():
    import figure

    c = C("phone")
    # The title breaks after its first part, so the accent never wraps alone onto a line of its own.
    top = c.title(TIMELINE["title"], px=72, y=44)
    top = c.title("", accent=TIMELINE["accent"], px=72, y=top)
    rows = []
    for tool in TOOLS[:-1]:
        by_day = {}
        for day, t, ver, brk in RELEASES:
            if t == tool:
                by_day.setdefault(day, []).append((ver, brk))
        # Days that share a row: every day for a ONE_LABEL tool, else the listed spans.
        spans = [(min(by_day), max(by_day))] if tool in ONE_LABEL else PHONE_SPANS.get(tool, [])
        buckets = {}
        for day in sorted(by_day):
            lo, hi = next(((a, b) for a, b in spans if a <= day <= b), (day, day))
            buckets.setdefault((lo, hi), []).extend(by_day[day])
        for (lo, hi), items in buckets.items():
            first = min(d for d in by_day if lo <= d <= hi)
            last = max(d for d in by_day if lo <= d <= hi)
            vers = [v for v, _ in items]
            brks = [b for _, b in items]
            col = "yellow" if brks[0] is None else "orange" if any(brks) else "green"
            rows.append((first, tool, cluster_label(vers), col, f"{first} to {last}" if first != last else None))
    rows.sort(key=lambda r: (r[0], TOOLS.index(r[1])))
    rows.append((None, "podio", TIMELINE["podio"], "none", None))
    # Rows tighten as releases are added so the legend and source stay on the phone canvas.
    y, h = top + 6, (50 if len(rows) <= 14 else max(43, 50 - 4 * (len(rows) - 14)))
    for day, tool, ver, col, span in rows:
        cy = y + h / 2
        if col == "none":
            cy += 12
            y += 12
            c.text(60, cy - 22, "podio", role="sans_bold", px=40)
            c.text(60 + 170, cy - 22, ver, px=40, fill=rgb("muted"))
        else:
            if ver in GROUPS:
                dot(c, 86, cy, 18, col, pill=8)
            else:
                dot(c, 80, cy, 18, col, ring=col is None)
            c.text(125, cy - 20, f"DEC {span or day}", role="mono", px=33, fill=rgb("muted"))
            c.text(380, cy - 22, tool, role="sans_bold", px=40)
            vw = c.d.textlength(ver, font=figure.font("mono", 33)) / 2
            c.text(1020 - vw, cy - 20, ver, role="mono", px=33, fill=rgb("ink") if col else rgb("muted"))
        y += h
    ly = y + 4
    for i, (name, text) in enumerate(TIMELINE["legend"]):
        lx = 80 + (i % 2) * 480
        if name == "group":
            dot(c, lx + 6, ly + 18, 13, "green", pill=8)
            c.text(lx + 45, ly + 2, text, role="mono", px=33, fill=rgb("ink"))
        else:
            dot(c, lx, ly + 18, 13, name, ring=name is None)
            c.text(lx + 35, ly + 2, text, role="mono", px=33, fill=rgb("ink"))
        ly += 44 if i % 2 else 0
    c.source(SOURCE)
    c.save(OUT / "timeline.mobile.jpg")


FORMAT = {
    "title": "One shape,",
    "accent": "pass or fail",
    "declared": ("Declared for type skill", "field_formats.name", ["pattern ^[a-z0-9]+(-[a-z0-9]+)*$", "max_length 64"]),
    "pass": ("Matches", "No finding", ["A value that fits is not reported"]),
    "fail": ("PDF_Tools", "field.value-format", ["error: field 'name' holds 'PDF_Tools', which does not match the pattern"]),
}


def fmt():
    c = C("tall")
    top = c.title(FORMAT["title"], accent=FORMAT["accent"])
    h, n, r = FORMAT["declared"], FORMAT["pass"], FORMAT["fail"]
    c.card(110, top + 40, 1380, 360, h[1], h[2], heading=h[0], fruit_name="yellow")
    y = top + 40 + 360 + 70
    c.card(110, y, 670, 520, n[1], n[2], heading=n[0], fruit_name="green")
    c.card(820, y, 670, 520, r[1], r[2], heading=r[0], fruit_name="red")
    c.save(OUT / "urzua-format.jpg")


def fmt_mobile():
    c = C("phone")
    top = c.title(FORMAT["title"], accent=FORMAT["accent"])
    h, n, r = FORMAT["declared"], FORMAT["pass"], FORMAT["fail"]
    y = top + 30
    c.card(60, y, 960, 310, h[1], h[2], heading=h[0], fruit_name="yellow")
    y += 310 + 40
    c.card(60, y, 960, 240, n[1], n[2], heading=n[0], fruit_name="green")
    y += 240 + 40
    c.card(60, y, 960, 370, r[1], r[2], heading=r[0], fruit_name="red")
    c.save(OUT / "urzua-format.mobile.jpg")


BASE = {
    "title": "Measured against",
    "accent": "the remote's main",
    "steps": [
        ("At the ci trigger, no --base", "Used", ["refs/remotes/origin/HEAD, origin/main or origin/master"], "green"),
        ("Never", "A local main or master", ["In CI it is whatever the job left behind"], "red"),
        ("If none of them names a commit", "Not run", ["The error says to pass --base origin/<target branch>"], "orange"),
    ],
}


def stack(shape, content, path, heights, gap=40, arrows=False):
    c = C(shape)
    top = c.title(content["title"], accent=content["accent"]) + 30
    w = 1380 if shape == "tall" else 960
    x = 110 if shape == "tall" else 60
    y = top
    for i, (heading, name, rows, col) in enumerate(content["steps"]):
        h = heights[i]
        c.card(x, y, w, h, name, rows, heading=heading, fruit_name=col)
        if arrows and i < len(content["steps"]) - 1:
            c.arrow([(x + w / 2, y + h + 6), (x + w / 2, y + h + gap - 6)])
        y += h + gap
    c.save(path)


FOLD = {
    "title": "Paths match in",
    "accent": "any spelling",
    "a": ("Match 1", "Exact", ["The path against the pattern, as written"], "green"),
    "b": ("Match 2", "Folded", ["Both NFC-normalised and case-folded: .Agent/x matches .agent/**"], "yellow"),
    "c": ("Result", "The stricter of the two", ["The higher class; needs a person if either match does"], "orange"),
}


def fold():
    c = C("tall")
    top = c.title(FOLD["title"], accent=FOLD["accent"]) + 40
    for i, k in enumerate("ab"):
        hd, nm, rows, col = FOLD[k]
        c.card(110 + i * 710, top, 670, 430, nm, rows, heading=hd, fruit_name=col)
        c.arrow([(110 + i * 710 + 335, top + 436), (110 + i * 710 + 335, top + 530)])
    hd, nm, rows, col = FOLD["c"]
    c.card(110, top + 540, 1380, 330, nm, rows, heading=hd, fruit_name=col)
    c.save(OUT / "garita-fold.jpg")


def fold_mobile():
    c = C("phone")
    top = c.title(FOLD["title"], accent=FOLD["accent"]) + 30
    y = top
    ys = {}
    for k, h in (("a", 280), ("b", 335), ("c", 280)):
        hd, nm, rows, col = FOLD[k]
        c.card(60, y, 960, h, nm, rows, heading=hd, fruit_name=col)
        ys[k] = (y, h)
        if k == "b":
            c.arrow([(540, y + h + 6), (540, y + h + 44)])
        y += h + 50
    # Exact feeds the result too, routed down the right margin past the folded card.
    ya, ha = ys["a"]
    yc, hc = ys["c"]
    c.arrow([(1026, ya + ha / 2), (1052, ya + ha / 2), (1052, yc + hc / 2), (1026, yc + hc / 2)], head=20)
    c.save(OUT / "garita-fold.mobile.jpg")


DAK = {
    "title": "Rules first, then",
    "accent": "a model",
    "steps": [
        ("Turn ends", "Rules", ["Read the files changed and the checks run after the last edit, and settle what they can"], "green"),
        ("What is left", "Decision model", ["Asked only about the rest"], "yellow"),
        ("By default", "Shadow mode", ["The kit records its verdict and blocks nothing"], "blue"),
    ],
}


def build():
    OUT.mkdir(parents=True, exist_ok=True)
    timeline()
    timeline_mobile()
    fmt()
    fmt_mobile()
    stack("tall", BASE, OUT / "garita-base.jpg", (300, 300, 300))
    stack("phone", BASE, OUT / "garita-base.mobile.jpg", (290, 300, 295))
    fold()
    fold_mobile()
    stack("tall", DAK, OUT / "dak-stop.jpg", (350, 270, 330), gap=60, arrows=True)
    stack("phone", DAK, OUT / "dak-stop.mobile.jpg", (330, 245, 290), gap=50, arrows=True)


if __name__ == "__main__":
    build()
