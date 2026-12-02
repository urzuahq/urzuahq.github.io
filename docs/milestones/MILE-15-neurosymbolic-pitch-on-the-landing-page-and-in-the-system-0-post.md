---
Stable-Id: 01M8TZSW2X06EP617V3AAAEWS0
Status: Planned
Implements: ADR-2
---
# 15 — Neurosymbolic pitch on the landing page and in the System 0 post

## What

Make ADR-2's copy changes: two sentences in the landing hero, a Kind column and a footnote on Three systems, an ontology line and a verdict line in the plane table, and one new section in `blog/system-0/`.

## Why

The maintainer asked on 2026-12-02 to "change the whole pitch to kind of bring neuro symbolic AI in" and to "write this into the the first blog" (decision 901, quoted in full in ADR-2). This waits for ADR-2 to be accepted, because the wording rules in ADR-2 are the guard against overclaiming.

## Done means

- The landing hero keeps "Verification is the new bottleneck." and has the sentence naming the pairing neurosymbolic: a neural model proposes, a symbolic engine bound by rules checks.
- Three systems has a Kind column (symbolic; probabilistic) and the footnote on where System 1 and 2 come from and why the numbering differs from AlphaGeometry's.
- The plane table's governance row names the configuration as an ontology in Gruber's sense and says it is not OWL, SHACL or RDF.
- `blog/system-0/` has the new section with every external claim linked to a source ADR-2 lists, and its limits paragraph unchanged.
- No page says urzua implements or was endorsed by a DeepMind design, uses "guides" for urzua, or puts "formal" next to urzua.
- `make ci` passes.

> **Revision log**
>
> | Date | Change | Class |
> |---|---|---|
> | 2026-12-02 | Initial record. | **structural** |
