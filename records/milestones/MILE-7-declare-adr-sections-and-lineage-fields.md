---
Stable-Id: 01M8MP7D4A5EPDKMY7X8HAS6XM
Status: Done
Implements:
Realized-by: code:.urzua/config.yaml
---
# 7 — Declare ADR sections and lineage fields

## What

Declare required sections and lineage pointer fields for the adr type.

## Why

The adr type declares no sections and no pointer fields today. section.required never applies to ADRs, so an ADR can be filed without Context or Decision, and a Superseded ADR cannot name its successor. This needs an edit to .urzua/config.yaml, a protected path, so the maintainer makes it.

## Done means

- Context, Options considered, Decision and Consequences are required sections of the adr type.
- Supersedes and Superseded-by are declared as pointer fields of the adr type, and are in its known fields, with `narrative_fields: []` declared alongside, since a type that declares either list must declare both.
- `urzua check` passes on the existing ADRs, wherever the adr directory then is under the new declaration.

> **Revision log**
>
> | Date | Change | Class |
> |---|---|---|
> | 2026-11-29 | Initial record. | **structural** |
> | 2026-12-01 | Realized-by: PR #9 (4f32ca9). A planted ADR with only Context is blocked on three section.required errors; ADR-1 passes. Status computed by `urzua fix --apply`. | **evidence** |
> | 2026-12-01 | Tool-authored (by beauwilliams, identity: gh-verified, actor: agent): recomputed `Status` from `Realized-by computes to Implemented` -- stated `Planned` disagreed with the computed value `Done`. | **structural** |
