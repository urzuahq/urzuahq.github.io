# urzuahq site

The public site for the urzuahq organisation, served from GitHub Pages at <https://urzuahq.github.io/>. Plain HTML and CSS: no build step, no framework. The only JavaScript is the vendored highlighter and a copy button for code blocks.

## Layout

- `index.html`: landing page.
- `start/`: the setup prompt for coding agents, as a page (`index.html`) and as the raw Markdown an agent fetches (`start.md`).
- `blog/`: the blog index and one directory per post.
- `404.html`: the not-found page.
- `assets/site.css`: the one stylesheet, light and dark through `prefers-color-scheme`. `assets/code.js`: adds a copy button to each code block. `assets/vendor/prism/`: Prism 1.29.0 (MIT), upstream minified files with their licence, never edited by hand; `scripts/manifest.txt` pins their hashes with every other published non-html file and `scripts/check.sh` verifies them (`make manifest` rewrites it). `assets/` also holds the marks and lockups.

The header and footer are repeated by hand in every page; change all of them together. All internal URLs are relative so the site works at a domain root and under a sub-path. `404.html` is the one exception: it is served from any depth, so it sets a `<base>` to the site root.

## Preview

```sh
python3 -m http.server 8000
```

Then open <http://localhost:8000/>.

## Check

```sh
pip install --require-hashes --no-deps -r scripts/requirements.txt  # into a virtualenv
scripts/check.sh
```

Fails on a `scripts/published.txt` line that is not a plain lowercase top-level name, a published non-html file that is missing from or differs from `scripts/manifest.txt`, a listed file that is missing, a symlink, an upper-case published path, a page whose raw text or html5lib parse tree does not open with the canonical Content-Security-Policy meta, any other `http-equiv`, an inline or unlisted script, script or `href` animation in SVG, event handlers, `javascript:` URLs, frames and embeds, a stray `<base>`, an HTML parse error, an unsafe SVG file, a broken internal link, a missing asset or any root-absolute `href="/` or `src="/` URL, and prints the files, links and elements it examined. It fails, rather than skipping, when html5lib is not installed.

## CI and deploy

- `make ci` runs `scripts/check.sh`. It also fails when a top-level path holding HTML is missing from `scripts/published.txt`, the one list of what is deployed.
- `.github/workflows/ci.yml` installs the hash-pinned html5lib, runs `make ci` and lints the workflows.
- `.github/workflows/pages.yml` runs the check, copies the paths in `scripts/published.txt` into `_site`, fails if `_site` differs from `scripts/check.sh --list-published`, and deploys it to GitHub Pages on push to `main`.
- `.garita/config.yaml` sorts each change into a risk class: site content is routine, the site's own code and the ordinary workflows are guarded, and the workflows named `pages`, `*release*`, `*publish*` or `*deploy*`, `.garita/**`, `.urzua/config.yaml`, CODEOWNERS, the gate CI runs (`Makefile`, `scripts/check.sh`) and the publish list are protected (decisions 2607, 4104 and 4749).
- `.github/CODEOWNERS` names what the maintainer always reviews: the same protected paths. The ruleset on `main` requires their review before such a change merges; everything else merges once CI is green and a second agent has reviewed the exact head.

## Records

Decision records live in `records/adr/` and milestones in `records/milestones/`, checked by urzua against `.urzua/config.yaml` locally and in CI.
Create one with `urzua new adr "Title"` or `urzua new milestone "Title"`, never by hand.
Only the maintainer accepts, rejects or supersedes an ADR; agents draft them.
