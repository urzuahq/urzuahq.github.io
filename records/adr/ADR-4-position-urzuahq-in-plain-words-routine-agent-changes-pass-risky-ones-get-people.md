---
Stable-Id: 01M9G5HB0C1ME9HEPNMWEP5QYX
Status: Accepted
Date: 2026-12-10
Author: beauwilliams
Deciders: beauwilliams
Supersedes: ADR-2
---
# 4 — Position urzuahq in plain words: routine agent changes pass, risky ones get people

## Context

ADR-2 (Accepted 2026-12-02) positions urzuahq as "the symbolic half of a neurosymbolic setup for coding agents" and keeps the landing page on "System 0 for coding agents". Readers since then have said the jargon gets in the way: the terms System 0/1/2, neurosymbolic, ontology and governance plane have to be learned before the outcome is clear.

The maintainer, relayed by central as decision 2602 b, 2026-12-10: "Let's go with plain words [in] taglines and readme openings." On urzua: "It is an ADR tool plus a policy gate, but it's more general purpose." On the published posts, 2026-12-10: "keep it simple, stupid, and ELI5, and approach it so CTOs read it now, not confused with all the jargon."

The adopted wording is in `brand/positioning.md` (this PR).

## Options considered

| Option | Pros | Cons |
|---|---|---|
| A. Keep ADR-2's framing on the landing page and in the posts. | No copy changes. | Leads with terms a CTO has to learn first; readers said so. |
| B. Plain words in taglines, leads and posts; System 0/1/2 kept as a named ladder, each defined in a clause, below the lead. | Outcome first; the idea behind System 0 survives. | Drops the neurosymbolic and ontology sections ADR-2 added. |
| C. Drop System 0/1/2 everywhere. | Simplest. | Loses the essay's one idea and the order the checks run in. |

## Decision

Option B.

- Headline: "Routine agent changes pass; risky ones get people." Org line: "Agent changes, held to decisions your team wrote down."
- urzua is described as decision records plus a policy gate, for any record type. garita: "Risk-based policy control layer for agent-authored change."
- No headline, lead or opening line is led by System 0/1/2, neurosymbolic, ontology or governance plane. Where the ladder appears, each system is defined in one clause.
- Technical words such as neurosymbolic and ontology may still appear in the body, used lightly: a word or a short aside where it helps, never a section built on them. The maintainer, accepting this record on 2026-12-10: "We can still have words like neurosymbolic and ontology, but just very light."
- ADR-2's wording rules on claims still hold: never "formal" next to urzua, never claim urzua checks that evidence is right, never call the configuration OWL, SHACL or RDF.

If accepted, this record replaces ADR-2's positioning and copy decisions; whether ADR-2 is marked superseded is the maintainer's call.

## Consequences

- The landing page (#53), the System 0 post (#54) and the v0.4.20 post (#55) are rewritten to this; the System 0 post gets a plain title at the same URL.
- MILE-15's delivered copy (ADR-2's neurosymbolic section, Kind column and plane table) is removed by those PRs. MILE-15 stays a true record of what was built then.
- Readers who want the long argument lose the neurosymbolic and ontology sections; the essay keeps one short aside.

> **Revision log**
>
> | Date | Change | Class |
> |---|---|---|
> | 2026-12-10 | Initial record. | **structural** |
> | 2026-12-10 | Accepted by the maintainer in conversation ("I agree with the adr4 … and I accept it"), with one addition: technical words such as neurosymbolic and ontology may appear lightly in the body. Status moved from Proposed to Accepted by an agent through the shell. | **structural** |
> | 2026-12-10 | Supersedes: ADR-2 added to the header, following decision 2896. | **structural** |
