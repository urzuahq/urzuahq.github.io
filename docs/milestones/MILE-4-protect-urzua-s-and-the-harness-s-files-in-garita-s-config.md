---
Stable-Id: 01M8MP7BTX17XKF15ZWHWGXQJ9
Status: Planned
Implements:
---
# 4 — Protect urzua's and the harness's files in garita's config

## What

Add `.urzua/**`, `.claude/**` and `AGENTS.md` under `protected` in .garita/config.yaml.

## Why

These paths are guarded only by the default class today. A later broad match rule such as `**/*.md` with class `routine` could drop them to routine and remove the approval they need. .garita/config.yaml is a protected path, so the maintainer makes this edit, not an agent. The addition to `risk.protected`:

```yaml
    - ".urzua/**"
    - ".claude/**"
    - "AGENTS.md"
```

## Done means

- `risk.protected` in .garita/config.yaml lists `.urzua/**`, `.claude/**` and `AGENTS.md`.
- A change to a file under .urzua/ or .claude/, or to AGENTS.md, is not classed `routine` by garita even under a broader `routine` match rule, shown on a test PR.

> **Revision log**
>
> | Date | Change | Class |
> |---|---|---|
> | 2026-11-29 | Initial record. | **structural** |
