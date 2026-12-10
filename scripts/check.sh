#!/bin/sh
# With --write-manifest, rewrites scripts/manifest.txt from the published files and checks nothing. With --list-published, validates scripts/published.txt and prints every file it deploys, one per line, for pages.yml to compare with _site. Otherwise fails on a scripts/published.txt line that is not a plain lowercase top-level name, a symlink anywhere in the working tree, a published path that is not all lowercase, a published file that is neither an .html page nor listed with its sha256 in scripts/manifest.txt, a listed file that is missing or differs, html outside scripts/published.txt, an html page that does not open with the canonical doctype and Content-Security-Policy meta (checked on the raw text and on the html5lib tree), any other http-equiv, a short comment, a noscript, a script that is inline, external, in SVG or not on the allowed list, an event-handler attribute, a duplicated attribute or other HTML parse error, a javascript: URL, a base other than the one in 404.html, an iframe, frame, frameset, object, embed or portal, SVG or MathML foreignObject or animation of href, a manifest entry whose type is not css, js, svg, md, jpg, png or an extensionless license or version, a .jpg or .png whose bytes do not start with that format's signature, an SVG file with a doctype, entities, an xml-stylesheet or the XSL namespace, script, handlers, foreignObject, javascript: or off-site href, a root-absolute URL, a broken internal link, a missing asset or a link to a file that is not deployed, a page other than start/index.html that quotes a sentence of start/start.md, a page without exactly one og:image, twitter:image, og:title and twitter:card naming a deployed .jpg or .png card, and (through scripts/docs.py --check) a docs source whose sha256 differs from scripts/docs-pins.txt, a generated docs page that differs from the generator's output or a command with no docs section, a blog figure whose text leaves its canvas, overlaps other text or crowds the source line (through scripts/check_figures.py), and reports what it examined.
set -eu
cd "$(dirname "$0")/.."
if [ "${1:-}" = "--write-manifest" ]; then
  exec python3 -I - <<'PY'
import os
from hashlib import sha256
out = []
for top in open("scripts/published.txt").read().splitlines():
    walk = os.walk(top) if os.path.isdir(top) else [(".", [], [top])]
    for d, ds, fs in walk:
        for f in fs:
            path = os.path.normpath(os.path.join(d, f))
            if not path.endswith(".html"):
                out.append(f"{sha256(open(path, 'rb').read()).hexdigest()}  {path}\n")
open("scripts/manifest.txt", "w").write("".join(sorted(out, key=lambda l: l.split("  ", 1)[1])))
print(f"wrote scripts/manifest.txt: {len(out)} entries")
PY
fi
if [ "${1:-}" != "--list-published" ]; then
  unlisted=$(find . -path ./.git -prune -o -name '*.html' -print | cut -d/ -f2 | sort -u | while read -r top; do grep -qxF -- "$top" scripts/published.txt || echo "$top"; done)
  if [ -n "$unlisted" ]; then
    echo "FAIL: html outside scripts/published.txt, so it would not be deployed:"
    echo "$unlisted" | sed 's/^/  /'
    exit 1
  fi
  python3 -I scripts/docs.py --check
  python3 -I scripts/check_figures.py
fi
exec python3 -I - "$@" <<'PY'
import os, re, sys
import xml.etree.ElementTree as ET
from hashlib import sha256
from urllib.parse import urlsplit, unquote

LIST_ONLY = sys.argv[1:] == ["--list-published"]
NAME = re.compile(r"[a-z0-9][a-z0-9._-]*", re.ASCII)
raw_published = open("scripts/published.txt", encoding="utf-8").read()
published = raw_published.splitlines()
problems = []
if not raw_published.endswith("\n"):
    problems.append("scripts/published.txt: does not end with a newline, so the last line would not be deployed")
for n, top in enumerate(published, 1):
    if not NAME.fullmatch(top):
        problems.append(f"scripts/published.txt:{n}: {top!r} is not a plain lowercase top-level name matching ^[a-z0-9][a-z0-9._-]*$ (blank lines are rejected too)")
    elif not os.path.lexists(top) or os.path.islink(top):
        problems.append(f"scripts/published.txt:{n}: {top} is not an existing top-level path")
    elif published.index(top) != n - 1:
        problems.append(f"scripts/published.txt:{n}: {top} is listed twice")
