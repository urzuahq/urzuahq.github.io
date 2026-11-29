#!/bin/sh
# With --write-manifest, rewrites scripts/manifest.txt from the published files and checks nothing. Otherwise fails on a symlink anywhere in the working tree, a published path that is not all lowercase, a published file that is neither an .html page nor listed with its sha256 in scripts/manifest.txt, a listed file that is missing or differs, html outside scripts/published.txt, an html page that does not open with the canonical Content-Security-Policy meta, a short comment, a meta refresh, a noscript, an SVG animation of href, an SVG file with script (namespace-prefixed included), handlers, foreignObject, javascript:, entities or off-site href, a root-absolute URL, a broken internal link, a missing asset, a link to a file that is not deployed, a script that is inline, external or not on the allowed list, or an event-handler attribute, a duplicated attribute, a javascript: URL, a base other than the one in 404.html, or an iframe, frame, frameset, object, embed or portal, and reports what it examined.
set -eu
cd "$(dirname "$0")/.."
if [ "${1:-}" = "--write-manifest" ]; then
  exec python3 -I - <<'PY'
import os
from hashlib import sha256
out = []
for top in open("scripts/published.txt").read().split():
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
unlisted=$(find . -path ./.git -prune -o -name '*.html' -print | cut -d/ -f2 | sort -u | while read -r top; do grep -qxF -- "$top" scripts/published.txt || echo "$top"; done)
if [ -n "$unlisted" ]; then
  echo "FAIL: html outside scripts/published.txt, so it would not be deployed:"
  echo "$unlisted" | sed 's/^/  /'
  exit 1
fi
exec python3 -I - <<'PY'
import os, re, sys
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote

ATTRS = {"href", "src", "srcset", "poster"}

EMBEDS = {"iframe", "frame", "frameset", "object", "embed", "portal"}
URL_ATTRS = {"href", "src", "action", "formaction", "xlink:href", "poster", "srcset", "data", "cite", "background", "longdesc", "manifest", "ping", "codebase"}
BASE_404 = [("href", "https://urzuahq.github.io/")]
CSP = "default-src 'self'; script-src 'self'; style-src 'self' https://fonts.googleapis.com; font-src https://fonts.gstatic.com; img-src 'self'; object-src 'none'; base-uri 'self'; frame-src 'none'; form-action 'none'"
CSP_HEAD = re.compile(r'(?i:<!doctype html>)\s*(?i:<html(?: lang="[a-z-]+")?>)\s*(?i:<head>)\s*(?:(?i:<meta charset="utf-8">)\s*)?' + re.escape(f'<meta http-equiv="Content-Security-Policy" content="{CSP}">'))
HTML_REJECTS = [
    (re.compile(r"<!---?>", re.I), "short comment <!--> or <!--->"),
    (re.compile(r"http-equiv\s*=\s*[\"']?\s*refresh", re.I), "meta refresh"),
    (re.compile(r"<noscript", re.I), "<noscript>"),
    (re.compile(r"<(?:set|animate\w*)\b[^>]*attributename\s*=\s*[\"']?\s*(?:xlink:)?href", re.I), "SVG animation of href"),
]
SVG_REJECTS = [
    (re.compile(r"<(?:[\w.-]+:)?script", re.I), "<script>"),
    (re.compile(r"\son\w+\s*=", re.I), "event-handler attribute"),
    (re.compile(r"<(?:[\w.-]+:)?foreignobject", re.I), "<foreignObject>"),
    (re.compile(r"javascript:", re.I), "javascript:"),
    (re.compile(r"href\s*=\s*(?![\"']?#)", re.I), "href that is not a same-document #fragment"),
    (re.compile(r"<!entity", re.I), "<!ENTITY>"),
]

def is_javascript_url(v):
    return "".join(c for c in v if ord(c) > 0x20 and ord(c) != 0x7f).lower().startswith("javascript:")

