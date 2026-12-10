"""Generates docs/<tool>/ from the pinned Markdown in docs-src/<tool>/ and checks it.

  --write             regenerate docs/ from docs-src/ (after verifying the pins)
  --check             fail on a pin mismatch, drift between docs/ and the generator, or a command with no page
  --verify-upstream   compare each pinned file with the tool repository at its tag (needs the network)

scripts/docs-pins.txt has one line per source file: tool, release tag, path in the tool's repository, sha256.
The path `describe` names the output of `<tool> describe` at that release, stored as docs-src/<tool>/describe.json.
"""
import html, json, os, posixpath, re, sys, urllib.request
from hashlib import sha256

import markdown
from markdown.extensions.toc import TocExtension

PINS = "scripts/docs-pins.txt"
SRC, OUT = "docs-src", "docs"
REPO = "https://github.com/urzuahq/{tool}"
RAW = "https://raw.githubusercontent.com/urzuahq/{tool}/{tag}/{path}"
CSP = "default-src 'self'; script-src 'self'; style-src 'self' https://fonts.googleapis.com; font-src https://fonts.gstatic.com; img-src 'self'; object-src 'none'; base-uri 'self'; frame-src 'none'; form-action 'none'"
SCRIPTS = ["vendor/prism/prism-core.min.js", "vendor/prism/prism-bash.min.js", "vendor/prism/prism-yaml.min.js", "vendor/prism/prism-json.min.js", "vendor/prism/prism-toml.min.js", "code.js"]
SEARCH_BOX = '<div class="docs-search"><label for="docs-search-input">Search the docs</label><input id="docs-search-input" type="search" placeholder="Search the docs" autocomplete="off" spellcheck="false"></div>'
PIN_LINE = re.compile(r"([a-z0-9][a-z0-9-]*) (v[0-9][0-9A-Za-z.+-]*) ([A-Za-z0-9._/-]+) ([0-9a-f]{64})", re.ASCII)
HREF = re.compile(r'href="([^"]*)"')


def read_pins():
    pins, problems = [], []
    for n, line in enumerate(open(PINS, encoding="utf-8").read().splitlines(), 1):
        m = PIN_LINE.fullmatch(line)
        if not m:
            problems.append(f"{PINS}:{n}: not `tool tag path sha256`: {line!r}")
            continue
        pins.append(m.groups())
    return pins, problems


def local_path(tool, path):
    return os.path.join(SRC, tool, "describe.json" if path == "describe" else posixpath.basename(path))


def slugify(value, separator):
    value = re.sub(r"[^\w\- ]", "", value.strip().lower())
    return value.replace(" ", separator)


def page_url(name):
    return "" if name == "README" else f"{name}/"


def rel_dir(from_dir, to_dir):
    r = posixpath.relpath(to_dir, from_dir)
    return "./" if r == "." else r + "/"


def rewrite_links(body, tool, tag, src_path, names, page_dir):
    src_dir = posixpath.dirname(src_path)

    def fix(m):
        href = html.unescape(m.group(1))
        if not href or href.startswith("#") or re.match(r"[a-z][a-z0-9+.-]*:", href, re.I):
            return m.group(0)
        path, _, frag = href.partition("#")
        target = posixpath.normpath(posixpath.join(src_dir, path))
        name = posixpath.basename(target)[:-3] if target.endswith(".md") else None
        if name in names and posixpath.dirname(target) == src_dir:
            url = rel_dir(page_dir, f"{OUT}/{tool}/{page_url(name)}".rstrip("/"))
        else:
            url = f"{REPO.format(tool=tool)}/{'tree' if path.endswith('/') else 'blob'}/{tag}/{target}{'/' if path.endswith('/') else ''}"
        return 'href="' + html.escape(url + (f"#{frag}" if frag else ""), quote=True) + '"'

    return HREF.sub(fix, body)