published = [t for t in published if NAME.fullmatch(t) and os.path.lexists(t)]
files = sorted(os.path.normpath(os.path.join(d, f)) for top in published for d, ds, fs in (os.walk(top) if os.path.isdir(top) else [(".", [], [top])]) for f in ds + fs if not os.path.isdir(os.path.join(d, f)) or os.path.islink(os.path.join(d, f)))
if LIST_ONLY:
    if problems:
        print("\n".join(["FAIL:"] + problems), file=sys.stderr); sys.exit(1)
    print("\n".join(files)); sys.exit(0)

try:
    import html5lib
except ImportError:
    print("FAIL: html5lib is not importable. Install the pinned copy: pip install --require-hashes --no-deps -r scripts/requirements.txt", file=sys.stderr)
    sys.exit(1)

XHTML = "http://www.w3.org/1999/xhtml"
FOREIGN = {"http://www.w3.org/2000/svg": "svg", "http://www.w3.org/1998/Math/MathML": "math"}
LINK_ATTRS = {"href", "src", "srcset", "poster"}
EMBEDS = {"iframe", "frame", "frameset", "object", "embed", "portal"}
BENIGN_ERRORS = {"expected-named-entity"}
ANIMATIONS = {"set", "animate", "animatemotion", "animatetransform"}
BASE_404 = {"href": "https://urzuahq.github.io/"}
CSP = "default-src 'self'; script-src 'self'; style-src 'self' https://fonts.googleapis.com; font-src https://fonts.gstatic.com; img-src 'self'; object-src 'none'; base-uri 'self'; frame-src 'none'; form-action 'none'"
WS = r"[\t\n\f\r ]*"
CSP_HEAD = re.compile(r"(?i:<!doctype html>)" + WS + r'(?i:<html(?: lang="[a-z-]+")?>)' + WS + r"(?i:<head>)" + WS + r'(?:(?i:<meta charset="utf-8">)' + WS + ")?" + re.escape(f'<meta http-equiv="Content-Security-Policy" content="{CSP}">'), re.ASCII)
HTML_REJECTS = [
    (re.compile(r"<!---?>", re.I | re.ASCII), "short comment <!--> or <!--->"),
    (re.compile(r"<noscript", re.I | re.ASCII), "<noscript>"),
]
SVG_REJECTS = [
    (re.compile(r"<!doctype", re.I), "<!DOCTYPE>"),
    (re.compile(r"<!entity", re.I), "<!ENTITY>"),
    (re.compile(r"<\?xml-stylesheet", re.I), "<?xml-stylesheet?>"),
    (re.compile(r"www\.w3\.org/1999/xsl/transform", re.I), "XSL namespace"),
    (re.compile(r"<(?:[\w.-]+:)?script", re.I), "<script>"),
    (re.compile(r"\son\w+\s*=", re.I), "event-handler attribute"),
    (re.compile(r"<(?:[\w.-]+:)?foreignobject", re.I), "<foreignObject>"),
    (re.compile(r"javascript:", re.I), "javascript:"),
    (re.compile(r"href\s*=\s*(?![\"']?#)", re.I), "href that is not a same-document #fragment"),
]

def is_javascript_url(v):
    return "".join(c for c in v if ord(c) > 0x20 and ord(c) != 0x7f).lower().startswith("javascript:")

def split(name):
    ns, _, local = name[1:].partition("}") if name.startswith("{") else ("", "", name)
    return ns, local

def foreign_checks(local, attrs, where):
    out = []
    if local.lower() in {"script", "foreignobject"}:
        out.append(f"<{local}> in {where}")
    if local.lower() in ANIMATIONS and "href" in attrs.get("attributeName", attrs.get("attributename", "")).lower():
        out.append(f"<{local}> animating href in {where}")
    return out

