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
scripts/check.sh
```

Fails on a published non-html file that is missing from or differs from `scripts/manifest.txt`, a listed file that is missing, a symlink, an upper-case published path, on a broken internal link, a missing asset or any root-absolute `href="/` or `src="/` URL, and prints the files and links it examined.

## CI and deploy

- `make ci` runs `scripts/check.sh`. It also fails when a top-level path holding HTML is missing from `scripts/published.txt`, the one list of what is deployed.
- `.github/workflows/ci.yml` runs `make ci` and lints the workflows.
- `.github/workflows/pages.yml` copies the paths in `scripts/published.txt` into `_site` and deploys it to GitHub Pages on push to `main`.
- `.garita/config.yaml` sets who merges: site content needs no person; workflows, scripts, `Makefile`, `CLAUDE.md` and the garita config need one.
