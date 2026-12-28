# Agent instructions

The public site for the urzuahq organisation, served from GitHub Pages. Plain HTML and CSS: no build step, no framework, no JavaScript beyond the vendored highlighter (`assets/vendor/prism/`, never edited by hand) and `assets/code.js`. `README.md` has the layout.

## Working here

- Use relative URLs only. The one exception is `404.html`, which keeps its `<base>`.
- The header and footer are repeated by hand in every page; change all of them together.
- Run `make ci` before pushing. It needs the pinned html5lib: `pip install --require-hashes --no-deps -r scripts/requirements.txt` into a virtualenv (CI does the same); without it the check fails rather than skipping. It runs `scripts/check.sh`, which publishes only what is listed: every line of `scripts/published.txt` must be a plain lowercase top-level name matching `^[a-z0-9][a-z0-9._-]*$` (no blank lines, quotes, slashes or leading dot), every file under those paths (walked the way `pages.yml` copies it) must be an `.html` page or a `<sha256>  <path>` line in `scripts/manifest.txt`, and every listed file must exist with that hash. It also fails on any symlink in the working tree, any published path with an upper-case letter, and html outside `scripts/published.txt`, then runs the link, asset and script checks. Only `.js` files in the manifest may be loaded as scripts. `pages.yml` compares the assembled `_site` with `scripts/check.sh --list-published` and refuses to deploy on any difference.
- After adding, removing or changing any published file that is not an `.html` page (extensionless files included), run `make manifest` and commit `scripts/manifest.txt`. CI never writes it. New `.html` pages need no manifest entry.
- Every page opens with `<!doctype html>`, `<html lang>`, `<head>`, `<meta charset>` and then the Content-Security-Policy meta, exactly as `CSP` in `scripts/check.sh` spells it, separated only by ASCII whitespace. The check tests this twice: on the raw text, which also keeps a page from being read as script since Pages sends no `nosniff`, and on the html5lib (WHATWG) parse tree, where the CSP meta must be the first element of `<head>` after the charset. No inline `style` attributes or `<style>` (the policy blocks them): add a class to `assets/site.css`.
- On the parse tree the check rejects any `http-equiv` other than that one CSP meta, a script that is inline or not a listed `.js`, any script, `foreignObject` or `href` animation in SVG or MathML, `on*` handlers, `javascript:` URLs (after entity decoding and the browser's stripping), iframe, frame, frameset, object, embed, portal, `<noscript>`, a `<base>` other than 404.html's, and any HTML parse error except a bare `&` in a URL. The raw text is also checked for `<!-->`/`<!--->` and `<noscript>`. Every published SVG is scanned as text and parsed as XML for doctype, entities, script, handlers, `foreignObject`, `href` animation, `javascript:` and non-fragment `href` (a namespace-prefixed `<s:script>` included).
- A new page directory goes in `scripts/published.txt`, or it is not deployed.
- Every change is a pull request from a fresh branch off `origin/main`. Never commit to `main`, never force-push.
- Who merges: garita's `protected` class (`Makefile`, `scripts/check.sh`, `scripts/published.txt`, CODEOWNERS, `.garita/**`, `.urzua/config.yaml`, and the workflows named `pages`, `*release*`, `*publish*` or `*deploy*`) and urzua's path gate (the same list) need the maintainer's approval. The `routine` and `guarded` classes, every other workflow included, need none: they merge once every required check is green and an independent agent review of that head is clean. `.garita/config.yaml`, `.github/CODEOWNERS` and `.urzua/config.yaml` hold these rules.

## Wording

- urzua and garita are written lowercase, also at the start of a sentence.
- Records with urzua are the governance plane. garita alone is the control plane. Systems 0, 1 and 2 are the checks it runs.
- Name no outside repository, organisation, client or project.

@AGENTS.md