symlinks = []
for d, ds, fs in os.walk("."):
    ds[:] = [x for x in ds if not (d == "." and x == ".git")]
    symlinks += [os.path.normpath(os.path.join(d, x)) for x in ds + fs if os.path.islink(os.path.join(d, x))]
problems += [f"{l}: symlink in the working tree" for l in sorted(symlinks)]
dirs = sorted({os.path.normpath(os.path.join(d, x)) for top in published if os.path.isdir(top) for d, ds, fs in os.walk(top) for x in ds} | {t for t in published if os.path.isdir(t)})
problems += [f"{f}: published path is not all lowercase" for f in dirs + files if f != f.lower()]
manifest = {}
for n, line in enumerate(open("scripts/manifest.txt"), 1):
    digest, sep, path = line.rstrip("\n").partition("  ")
    if not sep or len(digest) != 64 or path in manifest:
        problems.append(f"scripts/manifest.txt:{n}: malformed or duplicate line"); continue
    manifest[path] = digest
if list(manifest) != sorted(manifest):
    problems.append("scripts/manifest.txt: entries are not sorted by path; run make manifest")
MANIFEST_EXTENSIONS = {".css", ".js", ".svg", ".md", ".jpg", ".png"}
RASTER_MAGIC = {".jpg": b"\xff\xd8\xff", ".png": b"\x89PNG\r\n\x1a\n"}
MANIFEST_BARE_NAMES = {"license", "version"}
for path in manifest:
    base = os.path.basename(path)
    ext = os.path.splitext(base)[1]
    if ext not in MANIFEST_EXTENSIONS and not (ext == "" and base in MANIFEST_BARE_NAMES):
        problems.append(f"{path}: manifest entry type is not one of {', '.join(sorted(MANIFEST_EXTENSIONS))} or an extensionless license/version")
    elif ext in RASTER_MAGIC and os.path.isfile(path) and not open(path, "rb").read(8).startswith(RASTER_MAGIC[ext]):
        problems.append(f"{path}: content is not a {ext[1:].upper()} image")
verified = 0
for path, digest in manifest.items():
    if path not in files or not os.path.isfile(path) or os.path.islink(path):
        problems.append(f"{path}: listed in scripts/manifest.txt but not a published regular file")
    elif sha256(open(path, "rb").read()).hexdigest() != digest:
        problems.append(f"{path}: sha256 differs from scripts/manifest.txt")
    else:
        verified += 1
problems += [f"{f}: published but neither an .html page nor listed in scripts/manifest.txt" for f in files if not f.endswith(".html") and f not in manifest]
allowed_scripts = {p for p in manifest if p.endswith(".js")}

svgs = svg_elements = 0
for f in files:
    if f.lower().endswith(".svg") and os.path.isfile(f):
        svgs += 1
        raw = open(f, encoding="utf-8").read()
        found = [why for rx, why in SVG_REJECTS if rx.search(raw)]
        problems += [f"{f}: SVG has {why}" for why in found]
        if "<!DOCTYPE>" in found or "<!ENTITY>" in found:
            continue
        try:
            root = ET.fromstring(raw)
        except ET.ParseError as e:
            problems.append(f"{f}: SVG does not parse as XML: {e}"); continue
        for el in root.iter():
            svg_elements += 1
            local = split(el.tag)[1]
            attrs = {split(k)[1]: v for k, v in el.attrib.items()}
            problems += [f"{f}: {p}" for p in foreign_checks(local, attrs, "an SVG file")]
            for k, v in attrs.items():
                if k.lower().startswith("on"):
                    problems.append(f"{f}: {k} attribute on <{local}>")
                if is_javascript_url(v):
                    problems.append(f"{f}: javascript: URL in {k} on <{local}>")
                if k == "href" and not v.startswith("#"):
                    problems.append(f"{f}: href {v} on <{local}> is not a same-document #fragment")

pages = sorted(os.path.normpath(os.path.join(d, f)) for d, ds, fs in os.walk(".") if ".git" not in d.split(os.sep) for f in fs if f.endswith(".html"))
page_text = {}
TEXT_BREAKS = {"p", "li", "dt", "dd", "h1", "h2", "h3", "h4", "h5", "h6", "td", "th", "tr", "div", "pre", "br", "blockquote", "section", "article", "figcaption"}
QUOTES = str.maketrans({"\u2018": "'", "\u2019": "'", "\u201c": '"', "\u201d": '"'})

