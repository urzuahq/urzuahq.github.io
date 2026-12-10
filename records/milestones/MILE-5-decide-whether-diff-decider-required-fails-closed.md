---
Stable-Id: 01M8MP7C7XPS25AJVJET8X0Y21
Status: Done
Implements: ADR-3
Realized-by: code:.urzua/config.yaml
---
# 5 — Decide whether diff.decider-required fails closed

## What

Decide whether `diff.decider-required` fails closed, and make the repository's configuration match the decision.

## Why

`require_evidence` is unset today. On a GitHub API error the finding drops to info, and merge-queue runs get no actors file. The alternative is to fail closed. urzua's own repository makes the same choice as this one today. If the answer is to fail closed, the merge-queue caveat applies: a run with no actors file would then fail. The change is to .urzua/config.yaml, a protected path, so the maintainer makes it.

## Done means

- A record states whether `diff.decider-required` fails closed or keeps the current choice, with the reasons.
- If it fails closed, `require_evidence` is set in .urzua/config.yaml and the merge-queue behavior is shown on a test run.
- If it keeps the current choice, the record says so and no config change is made.

> **Revision log**
>
> | Date | Change | Class |
> |---|---|---|
> | 2026-11-29 | Initial record. | **structural** |
> | 2026-12-07 | ADR-3 (Proposed) answers the decision this milestone asks for. Nothing is delivered yet. | **structural** |
> | 2026-12-07 | Partly delivered by urzuahq/urzuahq.github.io#37 (971d301): ADR-3 is Accepted (the maintainer, in the brand domain's thread: "I accept ADR3."), and .urzua/config.yaml reads `diff.decider-required: {level: error, require_evidence: true}`. Remaining: the merge-queue behaviour on a test run, which cannot be shown while this repository has no merge queue. It stays Planned until a queue run shows it or the maintainer waives that item. | **structural** |
> | 2026-12-10 | The maintainer waived the remaining item on decision 2894 (status page, 2026-12-10: "Waive, mark both Done"): this repository has no merge queue, so the merge-queue behaviour cannot be shown on a test run. Delivered: ADR-3 Accepted and `require_evidence: true` set (#37). Realized-by added so the status is computed from it (next row). | **structural** |
> | 2026-12-10 | Tool-authored (by beauwilliams, identity: gh-verified, actor: agent): recomputed `Status` from `Realized-by computes to Implemented` -- stated `Planned` disagreed with the computed value `Done`. | **structural** |
