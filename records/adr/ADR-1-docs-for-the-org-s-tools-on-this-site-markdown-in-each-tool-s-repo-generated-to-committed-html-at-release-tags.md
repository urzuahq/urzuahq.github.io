---
Stable-Id: 01M8MP77JSKRHHGFHPT1N4Z0JD
Status: Accepted
Date: 2026-11-29
Author: brand domain agent, drafted for beauwilliams
Deciders: beauwilliams
---
# 1 — Docs for the org's tools on this site: Markdown in each tool's repo, generated to committed HTML at release tags


## Context

The maintainer wants docs for urzuahq's tools on this site, under /docs/<tool>/, for the latest release of each tool only.

The site is static, hand-written HTML on GitHub Pages behind a strict publish gate. scripts/check.sh checks a manifest of non-html files, a Content-Security-Policy meta on every page, and an html5lib parse-tree check. The gate assumes committed files.

Tool docs change with each release. Pages copied by hand drift from the tool they describe. urzua already plans public docs in its own repository: https://github.com/urzuahq/urzua/blob/main/docs/milestones/MILE-70-ship-public-facing-user-documentation-as-the-project-is-built.md

## Options considered

| Option | Pros | Cons |
|---|---|---|
| A. Hand-written HTML on the site | No new code. Fits the gate as it is. | Drifts from the tool. Duplicates work: docs are written once in the tool repo and again here. |
| B. Markdown in each tool's repo, generated to committed HTML at release tags, with a drift check | Docs live next to the code they describe. Generated HTML is committed, so the gate checks real files. Drift fails CI. | Needs a generator and a Markdown library on the site. A docs change needs a tool release. |
| C. A site generator or build step at deploy | Least committed output. | Adds a deploy-time build and a dependency surface to a site whose gate assumes committed files. The gate would check source, not what is served. |

## Decision

Proposed, not decided: option B. Once accepted, the following becomes true.

- The site uses one pinned Markdown library, vendored or hash-pinned the way html5lib is.
- Each page is built from an explicit per-page allowlist of source files.
- scripts/docs-pins.txt records, for each tool, the release tag and the sha256 of the source.
- `make ci` reruns the generator and fails on any difference from the committed HTML (drift).
- A coverage check requires a page for every command a tool's `describe` lists, and reports how many commands it examined.
- Code is highlighted at runtime by the site's vendored Prism. The generator only emits `<pre><code class="language-x">`.
- Generated pages carry the site's CSP meta and pass the existing gate unchanged.
- Each tool's domain writes its docs in its own repo. The brand domain bumps the pins on the site; scripts/ is protected in garita, so each bump needs a person's approval.
- A domain may open a site PR under docs/<tool>/ only for a page that has no home in a tool repo.
- The records move out of docs/: the adr and milestone directories become records/adr and records/milestones. Serving /docs/ means adding `docs` to scripts/published.txt, which takes top-level names only, so everything under docs/ is deployed; records there would be published and would each need a manifest entry. After the move, docs/ holds only generated pages.

## Amendment (2027-01-01): the decision is made, and who approves a docs bump

- **The decision is made.** The Decision section opens with "Proposed, not decided", as it was written on 2026-11-29. The record moved to Accepted on 2026-12-02 (see the revision log), so option B is the decision and its list applies.
- **A docs bump is no longer a protected change.** The Decision and Consequences sections say that scripts/ is protected, so each bump and each change to the generator needs a person's approval. Since 2026-12-10 (https://github.com/urzuahq/urzuahq.github.io/pull/48, merged by the maintainer) the generator, the pins, the manifest and the generated pages are in garita's `guarded` class, which asks for no person's approval, only green checks and an independent review. scripts/check.sh and scripts/published.txt are still protected. `.garita/config.yaml` holds the current rule; this record does not.

## Consequences

Good:

- Generated HTML is committed, so the gate checks the files that are served.
- Docs are written once, next to the code, and drift fails CI.
- The site keeps its no-build deploy.

Bad:

- A docs change needs a tool release.
- The generator and its library are new code under scripts/, a protected path, so each change there needs a person's approval.
- Search is deferred to a later milestone.
- Moving the records changes the adr and milestone `dir` in .urzua/config.yaml, a protected path the maintainer edits, and renames every record file once.

> **Revision log**
>
> | Date | Change | Class |
> |---|---|---|
> | 2026-11-29 | Initial record. | **structural** |
> | 2026-12-02 | Recorded as approved in an agent session, not verified: ADR-1 Status moved from 'Proposed' to 'Accepted' (gate: type adr to Accepted, Rejected, Superseded, by 'maintainers'); by beauwilliams, answering urzua's question b72f6ab26308 in an agent session under the host 't3-code', as the host session reported them (name read from gh); the pull request check does not rely on it. | **structural** |
> | 2027-01-01 | Added an amendment: the decision is made although its section still opens "Proposed, not decided", and a docs bump has not been a protected change since 2026-12-10 (PR 48). The Decision text is unchanged. | **structural** |