def squash(parts):
    return " ".join("".join(parts).translate(QUOTES).split())
raw_csp = tree_csp = parsed = elements = attrs_seen = scripts = embeds = bases = foreign = 0
internal = external = anchors = 0
for page in pages:
    text = open(page, encoding="utf-8").read()
    if CSP_HEAD.match(text):
        raw_csp += 1
    else:
        problems.append(f"{page}: raw text does not open with <!doctype html> and the canonical Content-Security-Policy meta")
    problems += [f"{page}: {why}" for rx, why in HTML_REJECTS if rx.search(text)]
    parser = html5lib.HTMLParser(tree=html5lib.getTreeBuilder("etree"), namespaceHTMLElements=True)
    doc = parser.parse(text)
    parsed += 1
    for el in doc.iter():
        if isinstance(el.tag, str) and split(el.tag)[1] in TEXT_BREAKS:
            el.tail = " " + (el.tail or "")
    page_text[page] = squash(doc.itertext())
    problems += [f"{page}: HTML parse error {code} at line {line} col {col}" for (line, col), code, _ in parser.errors if code not in BENIGN_ERRORS]
    head = doc.find(f"{{{XHTML}}}head")
    kids = list(head) if head is not None else []
    if kids and split(kids[0].tag) == (XHTML, "meta") and dict(kids[0].attrib) == {"charset": "utf-8"}:
        kids = kids[1:]
    first = kids[0] if kids else None
    if first is not None and split(first.tag) == (XHTML, "meta") and set(first.attrib) == {"http-equiv", "content"} and first.get("http-equiv").lower() == "content-security-policy" and first.get("content") == CSP:
        tree_csp += 1
    else:
        problems.append(f"{page}: parsed tree's first element in <head> (after an optional <meta charset=\"utf-8\">) is not the canonical Content-Security-Policy meta")
    for el in doc.iter():
        if not isinstance(el.tag, str):
            continue
        elements += 1
        ns, local = split(el.tag)
        attrs = {}
        for k, v in el.attrib.items():
            attrs[split(k)[1]] = v
        where = FOREIGN.get(ns)
        for k, v in el.attrib.items():
            attrs_seen += 1
            kl = split(k)[1].lower()
            if kl.startswith("on"):
                problems.append(f"{page}: {split(k)[1]} attribute on <{local}>")
            if is_javascript_url(v):
                problems.append(f"{page}: javascript: URL in {split(k)[1]} on <{local}>")
            if kl == "http-equiv" and (el is not first or v.lower() != "content-security-policy"):
                problems.append(f"{page}: http-equiv={v!r} on <{local}> other than the one canonical CSP meta")
        if where:
            foreign += 1
            problems += [f"{page}: {p}" for p in foreign_checks(local, attrs, where)]
            continue
        if local == "script":
            scripts += 1
            src = attrs.get("src", "")
            s = urlsplit(src)
            target = os.path.normpath(os.path.join(os.path.dirname(page), unquote(s.path))) if s.path else ""
            if (el.text or "").strip() or len(el):
                problems.append(f"{page}: script with inline text")
            if not src:
                problems.append(f"{page}: script without src")
            elif s.scheme or s.netloc:
                problems.append(f"{page}: external script {src}")
            elif target not in allowed_scripts:
                problems.append(f"{page}: script {src} is not a .js file listed in scripts/manifest.txt")
        if local in EMBEDS:
            embeds += 1
            problems.append(f"{page}: <{local}>")
        if local == "noscript":
            problems.append(f"{page}: <noscript>")
        if local == "base":
            bases += 1
            if page != "404.html" or attrs != BASE_404:
                problems.append(f"{page}: <base> outside the exact one in 404.html")
        for k in LINK_ATTRS & attrs.keys():
            v = attrs[k]
            if not v:
                continue
            for u in ([p.split()[0] for p in v.split(",") if p.strip()] if k == "srcset" else [v.strip()]):
                s = urlsplit(u)
                if s.scheme or s.netloc:
                    external += 1; continue
                if not s.path:
                    anchors += 1; continue
                if s.path.startswith("/"):
                    problems.append(f"{page}: root-absolute URL {u}"); continue
                internal += 1
                target = os.path.normpath(os.path.join(os.path.dirname(page), unquote(s.path)))
                if os.path.isdir(target):
                    target = os.path.normpath(os.path.join(target, "index.html"))
                if not os.path.isfile(target):
                    problems.append(f"{page}: broken link {u} (no file {target})"); continue
                if target.split(os.sep)[0] not in published:
                    problems.append(f"{page}: link {u} points at {target}, which scripts/published.txt does not deploy")
