# urzuahq positioning brief

A proposal for the maintainer to approve. Nothing here is applied yet. Once it is approved, each domain changes its own repository's lines; this brief changes none of them.

## Who we write for

A CTO or engineering lead whose review queue is the bottleneck: agents open more pull requests than their people can read. Every line leads with what changes for that reader:

- fewer pull requests a person has to read;
- the risky ones still reach a person;
- a record of what was checked, and what was let through without a person.

The mechanism comes second, in the body, never in a tagline.

## What readers told us

Reader agents playing a CTO, a platform engineer, a security lead and a skeptical developer read the current copy. All four got the gist, and all four hit the same problems:

- It describes the mechanism, not the outcome. The CTO asked "what's in it for me?" of both urzua and garita.
- "System 0", "neurosymbolic", "governance", "control layer" and "records" lost them. "System 1" read as the bias-prone fast mode of human thinking, so "auto-approve on System 1" sounded like the failure mode.
- urzua's description makes three claims and ends on a hedge. Readers compared it to an ADR tool plus a policy gate and could not see the difference.
- "Without losing control" needs a measured miss rate, a named owner of the threshold, and a log of skipped reviews.

## Framing: choose one

The maintainer is open to dropping the System 0/1/2 framing. Three options, each written out:

| | a) System 0/1/2 up front | b) Plain words, terms kept for the precise places | c) Decide once, review what matters |
|---|---|---|---|
| **Idea** | Lead with the ladder, explained by the biology framing below. | Public copy says "check, score, review". System 0/1/2 stay as the precise terms in garita's RFC-3 and in one explainer post, where the ladder below explains them. | One promise: you decide once, agents are held to it, and people review only what needs them. No numbered systems anywhere public. |
| **Org** | System 0 for coding agents: the rules every agent change must pass, so people review only what needs them. | Agent changes must match decisions you wrote down. | Decide once. Agents are held to it. People review what matters. |
| **urzua** | System 0 for coding agents: fails agent pull requests that lack the decision and evidence your rules require. | Fails agent pull requests that lack the decision and evidence your rules require. | Holds every agent change to the decisions you made once. |
| **garita** | Risk-based policy control layer for agent-authored change. Lead: System 1 on top of System 0: a fast risk check that sends each pull request through, or to a person. | Risk-based policy control layer for agent-authored change. Lead: garita scores each pull request by risk and requires the matching review before it merges: low-risk changes go through on green checks, risky ones wait for a person. | Risk-based policy control layer for agent-authored change. Lead: sends each agent change down the lane its risk calls for: straight through on green checks, or to a person. |
| **Cost** | Every reader meets a new term before their problem. "System 1" reads as the bias-prone fast mode of human thinking. | The site headline and profile heading change; the System 0 essay becomes the explainer instead of the front door. | Drops a framing the published essay and post 3's title already use; a new slogan to establish. |

**Recommendation: b.** A new concept lands after the reader's problem, not before it, and the reader tests showed the problem is what they came for. "System 1" already means the human fast mode to most readers, which makes "auto-approve on System 1" sound like the failure. b keeps the framing where it is precise and earns its place (garita's RFC-3, the System 0 essay, post 3) and costs only the headline. c is a clean slogan, but it throws away a framing the essay and post 3 are built on, for no gain over b.

The rest of this brief is written for b.

### The ladder, for the explainer and RFC-3


Where the terms appear, explain them in one sentence, and never lead a tagline or headline with them.

- **System 0, the foundation.** Rules and decisions you wrote down, checked by a machine with the same answer every time. Like cells in a body: nothing above works without them. This is urzua.
- **System 1, fast judgement built on that foundation.** A model that sorts each change by risk, inside the rules System 0 enforces. It never decides where the rules say a person must. This is garita's risk classifier.
- **System 2, deliberate review.** A person, or slow, deep model review, on the changes that need it.

The one-sentence version, for any page that uses the terms: "System 0 is the rules every change must pass; System 1 is a fast risk check built on them; System 2 is a person or a deep review, for the changes that need one."

Words to drop from leads and taglines: "neurosymbolic", "governance plane", "control plane", "records" without saying what they are (decisions written down as files in the repository).

## One-liners

| | GitHub description | README or page lead |
|---|---|---|
| **Org** (site, profile) | Agent changes must match decisions you wrote down. | Agents open more pull requests than people can read. urzuahq checks each one against the decisions and rules you wrote down, lets the low-risk ones through, and sends the risky ones to a person, with a record of what was checked. |
| **urzua** | Fails agent pull requests that lack the decision and evidence your rules require. | urzua fails a pull request when the decisions and evidence your rules require are missing or broken: a decision that only a named person may accept, accepted by someone else; a test a decision cites that does not exist; a link that points nowhere. Decisions live in your repository as files, so the agent that writes the change can write the decision too, and urzua checks both. It checks that evidence exists and is linked, not that the code is right. |
| **garita** | Risk-based policy control layer for agent-authored change. (chosen) | garita sorts each pull request by risk and requires the matching review before it merges: low-risk changes go through on green checks, risky ones wait for a person. You declare the classes; it reports which class a change fell into and why. |
| **podio** | Run a team of agents and decide their work from one page, with a receipt for every check. | Keep the current lead: "Agents do the work. A person decides, on one page, with a receipt for every check." It already leads with the outcome. |

Why urzua is not an ADR tool plus a policy gate, for the README body: an ADR tool stores decisions and checks nothing; a policy gate checks a change against rules but knows no decisions. urzua reads both, so a rule can say "this change needs an accepted decision and a test that exists", and the rules are configuration, not code.

## What changes where

| Where | Change | Who applies it |
|---|---|---|
| Site landing page (`index.html`) | Headline: the org line. Keep "Verification is the new bottleneck" as the problem line. Cut the "neurosymbolic" paragraph. Replace the "governance plane / control plane" table with outcome rows: decisions you wrote down (urzua), who reviews what (garita), the ladder. urzua and garita cards take the leads above. garita's state line is out of date ("v0.1.1; RFCs in draft"; it is at v0.3.1 with RFC-3 accepted). | brand |
| Site docs guardrails page | "garita is the control plane" becomes garita's lead above. | brand |
| Site `CLAUDE.md` | The vocabulary rule ("governance plane", "control plane") follows this brief. | the maintainer (protected) |
| Organisation profile (`.github`) | Heading and lead: the org line; the planes table as on the site. | brand |
| urzua README and description | The urzua line, lead and paragraph above. | urzua |
| garita README and description | The garita lead above under the chosen tagline. | garita |
| podio description | The podio line above. | podio |
| Posts | Published posts stay as they are, including the System 0 essay. | none |
| Post 3 draft (site#50) | Keep its title; under b it is one of the places the terms are explained, through the ladder. Open with the outcome and three commitments: the miss rate is published, a named person owns the threshold, and every review the model skipped is logged. | brand |

## Open questions for the maintainer

- Who owns garita's threshold: the maintainer, named in garita's config, with a change to it a protected change? Post 3 needs a name.
- The org line replaces "System 0 for coding agents" as the site headline. The System 0 essay stays the first link.
