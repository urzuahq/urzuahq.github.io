---
Stable-Id: 01M8RD13P7E3HE12B789A1F0FT
Status: Planned
Implements:
---
# 13 — Marks for decision-agent-kit and agent-cli-kit

## What

Draw a mark for decision-agent-kit and one for agent-cli-kit in the style of the urzua and garita marks. Each gets a light and a dark variant, and the landing page's project cards show them.

## Why

In this thread on 2026-12-01 the maintainer said "we should probably make logos for the other kits", and central relayed that this milestone be filed. On the landing page only urzua and garita carry marks today. Budget and order are page decision 564, still open, so no work starts before it is answered.

## Done means

- assets/ holds a light and a dark SVG mark for decision-agent-kit and for agent-cli-kit, each listed in scripts/manifest.txt.
- The decision-agent-kit and agent-cli-kit cards in index.html show their marks, switching with prefers-color-scheme.
- `make ci` passes.

> **Revision log**
>
> | Date | Change | Class |
> |---|---|---|
> | 2026-12-01 | Initial record. | **structural** |
> | 2026-12-01 | Partly delivered by PR #17 (2ee65da): decision-agent-kit has light and dark marks and both cards show their marks. Remaining: agent-cli-kit has one theme-neutral mark.svg, not the light and dark pair this record asks for; awaiting the maintainer's call on whether one mark meets it. | **evidence** |