# The prompt has one home: start.md, shown once on start/index.html. Any other page links to it.
PROMPT, PROMPT_PAGE = "start/start.md", "start/index.html"
prompt_md = re.sub(r"```.*?```", " ", open(PROMPT, encoding="utf-8").read(), flags=re.S)
prompt_md = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", prompt_md)
prompt_md = re.sub(r"^\s*(?:#+|[-*]|\d+\.)\s+", "", prompt_md, flags=re.M)
prompt_md = squash(re.sub(r"<(https?://[^>\s]+)>", r"\1", prompt_md).replace("`", "").replace("**", ""))
quotable = [q for q in re.split(r"(?<=[.!?:])\s+", prompt_md) if len(q) >= 60]
for page, body in page_text.items():
    if page != PROMPT_PAGE:
        problems += [f"{page}: quotes {PROMPT}: {q[:70]}..." for q in quotable if q in body]
# Every page carries a link-preview card: og:image and twitter:image name the same deployed .jpg or .png by its absolute site URL.
SITE = "https://urzuahq.github.io/"
cards = 0
for page in pages:
    text = open(page, encoding="utf-8").read()
    imgs = {k: re.findall(rf'<meta (?:property|name)="{k}" content="([^"]*)">', text) for k in ("og:image", "twitter:image", "og:title", "twitter:card")}
    if not all(len(v) == 1 for v in imgs.values()):
        problems.append(f"{page}: needs exactly one og:image, twitter:image, og:title and twitter:card meta (run brand/og.py)"); continue
    img = imgs["og:image"][0]
    if imgs["twitter:image"][0] != img or imgs["twitter:card"][0] != "summary_large_image":
        problems.append(f"{page}: twitter:image must equal og:image and twitter:card must be summary_large_image"); continue
    rel = img[len(SITE):] if img.startswith(SITE) else ""
    if not rel.endswith((".jpg", ".png")) or rel not in manifest:
        problems.append(f"{page}: og:image {img} is not a deployed .jpg or .png under {SITE}"); continue
    cards += 1
print(f"pages with a preview card: {cards} of {len(pages)}")
print(f"examined {len(pages)} html files: {', '.join(pages)}")
print(f"internal links and assets checked: {internal}; external skipped: {external}; same-page anchors skipped: {anchors}")
print(f"published.txt lines: {len(published)}; published files walked: {len(files)}; manifest entries verified: {verified} of {len(manifest)}; symlinks found: {len(symlinks)}; svg files scanned and XML-parsed: {svgs} ({svg_elements} elements)")
print(f"pages parsed with html5lib {html5lib.__version__}: {parsed}; CSP prefix raw: {raw_csp} of {len(pages)}, tree: {tree_csp} of {len(pages)}; elements: {elements}; attributes checked for handlers, javascript: and http-equiv: {attrs_seen}; script tags: {scripts}; svg/math elements: {foreign}; embeds: {embeds}; base tags: {bases}")
print(f"{PROMPT} sentences of 60 characters or more: {len(quotable)}; pages checked for quoting them: {len(page_text) - (PROMPT_PAGE in page_text)}")
if problems:
    print(f"FAIL: {len(problems)} problem(s)")
    for q in problems: print("  " + q)
    sys.exit(1)
print("OK")
PY
