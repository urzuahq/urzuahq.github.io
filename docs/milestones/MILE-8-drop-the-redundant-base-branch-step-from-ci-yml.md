---
Stable-Id: 01M8MP7DM7VJDXF6FEFFEG1169
Status: Planned
Implements:
---
# 8 — Drop the redundant base-branch step from ci.yml

## What

Remove the workflow's own base-branch step from ci.yml, bump the pinned urzua-gate to v0.4.17, and run `urzua harness update`.

## Why

The pinned urzua-gate, v0.4.16 and later, resolves the merge-queue base itself (MILE-374 in urzua), so the workflow's own base step is redundant. Bumping the pin and running `urzua harness update` together also clears doctor's harness-lock warning. This edits .github/workflows, a protected path, so the maintainer makes it.

## Done means

- ci.yml has no base-branch step of its own and still passes on a pull request and in the merge queue.
- The urzua-gate pin in ci.yml is v0.4.17, its `version:` input reads `v0.4.17`, and `base-ref:` reads `${{ github.base_ref }}` in place of the removed step's output.
- `urzua harness update` has been run and `urzua doctor` reports no harness-lock warning.

> **Revision log**
>
> | Date | Change | Class |
> |---|---|---|
> | 2026-11-29 | Initial record. | **structural** |
