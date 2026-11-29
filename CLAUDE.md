# Agent instructions

The public site for the urzuahq organisation, served from GitHub Pages. Plain HTML and CSS: no build step, no framework, no JavaScript beyond the vendored highlighter (`assets/vendor/prism/`, never edited by hand, hashes in `SHA256SUMS`) and `assets/code.js`. `README.md` has the layout.

## Working here

- Use relative URLs only. The one exception is `404.html`, which keeps its `<base>`.
- The header and footer are repeated by hand in every page; change all of them together.
- Run `make ci` before pushing. It runs `scripts/check.sh`: vendored-file hash check, link and asset check, plus a guard that every top-level path with HTML is listed in `scripts/published.txt`.
- Every page opens with `<!doctype html>`, `<html lang>`, `<head>`, `<meta charset>` and then the Content-Security-Policy meta, exactly as `CSP` in `scripts/check.sh` spells it; the check fails a page that differs. No inline `style` attributes or `<style>` (the policy blocks them): add a class to `assets/site.css`.
- The check also reads the raw text, independent of its HTML parser: it rejects `<!-->`/`<!--->`, a meta refresh, `<noscript>` and SVG animation of `href` in pages, scans every published SVG for script, handlers, `foreignObject`, `javascript:`, entities and non-fragment `href`, and allows only `.html`, `.css`, `.js`, `.svg` and `.md` files (plus the vendored licence, version and sums) under published paths.
- A new page directory goes in `scripts/published.txt`, or it is not deployed.
- Every change is a pull request from a fresh branch off `origin/main`. Never commit to `main`, never force-push.
- `.garita/config.yaml` decides who merges: the landing page, blog and assets are `routine` (no person needed); the setup prompt under `start/`, the page scripts (`assets/code.js`, `assets/vendor/`), the workflows, scripts, Makefile, `CLAUDE.md` and the garita config are `guarded` and need a person's approval.

## Wording

- urzua and garita are written lowercase, also at the start of a sentence.
- Records with urzua are the governance plane. garita alone is the control plane. Systems 0, 1 and 2 are the checks it runs.
- Name no outside repository, organisation, client or project.
