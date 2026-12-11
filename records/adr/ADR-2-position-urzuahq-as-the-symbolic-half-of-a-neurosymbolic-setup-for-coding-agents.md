---
Stable-Id: 01M8TZSV98CM71VBGXKAEY98ZK
Status: Superseded
Date: 2026-12-02
Author: beauwilliams
Deciders: beauwilliams
Superseded-by: ADR-4
---
# 2 — Position urzuahq as the symbolic half of a neurosymbolic setup for coding agents

## Context

The maintainer, in central's thread on 2026-12-02 (voice, relayed as decision 901):

> "you've got the probabilistic and the symbolic, and it's going through it in this video, and that's basically what [urzua] is. It's, it's the ontology. Of. The specification. Of code, right? That's what it's putting guard rails around. And the onthology of who makes decisions about code."
> "We should probably write this into the the first blog, and like, change the whole pitch to kind of bring neuro symbolic AI in ... Which is presented by Google deepmind in terms of like what we're doing here, which is a type of yeah neurosymbolic AI architecture."

The site's pitch today is "System 0 for coding agents" under the line "Verification is the new bottleneck" (MILE-12). It describes three systems: System 0 is deterministic checks, System 1 is decision models and System 2 is LLM reasoning. It states plainly that urzua checks that evidence exists and is linked, not that it is the right evidence. The only blog post, `blog/system-0/`, makes the same argument.

What the primary sources support, read on 2026-12-02:

