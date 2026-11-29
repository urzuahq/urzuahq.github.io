---
Stable-Id: 01M8MP7BDRQ1DPQCB7SKX8G7ZY
Status: Planned
Implements:
---
# 3 — Serve security headers from a host that sets them

## What

Serve the site from a host that sets response headers, and send Content-Security-Policy and X-Content-Type-Options: nosniff as headers.

## Why

GitHub Pages cannot set response headers. The site relies on a CSP meta tag and on the doctype prefix check in scripts/check.sh to keep a page from being read as script. A host that sets headers removes that dependency on meta placement. On 2026-11-29, by the org status page (decision 341), the maintainer decided "not now, file a milestone"; this is that milestone and nothing in it is started.

## Done means

- The site is served from a host that sends Content-Security-Policy and X-Content-Type-Options: nosniff as response headers.
- A request to the live site shows both headers.
- scripts/check.sh no longer depends on the meta placement or the doctype prefix for these protections, or a record states why it still does.

> **Revision log**
>
> | Date | Change | Class |
> |---|---|---|
> | 2026-11-29 | Initial record. | **structural** |
