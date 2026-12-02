---
Stable-Id: 01M8TZSW2X06EP617V3AAAEWS0
Status: Done
Implements: ADR-2
Realized-by: code:index.html, code:blog/system-0/index.html
---
# 15 — Neurosymbolic pitch on the landing page and in the System 0 post

## What

Make ADR-2's copy changes: two sentences in the landing hero, a Kind column and a footnote on Three systems, an ontology line and a verdict line in the plane table, and one new section in `blog/system-0/`.

## Why

The maintainer asked on 2026-12-02 to "change the whole pitch to kind of bring neuro symbolic AI in" and to "write this into the the first blog" (decision 901, quoted in full in ADR-2). This waits for ADR-2 to be accepted, because the wording rules in ADR-2 are the guard against overclaiming.

## Done means

- The landing hero keeps "Verification is the new bottleneck." and has the sentence naming the pairing neurosymbolic: a neural model proposes, a symbolic engine bound by rules checks.
- Three systems has a Kind column reading "symbolic" for System 0 and "probabilistic" (not "neural") for Systems 1 and 2. Its footnote says System 1 and 2 are the familiar fast/slow terms, System 0 is ours, and System 0 is numbered by cost and order of asking.
- The plane table's governance row names the configuration as an ontology in Gruber's sense and says it is not OWL, SHACL or RDF. The control-plane row says garita is where the checks' results become one verdict.
- `blog/system-0/` has the new section with every external claim linked to a source ADR-2 lists, and its limits paragraph unchanged. The Coyle talk is described from its description only.
- No page says urzua implements or was endorsed by a DeepMind design, uses "guides" rather than "proposes / checks" for urzua, or puts "formal" next to urzua.
- `make ci` passes.

> **Revision log**
>
> | Date | Change | Class |
> |---|---|---|
> | 2026-12-02 | Initial record. | **structural** |
> | 2026-12-02 | Realized-by: the landing and System 0 post copy. The maintainer in this domain's thread, 2026-12-02: "Yep, I accept, so let's go and push out the updates to the blogs and everything." | **evidence** |
> | 2026-12-02 | Tool-authored (by beauwilliams, identity: gh-verified, actor: agent): recomputed `Status` from `Realized-by computes to Implemented` -- stated `Planned` disagreed with the computed value `Done`. | **structural** |
