#!/bin/sh
# Fails on a vendored file that differs from, is missing from or is not listed in its SHA256SUMS, html outside scripts/published.txt, a root-absolute URL, a broken internal link, a missing asset, a link to a file that is not deployed a script that is inline, external or not on the allowed list, or an event-handler attribute, a duplicated attribute, a javascript: URL, a base other than the one in 404.html, or an iframe, frame, frameset, object, embed or portal, and reports what it examined.
set -eu
cd "$(dirname "$0")/.."
vendor=assets/vendor/prism
if ! (cd "$vendor" && sha256sum --check --strict --quiet SHA256SUMS); then
  echo "FAIL: a vendored file differs from or is missing from $vendor/SHA256SUMS"
  exit 1
fi
extra=$(cd "$vendor" && find . -type f ! -name SHA256SUMS | sed 's|^\./||' | sort | while read -r f; do grep -qF -- "  $f" SHA256SUMS || echo "$f"; done)
if [ -n "$extra" ]; then
  echo "FAIL: files in $vendor not listed in SHA256SUMS:"
  echo "$extra" | sed 's/^/  /'
  exit 1
fi
echo "vendored files verified against $vendor/SHA256SUMS: $(wc -l < "$vendor/SHA256SUMS" | tr -d ' ')"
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

def is_javascript_url(v):
    return "".join(c for c in v if ord(c) > 0x20 and ord(c) != 0x7f).lower().startswith("javascript:")

class Collect(HTMLParser):
    def __init__(self, page):
        super().__init__()
        self.page = page
        self.urls = []
        self.scripts = []
        self.active = []
        self.handlers = 0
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
            self.handlers += 1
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

published = set(open("scripts/published.txt").read().split())
allowed_scripts = {"assets/code.js"} | {"assets/vendor/prism/" + l.split()[1] for l in open("assets/vendor/prism/SHA256SUMS") if l.strip() and l.split()[1].endswith(".js")}
scripts = handlers = embeds = bases = js_urls = 0
pages = sorted(os.path.join(d, f) for d, ds, fs in os.walk(".") if ".git" not in d.split(os.sep) for f in fs if f.endswith(".html"))
problems, internal, external, anchors = [], 0, 0, 0
for page in pages:
    text = open(page, encoding="utf-8").read()
    p = Collect(page); p.feed(text)
    handlers += p.handlers; embeds += p.embeds; bases += p.bases; js_urls += p.js_urls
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
            problems.append(f"{page}: script {src} is neither assets/code.js nor listed in assets/vendor/prism/SHA256SUMS")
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
print(f"scripts: {scripts} examined, handlers: {handlers} attrs examined, embeds: {embeds}, base: {bases}, javascript-urls: {js_urls} attrs examined")
if problems:
    print(f"FAIL: {len(problems)} problem(s)")
    for q in problems: print("  " + q)
    sys.exit(1)
print("OK")
PY
