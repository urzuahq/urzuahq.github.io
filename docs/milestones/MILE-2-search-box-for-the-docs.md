---
Stable-Id: 01M8MP7AZ53Y6NCZ8CMJVF4XXV
Status: Planned
Implements: ADR-1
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