def page(title, body, depth, path_label, intro):
    up = "../" * depth
    srcs = [f"{up}assets/{s}" for s in SCRIPTS] + [f"{'../' * (depth - 1)}search-index.js", f"{up}assets/search.js"]
    scripts = "\n".join(f'<script defer src="{src}"></script>' for src in srcs)
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} · urzuahq</title>
<meta property="og:type" content="website">
<meta property="og:site_name" content="urzuahq">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:image" content="https://urzuahq.github.io/assets/og/docs.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Docs for the urzuahq tools">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{html.escape(title)}">
<meta name="twitter:image" content="https://urzuahq.github.io/assets/og/docs.jpg">
<link rel="icon" href="{up}assets/mark.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500;700&display=swap">
<link rel="stylesheet" href="{up}assets/site.css">
</head>
<body>
<header class="site-header"><div class="bar">
<a class="brand" href="{up}"><picture><source media="(prefers-color-scheme: dark)" srcset="{up}assets/lockup-dark.svg"><img src="{up}assets/lockup-light.svg" alt="urzua" width="142" height="28"></picture></a>
<nav aria-label="Main"><a href="{up}blog/">blog/</a><a href="{up}start/">start/</a><a href="{up}docs/">docs/</a><a href="https://github.com/urzuahq">github<span aria-hidden="true">↗</span></a></nav>
</div></header>
<main class="wrap docs">
{SEARCH_BOX}
{intro}
{body}
</main>
<footer class="site-footer">
<span class="mode" aria-hidden="true">NORMAL</span>
<span class="path">{html.escape(path_label)}</span>
<span class="end"><span>urzuahq</span><nav aria-label="Footer"><a href="{up}blog/">Blog</a><a href="{up}start/">Start</a><a href="{up}docs/">Docs</a><a href="https://github.com/urzuahq">GitHub</a></nav></span>
</footer>
{scripts}
</body>
</html>
"""


def search_entry(url, text):
    main = re.sub(r'<div class="docs-search">.*?</div>', "", re.search(r"<main[^>]*>(.*?)</main>", text, re.S).group(1), flags=re.S)
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", main, re.S)
    if h1:
        title, content = h1.group(1), main[h1.end():]
    else:
        title, content = re.search(r"<title>(.*?)</title>", text, re.S).group(1).split(" · ")[0], main
    title = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", title))).strip()
    heads = [[html.unescape(re.sub(r"<[^>]+>", "", h)).strip(), i] for _, i, h in re.findall(r'<h([23]) id="([^"]+)"[^>]*>(.*?)</h\1>', content, re.S)]
    plain = html.unescape(re.sub(r"<[^>]+>", " ", content))
    return {"t": title, "u": url, "h": heads, "x": re.sub(r"\s+", " ", plain).strip()}


def search_index(out):
    pages = dict(out)
    guide = f"{OUT}/guardrails/index.html"
    pages[guide] = open(guide, encoding="utf-8").read()
    entries = []
    for dest, text in sorted(pages.items()):
        url = posixpath.dirname(dest)[len(OUT) + 1:]
        entries.append(search_entry(url + "/" if url else "./", text))
    return "window.URZUA_DOCS_INDEX=" + json.dumps(entries, ensure_ascii=True, separators=(",", ":")) + ";\n"


def index_page(tools):
    items = "\n".join(f'<li><a href="{t}/">{t}</a> <span class="fine">{tag}</span></li>' for t, tag in sorted(tools.items()))
    body = f"<h1>Docs</h1>\n<p>Docs for the latest release of each tool, generated from the tool's own repository.</p>\n<ul>\n{items}\n</ul>\n<h2>Guides</h2>\n<ul>\n<li><a href=\"guardrails/\">How the guardrails work</a></li>\n</ul>"
    return page("Docs", body, 1, "docs/", '<div class="kicker">docs</div>')


def render(pins):
    out, tools = {}, {}
    by_tool = {}
    for tool, tag, path, _ in pins:
        by_tool.setdefault(tool, []).append((tag, path))
    for tool, files in by_tool.items():
        tags = {t for t, _ in files}
        if len(tags) != 1:
            raise SystemExit(f"FAIL: {PINS}: {tool} pins more than one tag: {sorted(tags)}")
        tag = tags.pop()
        tools[tool] = tag
        names = {posixpath.basename(p)[:-3] for _, p in files if p.endswith(".md")}
        for _, path in files:
            if not path.endswith(".md"):
                continue
            name = posixpath.basename(path)[:-3]
            text = open(local_path(tool, path), encoding="utf-8").read()
            md = markdown.Markdown(extensions=["fenced_code", "tables", TocExtension(slugify=slugify, permalink=False)])
            # Raw HTML in a source is shown as text, so a tool's docs cannot add markup to the site.
            md.preprocessors.deregister("html_block")
            md.inlinePatterns.deregister("html")
            body = md.convert(text)
            dest = f"{OUT}/{tool}/{page_url(name)}index.html"
            page_dir = posixpath.dirname(dest)
            body = rewrite_links(body, tool, tag, path, names, page_dir)
            m = re.search(r"<h1[^>]*>(.*?)</h1>", body, re.S)
            title = html.unescape(re.sub(r"<[^>]+>", "", m.group(1))) if m else name
            intro = f'<div class="kicker">docs / {tool} {tag}</div>\n<p class="fine">Generated from <a href="{REPO.format(tool=tool)}/tree/{tag}/docs/reference">{tool}\'s docs at {tag}</a>. Edit them there, not here.</p>'
            out[dest] = page(f"{title} · {tool} {tag} docs", body, dest.count("/"), page_dir + "/", intro)
    out[f"{OUT}/index.html"] = index_page(tools)
    out[f"{OUT}/search-index.js"] = search_index(out)
    return out, tools


def coverage(pins, out):
    problems, examined = [], 0
    for tool, tag, path, _ in pins:
        if path != "describe":
            continue
        commands = json.load(open(local_path(tool, path), encoding="utf-8"))["commands"]
        page = out.get(f"{OUT}/{tool}/commands/index.html", "")
        ids = set(re.findall(r'<h2 id="([^"]+)"', page))
        for c in commands:
            examined += 1
            top = c["name"].split()[0]
            if slugify(top, "-") not in ids:
                problems.append(f"{OUT}/{tool}/commands/: no section for `{tool} {c['name']}` (expected a `## {top}` heading)")
    return problems, examined


def main(mode):
    pins, problems = read_pins()
    for tool, tag, path, digest in pins:
        lp = local_path(tool, path)
        if not os.path.isfile(lp):
            problems.append(f"{lp}: pinned in {PINS} but missing")
        elif sha256(open(lp, "rb").read()).hexdigest() != digest:
            problems.append(f"{lp}: sha256 differs from {PINS} ({tool} {tag} {path})")
    pinned = {local_path(t, p) for t, _, p, _ in pins}
    for d, _, fs in os.walk(SRC):
        problems += [f"{os.path.join(d, f)}: in {SRC}/ but not pinned in {PINS}" for f in fs if os.path.join(d, f) not in pinned]
    if mode == "--verify-upstream":
        for tool, tag, path, digest in pins:
            if path == "describe":
                continue
            got = sha256(urllib.request.urlopen(RAW.format(tool=tool, tag=tag, path=path)).read()).hexdigest()
            if got != digest:
                problems.append(f"{tool} {tag} {path}: upstream sha256 {got} differs from the pin")
        print(f"upstream files compared: {sum(p != 'describe' for _, _, p, _ in pins)}")
    if problems:
        print("\n".join(["FAIL: docs pins:"] + ["  " + p for p in problems]))
        sys.exit(1)
    if mode == "--verify-upstream":
        print("OK"); return
    out, tools = render(pins)
    if mode == "--write":
        for d, _, fs in os.walk(OUT, topdown=False):
            for f in fs:
                if f == "index.html" and (d == OUT or d.split(os.sep)[1] in tools):
                    os.remove(os.path.join(d, f))
            if d != OUT and not os.listdir(d):
                os.rmdir(d)
        for dest, text in out.items():
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            open(dest, "w", encoding="utf-8").write(text)
        print(f"wrote {len(out)} pages for {', '.join(f'{t} {g}' for t, g in sorted(tools.items()))}")
        return
    drift = [d for d, text in out.items() if not os.path.isfile(d) or open(d, encoding="utf-8").read() != text]
    committed = {os.path.join(d, f) for t in tools for d, _, fs in os.walk(os.path.join(OUT, t)) for f in fs} | ({f"{OUT}/index.html"} if os.path.isfile(f"{OUT}/index.html") else set())
    extra = sorted(committed - set(out))
    cov, examined = coverage(pins, out)
    problems = [f"{d}: differs from the generator's output (run make docs)" for d in drift] + [f"{e}: under docs/ but not generated" for e in extra] + cov
    print(f"docs: pins verified: {len(pins)}; pages generated and compared: {len(out)}; commands from describe examined: {examined}")
    if problems:
        print("\n".join([f"FAIL: {len(problems)} docs problem(s)"] + ["  " + p for p in problems]))
        sys.exit(1)


if __name__ == "__main__":
    if sys.argv[1:] not in (["--write"], ["--check"], ["--verify-upstream"]):
        print(__doc__); sys.exit(2)
    main(sys.argv[1])
