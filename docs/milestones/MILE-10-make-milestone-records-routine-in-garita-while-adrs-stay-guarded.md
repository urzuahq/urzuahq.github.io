---
Stable-Id: 01M8RC78TSHN6TWSDACN7D8AZC
Status: Planned
Implements:
---
# 10 — Make milestone records routine in garita while ADRs stay guarded

## What

Add `docs/milestones/**` to garita's routine match in .garita/config.yaml. ADRs stay under the default guarded class, and protected paths still win.

## Why

Central relayed the decision on 2026-11-29: "Go with your proposal: ADRs stay guarded, milestones are routine, and protected paths win". A routine merge must not hand-edit a milestone's Status line, since a hand-set Done still counts as a Status change. .garita/ is protected, so the maintainer makes the edit, proposed in site PR 8. If ADR-1 moves the records, the pattern becomes `records/milestones/**` in the same PR.

## Done means

- `garita risk` classes a PR that touches only milestone records as `routine`.
- `garita risk` classes a PR that touches an ADR as `guarded`.

> **Revision log**
>
> | Date | Change | Class |
> |---|---|---|
> | 2026-12-01 | Initial record. | **structural** |
