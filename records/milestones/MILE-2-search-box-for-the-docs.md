---
Stable-Id: 01M8MP7AZ53Y6NCZ8CMJVF4XXV
Status: Done
Implements: ADR-1
Realized-by: code:assets/search.js, code:scripts/docs.py
---
# 2 — Search box for the docs

## What

Add a client-side search box to the docs pages under docs/<tool>/.

## Why

ADR-1 defers search. The maintainer's instruction, relayed by the org coordinator on 2026-11-29: "skip it for now ... a future milestone". Docs grow with each tool, and a reader needs a way to find a page without browsing.

## Done means

- A search box on the docs pages finds pages by their text without a server.
- The search script is a listed .js file in scripts/manifest.txt and runs under the site's CSP with no inline script or style.
- `make ci` passes with the search added, and scripts/check.sh is not loosened to allow it.

> **Revision log**
>
> | Date | Change | Class |
> |---|---|---|
> | 2026-11-29 | Initial record. | **structural** |
> | 2026-12-07 | Realized-by: every docs page has a search box. assets/search.js searches docs/search-index.js, which scripts/docs.py generates from the full text of every docs page; `--check` compares it, so drift fails. Both files are listed in scripts/manifest.txt, run under the existing CSP with no inline script or style, and scripts/check.sh is unchanged. Tested in headless Chromium: "waiver" on docs/, docs/urzua/ and docs/guardrails/ lists results whose links resolve. | **evidence** |
