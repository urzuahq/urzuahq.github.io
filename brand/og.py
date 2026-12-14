"""Link-preview cards and Open Graph tags.

Writes a 1200x630 card to assets/og/<name>.jpg for every blog post and the home, blog and
start pages, one card shared by the generated docs pages (scripts/docs.py links it), and a
fallback (site.jpg) for any other page. Puts the og: and twitter: tags after each page's
description meta. Run from the repository root:
uv run --with pillow python brand/og.py   (then make manifest)
"""
import html, re
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

SITE = "https://urzuahq.github.io/"
FONTS = Path(".claude/skills/blog-figures/fonts")
GROUND, INK, MUTED = (243, 244, 246), (20, 24, 31), (90, 99, 114)
FRUIT = [(15, 91, 240), (18, 181, 80), (255, 210, 31), (255, 122, 26), (229, 35, 61)]
U = [(0, 0), (0, 1), (1, 1), (2, 1), (2, 0)]
W, H, K = 1200, 630, 2
PAGES = {
    "index.html": ("home", "urzuahq"),
    "start/index.html": ("start", "urzuahq · start"),
    "blog/index.html": ("blog", "urzuahq · blog"),
    "404.html": ("site", None),
    "docs/guardrails/index.html": ("docs", None),
}
for p in sorted(Path("blog").glob("*/index.html")):
    PAGES[str(p)] = (p.parent.name, "urzuahq · blog")
# Pages whose card is a drawn headline figure (brand/figures/*.py), not card(): image, height, alt.
HERO = {
    "blog/outsourcing-agent-work/index.html": ("assets/og/outsourcing-agent-work-hero.jpg", 627, "Outsource the work and its review. Check one certificate. Four tiles, testnet: 92% fewer of your agent's tokens than a subagent plus a reviewer (pre-registered test, 18 pairs); 94% fewer tokens to check than judging every entry (pre-registered test, 17 pairs); 0 of 47 runs let a must-fix defect through, and B let none through either (estimate); about 5x smaller largest context than B, median (descriptive). Flow: 10 entries, a reviewer ranks them, rank 1 fixes, certified, you make one call. The token tiles count your side only; pooled, review work on both sides is about the same as B's (0.976): it moved to the market. Data: podio sweep 377e10c."),
}

def font(name, px):
    return ImageFont.truetype(str(FONTS / name), px * K)

def wrap(d, text, fnt, width):
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if cur and d.textlength(trial, font=fnt) > width * K:
            lines.append(cur); cur = word
        else:
            cur = trial
    return lines + [cur]

def card(title, kicker, out):
    im = Image.new("RGB", (W * K, H * K), GROUND)
    d = ImageDraw.Draw(im)
    q, x0, y0 = 22, 80, 72
    for (cx, cy), c in zip(U, FRUIT):
        d.rectangle([(x0 + cx * q) * K, (y0 + cy * q) * K, (x0 + (cx + 1) * q) * K - 1, (y0 + (cy + 1) * q) * K - 1], fill=c)
    d.text(((x0 + 3 * q + 22) * K, (y0 + 2 * q) * K), kicker, font=font("JetBrainsMono-SemiBold.ttf", 30), fill=MUTED, anchor="ls")
    for px, most in ((68, 3), (60, 3), (52, 3), (46, 4), (40, 5)):
        fnt = font("JetBrainsMono-Bold.ttf", px)
        lines = wrap(d, title, fnt, W - 160)
        if len(lines) <= most:
            break
    else:
        raise SystemExit(f"og: title too long for a card: {title!r}")
    lh = px * 1.22
    top = 150 + (370 - len(lines) * lh) / 2
    for i, line in enumerate(lines):
        d.text((80 * K, (top + i * lh) * K), line, font=fnt, fill=INK)
    d.text((80 * K, (H - 64) * K), "urzuahq.github.io", font=font("JetBrainsMono-Regular.ttf", 26), fill=MUTED, anchor="ls")
    band = W / 5
    for i, c in enumerate(FRUIT):
        d.rectangle([int(i * band * K), (H - 18) * K, int((i + 1) * band * K), H * K], fill=c)
    im.resize((W, H), Image.LANCZOS).save(out, quality=88, optimize=True, progressive=True)

def tags(title, desc, url, image, alt, height=630):
    t = [("property", "og:type", "article" if "/blog/" in url and not url.endswith("/blog/") else "website"),
         ("property", "og:site_name", "urzuahq"),
         ("property", "og:title", title), ("property", "og:description", desc),
         ("property", "og:url", url), ("property", "og:image", image),
         ("property", "og:image:width", "1200"), ("property", "og:image:height", str(height)),
         ("property", "og:image:alt", alt),
         ("name", "twitter:card", "summary_large_image"), ("name", "twitter:title", title),
         ("name", "twitter:description", desc), ("name", "twitter:image", image)]
    return "".join(f'<meta {k}="{n}" content="{html.escape(v, quote=True)}">\n' for k, n, v in t if v)

Path("assets/og").mkdir(parents=True, exist_ok=True)
SHARED = {"docs": "Docs for the urzuahq tools", "site": "Agent changes, held to decisions your team wrote down."}
card(SHARED["docs"], "urzuahq · docs", "assets/og/docs.jpg")
card(SHARED["site"], "urzuahq", "assets/og/site.jpg")
generated = {"docs/index.html"} | {str(p) for d in Path("docs").iterdir() if d.is_dir() and d.name != "guardrails" for p in d.rglob("*.html")}  # scripts/docs.py writes their tags
published = [l.strip() for l in open("scripts/published.txt") if l.strip()]
for root in published:
    for p in sorted(Path(root).rglob("*.html")) if Path(root).is_dir() else [Path(root)] if root.endswith(".html") else []:
        if str(p) not in generated:
            PAGES.setdefault(str(p), ("site", None))
for page, (name, kicker) in PAGES.items():
    s = Path(page).read_text(encoding="utf-8")
    s = re.sub(r'<meta (?:property="og:|name="twitter:)[^>]*>\n', "", s)
    title = html.unescape(re.search(r"<title>(.*?)</title>", s, re.S).group(1)).removesuffix(" · urzuahq").strip()
    m = re.search(r'<meta name="description" content="([^"]*)">\n', s)
    desc = html.unescape(m.group(1)) if m else ""
    if page == "index.html":
        title = "Routine agent changes pass; risky ones get people."  # ADR-4 headline
    url = SITE + page.removesuffix("index.html")
    img, height, alt = HERO.get(page, (f"assets/og/{name}.jpg", 630, title if kicker else SHARED.get(name)))
    if kicker and page not in HERO:
        card(title, kicker, img)
    block = tags(title, desc, url, SITE + img, alt, height)
    anchor = m.end() if m else s.index("</title>\n") + len("</title>\n")
    Path(page).write_text(s[:anchor] + block + s[anchor:], encoding="utf-8")
    print(page, "->", img)