class Collect(HTMLParser):
    def __init__(self, page):
        super().__init__()
        self.page = page
        self.urls = []
        self.scripts = []
        self.active = []
        self.attrs = 0
        self.embeds = 0
        self.bases = 0
        self.js_urls = 0
    def handle_starttag(self, tag, attrs):
        names = [k for k, v in attrs]
        for k in sorted({k for k in names if names.count(k) > 1}):
            self.active.append(f"duplicate {k} attribute on <{tag}>")
        if tag == "script":
            self.scripts.append(dict(attrs).get("src") or "")
        if tag in EMBEDS:
            self.embeds += 1
            self.active.append(f"<{tag}>")
        if tag == "base":
            self.bases += 1
            if os.path.normpath(self.page) != "404.html" or attrs != BASE_404:
                self.active.append("<base> outside the exact one in 404.html")
        for k, v in attrs:
            self.attrs += 1
            if k.startswith("on"):
                self.active.append(f"{k} attribute on <{tag}>")
            if k in URL_ATTRS and v:
                self.js_urls += 1
                if is_javascript_url(v):
                    self.active.append(f"javascript: URL in {k} on <{tag}>")
            if k in ATTRS and v:
                if k == "srcset":
                    self.urls += [p.split()[0] for p in v.split(",") if p.strip()]
                else:
                    self.urls.append(v.strip())

from hashlib import sha256
symlinks = []
for d, ds, fs in os.walk("."):
    ds[:] = [x for x in ds if not (d == "." and x == ".git")]
    symlinks += [os.path.normpath(os.path.join(d, x)) for x in ds + fs if os.path.islink(os.path.join(d, x))]
problems = [f"{l}: symlink in the working tree" for l in sorted(symlinks)]
published = open("scripts/published.txt").read().split()
for top in published:
    if os.sep in top or top.startswith(".") or not os.path.lexists(top):
        problems.append(f"scripts/published.txt: {top} is not an existing top-level path")
files = sorted(os.path.normpath(os.path.join(d, f)) for top in published if os.path.lexists(top) for d, ds, fs in (os.walk(top) if os.path.isdir(top) else [(".", [], [top])]) for f in ds + fs if not os.path.isdir(os.path.join(d, f)) or os.path.islink(os.path.join(d, f)))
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
scripts = attrs = embeds = bases = js_urls = 0
pages = sorted(os.path.normpath(os.path.join(d, f)) for d, ds, fs in os.walk(".") if ".git" not in d.split(os.sep) for f in fs if f.endswith(".html"))
internal, external, anchors = 0, 0, 0
svgs = 0
for f in files:
    if f.lower().endswith(".svg") and os.path.isfile(f):
        svgs += 1
        raw = open(f, encoding="utf-8").read()
        problems += [f"{f}: SVG has {why}" for rx, why in SVG_REJECTS if rx.search(raw)]
csp_pages = 0
for page in pages:
    text = open(page, encoding="utf-8").read()
    if CSP_HEAD.match(text):
        csp_pages += 1
    else:
        problems.append(f"{page}: does not open with the canonical Content-Security-Policy meta")
    problems += [f"{page}: {why}" for rx, why in HTML_REJECTS if rx.search(text)]
    p = Collect(page); p.feed(text)
    attrs += p.attrs; embeds += p.embeds; bases += p.bases; js_urls += p.js_urls
    problems += [f"{page}: {a}" for a in p.active]
    for src in p.scripts:
        scripts += 1
        s = urlsplit(src)
        local = os.path.normpath(os.path.join(os.path.dirname(page), unquote(s.path))) if s.path else ""
        if not src:
            problems.append(f"{page}: inline script")
        elif s.scheme or s.netloc:
            problems.append(f"{page}: external script {src}")
        elif local not in allowed_scripts:
            problems.append(f"{page}: script {src} is not a .js file listed in scripts/manifest.txt")
    for u in p.urls:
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
            problems.append(f"{page}: link {u} points at {target}, which scripts/published.txt does not deploy"); continue
print(f"examined {len(pages)} html files: {', '.join(pages)}")
print(f"internal links and assets checked: {internal}; external skipped: {external}; same-page anchors skipped: {anchors}")
print(f"published files walked: {len(files)}; manifest entries verified: {verified} of {len(manifest)}; html pages CSP-checked: {csp_pages} of {len(pages)}; symlinks found: {len(symlinks)}; svg files scanned: {svgs}")
print(f"script tags: {scripts}; attributes checked for event handlers and duplicates: {attrs}; url attributes checked for javascript: {js_urls}; embeds: {embeds}; base tags: {bases}")
if problems:
    print(f"FAIL: {len(problems)} problem(s)")
    for q in problems: print("  " + q)
    sys.exit(1)
print("OK")
PY
