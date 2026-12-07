---
Stable-Id: 01M8MP7AGJK707F8DMWNHGSME0
Status: Done
Implements: ADR-1
Realized-by: code:scripts/docs.py, code:scripts/docs-pins.txt, code:scripts/check.sh
---
# 1 — Docs scaffold: generator, pin file, drift and coverage checks

## What

Build the docs scaffold ADR-1 proposes: a generator that turns each tool's Markdown into committed HTML under docs/<tool>/, a pin file, and the drift and coverage checks in make ci.

## Why

ADR-1 is Proposed. Nothing in it can be used until the generator and its checks exist, and the site's publish gate assumes committed files. This milestone is the first build step once the maintainer accepts the ADR. urzua's own docs milestone is the source of the first pages: https://github.com/urzuahq/urzua/blob/main/docs/milestones/MILE-70-ship-public-facing-user-documentation-as-the-project-is-built.md

## Done means

- The records live under records/adr and records/milestones, and .urzua/config.yaml points there, so docs/ holds no record.
- A generator exists under scripts/ that reads an explicit allowlist of source files and writes HTML pages under docs/<tool>/ using one pinned Markdown library.
- scripts/docs-pins.txt exists and lists each tool, its release tag and the sha256 of the source.
- `make ci` reruns the generator and fails when the committed HTML differs from its output (drift).
- `make ci` fails when a command listed by a tool's `describe` has no page, and the check prints how many commands it examined.
- Generated pages carry the site's CSP meta and pass scripts/check.sh unchanged.
- The drift and the missing-page failures are each shown failing on a planted violation before they pass.

> **Revision log**
>
> | Date | Change | Class |
> |---|---|---|
> | 2026-11-29 | Initial record. | **structural** |
> | 2026-12-07 | Realized-by: delivered by urzuahq/urzuahq.github.io#28 (records to records/) and #29 (generator, pins, drift and coverage checks, urzua v0.4.19 pages). Planted violations on main at 2aba45f, not committed: an appended line in docs/urzua/check/index.html fails `make ci` with "differs from the generator's output"; a command added to describe.json (pin updated) fails `docs.py --check` with "no section for `urzua planted-cmd`" and reports 41 commands examined. Both pass once restored. | **evidence** |
