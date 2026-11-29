---
Stable-Id: 01M8MP7CQ8A9J5B36VRA2SHDM8
Status: Planned
Implements:
---
# 6 — Give milestones an evidence field

## What

Give the milestone type an evidence field, so a milestone's Done is backed by evidence.

## Why

The milestone type has no Realized-by or evidence field today. A milestone can move to Done with no evidence, and /done, /repin and /reverify have nothing to act on. urzua's evidence field is `Realized-by`, read together with an `embodiment` declaration (urzua 0.4.17, docs/reference/config.md, "Choosing what to declare"). This needs an edit to .urzua/config.yaml, a protected path, so the maintainer makes it.

## Done means

- The milestone type declares `Realized-by` in `known_fields` and a `statuses.delivery` block, and .urzua/config.yaml declares a top-level `embodiment` vocabulary.
- A milestone at Done with no evidence is a finding from `urzua check`, shown on a planted record before the config change and absent after it.
- /done, /repin and /reverify have a field to act on for milestones.

> **Revision log**
>
> | Date | Change | Class |
> |---|---|---|
> | 2026-11-29 | Initial record. | **structural** |
