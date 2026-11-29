---
Stable-Id: 01M8MP7CQ8A9J5B36VRA2SHDM8
Status: Planned
Implements:
---
# 6 — Give milestones an evidence field

## What

Give the milestone type an evidence field, so a milestone's Done is backed by evidence.

## Why

The milestone type has no Realized-by or evidence field today. A milestone can move to Done with no evidence, and /done, /repin and /reverify have nothing to act on. The field name must match what urzua 0.4.17 declares for evidence; check `urzua explain --types` or the urzua source at tag v0.4.17 before writing it. This needs an edit to .urzua/config.yaml, a protected path, so the maintainer makes it.

## Done means

- The milestone type in .urzua/config.yaml declares urzua's evidence field.
- A milestone at Done with no evidence is a finding from `urzua check`, shown on a planted record before the config change and absent after it.
- /done, /repin and /reverify have a field to act on for milestones.

> **Revision log**
>
> | Date | Change | Class |
> |---|---|---|
> | 2026-11-29 | Initial record. | **structural** |
