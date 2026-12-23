# urzuahq positioning brief

Adopted by the maintainer on 2026-12-10 (decision 2602, answered on the status page): "b: adopt; headline 'Routine agent changes pass; risky ones get people.'" Each domain changes its own repository's lines; this brief changes none of them.

**Site headline:** Routine agent changes pass; risky ones get people.

## Who we write for

A CTO or engineering lead whose review queue is the bottleneck: agents open more pull requests than their people can read. garita is the answer to that; urzua is the traceability under it. Every line leads with what changes for that reader:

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

## Framing: plain words (decided)

The maintainer, 2026-12-10: "Let's go with plain words [in] taglines and readme openings."

Every public tagline and README lead uses plain words: check, score, review. System 0, 1 and 2 stay as the precise terms in garita's RFC-3 and in one explainer post, where the ladder below explains them. The reader meets their problem first; the concept comes after, for those who want it.

### The ladder, for the explainer and RFC-3


Where the terms appear, explain them in one sentence, and never lead a tagline or headline with them.

- **System 0, the foundation.** Rules and decisions you wrote down, checked by a machine with the same answer every time. Like cells in a body: nothing above works without them. This is urzua.
- **System 1, fast judgement built on that foundation.** A model that sorts each change by risk, inside the rules System 0 enforces. It never decides where the rules say a person must. This is garita's risk classifier. System 1 is what Anthropic calls a [classifier](https://code.claude.com/docs/en/approvals): a model that answers one question about a change, such as how risky it is.
- **System 2, deliberate review.** A person, or slow, deep model review, on the changes that need it.

The one-sentence version, for any page that uses the terms: "System 0 is the rules every change must pass; System 1 is a fast risk check built on them; System 2 is a person or a deep review, for the changes that need one."

Words to drop from leads and taglines: "neurosymbolic", "governance plane", "control plane", "records" without saying what they are (decisions written down as files in the repository). In the body, "neurosymbolic" and "ontology" may still appear, used lightly: a word or a short aside, never a section built on them (ADR-4).

## The ecosystem in one picture

- **podio** runs your agents and puts every decision that needs you on one page.
- **garita** decides how much review each change needs, so people only review what is risky. It is the answer to the review bottleneck.
- **urzua** keeps your decisions and their evidence as files in the repository, and fails a change that lacks what your rules require.

```
  agents (run by podio)
        │  open a pull request
        ▼
  garita: how much review does this change need?
        │  runs the checks: urzua, linters, tests
        ├── routine ──▶ merges on green checks
        └── risky ────▶ a person approves, on podio's page
                         (GitHub's branch protection and CODEOWNERS still enforce it)
```

garita is the product for the bottleneck. Lead with it, and with what it does today: it sorts every change into a risk class by the paths it touches, routine changes merge on green checks, and risky ones wait for a person. A model-scored risk class is next, and comes last in any copy, as "being tested".

## One-liners

Tested on five reader agents (a CTO and four platform engineers): all five described both tools correctly in one line with this copy, and none could before the rewrite. Changes after the test are marked.

| | GitHub description | README or page lead |
|---|---|---|
| **Org** (site, profile) | Agent changes, held to decisions your team wrote down. | Agents open more pull requests than people can read. urzuahq decides how much review each change needs, so routine changes merge on green checks and risky ones go to people, and holds every change to the decisions your team wrote down. |
| **garita** | Risk-based policy control layer for agent-authored change. (chosen) | garita decides how much review each change needs, from the paths it touches. Every change runs its checks; routine changes merge on green checks, risky ones need a person's approval. garita's own policy always falls in the highest class you declare, and so do your CI workflows unless you opt them out. Next, being tested: a risk score that lets routine agent changes through, with its misses published. (After the test: what works today first, the score last.) |
| **urzua** | Decision records plus a policy gate, for any record type. Agent PRs fail CI when the decision or evidence they need is missing. | urzua is an ADR tool and a policy gate in one, but general-purpose. You define your record types (decisions, specs, incidents, a backlog) as files in your repo. urzua validates them, and fails a pull request when a decision or evidence your rules require is missing. It runs as a CLI, a git hook and a CI check, and returns JSON an agent can act on. (After the test: "fails a pull request when it doesn't link to an accepted decision" narrowed to what the rules require, which is what urzua does.) |
| **podio** | Run a team of agents and decide their work from one page, with a receipt for every check. | Keep the current lead: "Agents do the work. A person decides, on one page, with a receipt for every check." |

Site headline (chosen): "Routine agent changes pass; risky ones get people." The org line above stays the GitHub description and the profile's lead.

## Plain definitions, near first use

- **Accepted:** a decision whose status was set by the person your configuration names as its decider.
- **Evidence:** the test, file or link a record names to show the work is done. urzua checks it exists and is linked, not that it is right.
- **Risk class:** a level of risk you declare for parts of the repository, with how much review a change there needs.
- **Routine:** the lowest risk class: a change there merges on green checks, with no person.
- **Protected path:** a file or folder that falls in the highest risk class, such as garita's own policy and, by default, your CI workflows, because a change there can change the checks themselves.
- **Policy:** the risk classes and paths in garita's configuration, and who must approve each.
- **Control layer:** where garita sits, between a pull request and the merge. It decides the review; GitHub enforces it.

## What each README still needs (for its domain)

- urzua: one failing pull request with its JSON finding; who accepts a decision and where; what it does that a general policy engine over config files does not (it knows record types, their lifecycles and the links between records).
- garita: measured misses once the score exists; how the score is calibrated; how a repository defines "routine".

What urzua is, for the README body. The maintainer, 2026-12-10: "It is an ADR tool plus a policy gate, but it's more general purpose." So say it plainly: urzua is a decision log and a policy gate in one. The decisions are files in your repository, and the gate fails a pull request against them. It is more general than either: any record with a lifecycle (decisions, specs, a backlog, bugs) can be declared in configuration, and the rules that gate a merge are configuration too, not code.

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
| Post 3 draft (site#50) | Keep its title. It is the explainer post where the terms live, explained through the ladder. Open with the outcome and three commitments: the miss rate is published, a named person owns the threshold, and every review the model skipped is logged. | brand |

## Open questions for the maintainer

- Who owns garita's threshold: the maintainer, named in garita's config, with a change to it a protected change? Post 3 needs a name.
- The org line replaces "System 0 for coding agents" as the site headline. The System 0 essay stays the first link.