- **AlphaGeometry.** DeepMind calls it "a neuro-symbolic system that uses a neural language model ... to guide a symbolic deduction engine" ([Nature, 2024](https://www.nature.com/articles/s41586-023-06747-5)). Its blog says symbolic engines "use clear rules to arrive at conclusions", and calls the pairing "akin to the idea of 'thinking, fast and slow'" ([DeepMind blog](https://deepmind.google/discover/blog/alphageometry-an-olympiad-level-ai-system-for-geometry/)). It does not use "System 1" or "System 2".
- **AlphaGeometry 2.** DeepMind calls it "a neuro-symbolic hybrid system" ([IMO 2024 post](https://deepmind.google/discover/blog/ai-solves-imo-problems-at-silver-medal-level/)). That quote came through a summarising fetch and has not been checked against the page.
- **No general framing from DeepMind.** No source found frames neurosymbolic AI as a general architecture, or applies it to software or governance. The maintainer's recollection that DeepMind presented this framing is not supported.
- **The video** is "Ontologies as Guardrails for Agents" by Frank Coyle (UC Berkeley), on the AI Engineer channel, 2026-11-29 ([YouTube](https://www.youtube.com/watch?v=438fSpJ-FjE)). Its description says ontologies "add logical constraints around probabilistic LLMs" with checks "before and after tool execution", and names SHACL. It does not mention DeepMind. Its transcript was not read.
- **Ontology.** Gruber (1993): "An ontology is an explicit specification of a conceptualization." W3C OWL 2: "formalized vocabularies of terms ... They specify the definitions of terms by describing their relationships with other terms." W3C SHACL is "a language for validating RDF graphs against a set of conditions". urzua's configuration is YAML. It is not RDF, OWL or SHACL.

## Options considered

The options came from a design council run on 2026-12-02. Three models each wrote a proposal from the same brief and sources. Two fresh agents scored them blind on honesty, intent, copy and voice. One ranked the first option below highest, the other the second, and both ranked the third last. Option A came from Claude Fable, B from Claude Opus and C from Claude Sonnet. All three models are from one provider, because the council did not ask for another. A fourth agent then reviewed the merged record against the sources, and its corrections are in this text.

| Option | Pros | Cons |
|---|---|---|
| A. Keep "Verification is the new bottleneck" and the System 0/1/2 order. Name the pattern as neurosymbolic: a neural model proposes, a symbolic engine bound by rules checks. Add the ontology to the governance plane. Add a section to the System 0 post. | Keeps the voice and the stated limits. Fewest overclaims: no outright error found by either scorer. Brings the maintainer's word into the hero once. | The ontology and who decides appear on the landing page only in the plane table, not in the hero. |
| B. Lead with "The model proposes. The rules decide whether it holds." Write a second post, "The symbolic half", with a section "Who decides is part of the spec". | Turns "the ontology of who makes decisions" into a concrete section. Pre-empts the question of how System 0/1/2 map onto DeepMind's fast and slow pairing. | Drops "Writing got fast; reading did not" and the mission line from the hero. "Rules decide" blurs the stated position that people decide in records. |
| C. Kicker "Neurosymbolic checks for coding agents", h1 "Models propose. Rules decide.", and name DeepMind in the hero. | Closest to the maintainer's words. | Naming DeepMind on the landing page invites the reading the sources do not support. It mislabels purely symbolic checks as neurosymbolic. It attributes System 1/2 to DeepMind, which is wrong. |

## Decision

Option A, with two parts of B: the numbering footnote and the "who decides" section.

- **Positioning.** urzuahq builds the symbolic half of a neurosymbolic setup for coding agents. The agents are the probabilistic half. urzua's declared configuration is an ontology in Gruber's sense: an explicit specification of what the records are, how they relate, their lifecycle, what counts as evidence, and who may decide. garita turns the checks into one verdict.
- **Landing hero.** The kicker and h1 stay ("System 0 for coding agents", "Verification is the new bottleneck."), and so does the paragraph's opening and mission line. It gains two sentences on the pairing: "That pairing has a name, neurosymbolic: a neural model proposes, a symbolic engine bound by rules checks. urzua is the symbolic part for software work."
- **Three systems.**
  - Add a Kind column: System 0 is symbolic (rules, no weights). Systems 1 and 2 are probabilistic. Not "neural": a decision model need not be a neural network.
  - Add a footnote: System 1 and 2 are the familiar fast/slow terms, and System 0 is ours. DeepMind's blog describes AlphaGeometry as one fast, "intuitive" system and one "more deliberate" system. It pairs a language model with a symbolic engine but does not say which is which. Our numbering orders by cost and by which is asked first.
- **Plane table.**
  - The governance row names the configuration as the ontology: Gruber's definition, what it specifies, and "not OWL or SHACL, not RDF".
  - The control-plane row says garita is where the checks' results become one verdict.
- **The System 0 post** gains one section, inserted after "Nobody trains it. It has no weights." No rewrite. Its parts:
  - the pattern has a name (AlphaGeometry, as one known example);
  - where System 1 and 2 come from, and why System 0 is numbered by cost;
  - the configuration is an ontology in one specific sense;
  - who decides is part of the spec;
  - guardrails for agents (the Coyle talk, from its description only);
  - what the comparison does not buy.
- **Wording rules for all copy.**
  - Say "the same architecture family" or "a known example". Never say urzua implements, follows or was endorsed by a DeepMind design.
  - Say "proposes / checks", never "guides". In AlphaGeometry the neural model guides the engine. Here the symbolic layer gates the model's output.
  - Never put "formal" next to urzua, because urzua checks structure and evidence links, not proofs.
  - Never call the configuration OWL, SHACL or RDF.
  - Leave out the AlphaProof and IMO quotes unless they are checked against the page first.
  - The limits stay word for word: urzua checks that evidence exists and is linked, not that it is the right evidence.

## Consequences

- The maintainer's point that DeepMind "presented" this framing does not appear on the site. The sources support only the narrower claim, and the copy says that.
- The neurosymbolic framing makes the existing limit more visible, not less. AlphaGeometry's symbolic deduction engine finds proofs. urzua's checks structure and evidence links. The post's last section has to say so.
- The ontology claim rests on Gruber's definition alone. A reader who knows OWL will look for a reasoner and RDF, and the copy says up front that there are none. An urzua note comparing its schema with SHACL would strengthen this, and is optional. That is urzua's to write.
- Landing and post copy change under MILE-15. A change to `index.html`, `blog/**` or `assets/**` is routine under garita. A new post adds a published path and so touches `scripts/`, which needs a person.

> **Revision log**
>
> | Date | Change | Class |
> |---|---|---|
> | 2026-12-02 | Initial record. | **structural** |
> | 2026-12-02 | Recorded as approved in an agent session, not verified: ADR-2 Status moved from 'Proposed' to 'Accepted' (gate: type adr to Accepted, Rejected, Superseded, by 'maintainers'); by beauwilliams, answering urzua's question f252ee7906dc in an agent session under the host 't3-code', as the host session reported them (name read from gh); the pull request check does not rely on it. | **structural** |
> | 2026-12-10 | Superseded by ADR-4, which positions urzuahq in plain words. The maintainer chose "Supersede" on decision 2896 (status page, 2026-12-10). Status moved from Accepted to Superseded by an agent through the shell. | **structural** |
