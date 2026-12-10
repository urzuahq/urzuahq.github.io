---
Stable-Id: 01M8STMZFQVBZANSNASY80CS4T
Status: Done
Implements:
Realized-by: code:docs/guardrails/index.html, code:docs/index.html
---
# 14 — How the guardrails work docs page

## What

A page under docs/ that explains how the org's guardrails fit together. The agent harness asks garita for one verdict. garita reads GitHub's computed approvals and calls urzua and the other tools through adapters. CI, the pre-commit hook and the harness all call garita, and GitHub is the ledger.

## Why

The maintainer approved this org plan in central's thread on 2026-12-01: "in terms of the plan, I think everything looks good ... Yeah, I'm happy with the direction of everything." Central relayed it to this domain the same day, naming this page as brand's item. It comes after the records move (ADR-1, MILE-1), because docs/ has to hold only generated and site pages first.

## Done means

- docs/ has a guardrails page, linked from docs/index.html, that names the flow harness -> garita -> urzua and tools, and says that CI, pre-commit and the harness each call garita.
- The page shows that urzua emits which group a change needs, while garita judges approvals from GitHub.
- `make ci` passes.

> **Revision log**
>
> | Date | Change | Class |
> |---|---|---|
> | 2026-12-01 | Initial record. | **structural** |
> | 2026-12-02 | Partly delivered by urzuahq/urzuahq.github.io#29: docs/guardrails/ exists, is linked from the docs index, names the flow and passes `make ci`. Remaining: today only the git hooks call garita, and urzua does not yet emit the group a change needs, so the page marks both as planned. The milestone stays open until they are true or the maintainer changes its scope. | **structural** |
> | 2026-12-10 | The maintainer changed its scope on decision 2895 (status page, 2026-12-10: "Close as delivered"): the page is delivered (#29). The two items it marks as planned (CI and the harness calling garita; urzua emitting the group a change needs) belong to garita and urzua, and the page is updated when they land. Realized-by added so the status is computed from it (next row). | **structural** |
> | 2026-12-10 | Tool-authored (by beauwilliams, identity: gh-verified, actor: agent): recomputed `Status` from `Realized-by computes to Implemented` -- stated `InProgress` disagreed with the computed value `Done`. | **structural** |
