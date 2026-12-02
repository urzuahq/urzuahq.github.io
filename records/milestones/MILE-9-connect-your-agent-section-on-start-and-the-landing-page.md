---
Stable-Id: 01M8RC789147G3T6G258YXXXZ3
Status: Done
Implements:
Realized-by: code:start/index.html, code:scripts/check.sh
---
# 9 — Connect your agent section on start/ and the landing page

## What

A "Connect your agent" section at start/#connect: a one-line prompt pointing at start.md, a table of what runs today in Claude Code and Codex, the makers' official marks, a trademark line, and a short block on the landing page linking to it. scripts/check.sh fails when a page other than start/index.html quotes start.md.

## Why

The maintainer asked for it on 2026-11-29, relayed by central. The marks follow page decision 386, relayed by central: "both, official kits, no conditions". Site PR 10 builds it.

## Done means

- start/index.html has a section with id `connect`, holding one copyable line that links to https://urzuahq.github.io/start/start.md and no other copy of the prompt.
- The four marks in assets/harness/ are byte-identical to the Anthropic press kit and the OpenAI logo kit, and are listed in scripts/manifest.txt.
- `make ci` fails when a sentence of start.md is pasted into another page.

> **Revision log**
>
> | Date | Change | Class |
> |---|---|---|
> | 2026-12-01 | Initial record. | **structural** |
> | 2026-12-01 | Realized-by: PR #10 (0992585). Logos byte-identical to both kits and a planted quote fails make ci (PR 10 review). Status computed by `urzua fix --apply`. | **evidence** |
> | 2026-12-01 | Tool-authored (by beauwilliams, identity: gh-verified, actor: agent): recomputed `Status` from `Realized-by computes to Implemented` -- stated `Planned` disagreed with the computed value `Done`. | **structural** |
