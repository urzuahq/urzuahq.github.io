---
Stable-Id: 01M8MP7DM7VJDXF6FEFFEG1169
Status: Done
Implements:
Realized-by: code:.github/workflows/ci.yml, code:.urzua/harness.lock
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
> | 2026-12-07 | Partly delivered by urzuahq/urzuahq.github.io#9 and #28, checked on main at 6d9338a: ci.yml has no base-branch step, the urzua-gate pin and `version:` read v0.4.17 and `base-ref:` reads `${{ github.base_ref }}`; .urzua/harness.lock is bundle 0.4.19 and `urzua doctor` reports no harness-lock warning; CI passes on pull requests. Remaining: this repository has had no merge_group run (the Actions API lists 0), so passing in the merge queue is not shown. It stays Planned until a merge-queue run passes or the maintainer changes its scope. | **structural** |
> | 2026-12-10 | The maintainer waived the remaining item on decision 2894 (status page, 2026-12-10: "Waive, mark both Done"): this repository has no merge queue, so a passing merge-queue run cannot be shown. Delivered: no base-branch step, gate pinned v0.4.17, no harness-lock warning (#9, #28). Realized-by added so the status is computed from it (next row). | **structural** |
> | 2026-12-10 | Tool-authored (by beauwilliams, identity: gh-verified, actor: agent): recomputed `Status` from `Realized-by computes to Implemented` -- stated `Planned` disagreed with the computed value `Done`. | **structural** |
