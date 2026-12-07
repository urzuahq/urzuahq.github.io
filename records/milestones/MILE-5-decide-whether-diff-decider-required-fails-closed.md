---
Stable-Id: 01M8MP7C7XPS25AJVJET8X0Y21
Status: Planned
Implements: ADR-3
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
