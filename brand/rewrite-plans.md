# Rewrite plans: the two published posts

These plans are for approval before any rewrite. Both URLs stay the same. The voice stays as it was in the drafts you liked: short, plain, with good headers. Each post gets figures from the figures skill.

The readers, together:

- **CTO.** Can I let agents ship more without more risk or more reviewers?
- **Platform engineer.** What do I install, where does it run, and what does it block?
- **AI enthusiast.** What is the idea, and why is it new?

A first pass of each rewrite exists as a draft (site#54, site#55). It was written for the CTO alone and is on hold until you approve a plan.

## 1. blog/system-0/

**Proposed title:** "Check agent work with rules first, people last"

**What each reader takes away**

- **CTO.** People review only what the rules cannot settle, so review stops growing with every agent you add.
- **Platform engineer.** The first layer is a config file plus a CLI. It runs in the git hook and in CI in milliseconds, with the same answer every run.
- **AI enthusiast.** The idea in one line: rules first, a fast model second, a person or an LLM last. The post names System 0/1/2 and the neurosymbolic idea in one paragraph, as a payoff rather than the lead.

**Stays**

- The one example ("done, and here is the test"), carried through all three checks.
- The measured numbers:
  - 20 ms for urzua;
  - about 1 s and a thousandth of a cent per decision-model question;
  - 58 of 58 identical answers on replay.
- The day it caught a task marked done with unmet checks.
- The limit: urzua checks that evidence exists and is linked, not that it is right.
- The install snippet and the sources.

**Cut**

- The ontology section (Gruber, OWL, SHACL), the Coyle talk, and "what the comparison does not buy".
- The governance-plane and control-plane wording.

**Added**

- A lead that states the outcome first.
- A figure showing the three checks in order, with the time each takes to answer.
- One line on where garita fits today: it reports a change's risk class and who must approve, and the forge's required reviews enforce it.
- What is being tested next: a risk score that lets routine changes through.

**Outline**

1. *(lead)* Agents write more than people can read, so check the cheap, certain things first.
2. **One claim, three questions.** "Done, here is the test": does it exist, is it the right test, what does it do?
3. **Rules first.** A file you write, checked in milliseconds, the same every run, and what it caught in a day.
4. **A fast model second.** A score in a second for a thousandth of a cent. It flags, never approves.
5. **People and LLMs last.** Only for what is left.
6. **The names.** System 0, 1 and 2, and why AI researchers call the pairing neurosymbolic. One paragraph.
7. **What it checks, and what it doesn't.** The limit, stated plainly.
8. **Try it.** Install, then sources.

## 2. blog/urzua-0-4-20/

**Proposed title:** "urzua v0.4.20: what changes for your team"

**What each reader takes away**

- **CTO.** Three things change:
  - records scale with the org, in folders by year or team;
  - bad values are stopped in CI;
  - a pull request can be judged against the rules as of its base commit, so it cannot change the rules that judge it.
- **Platform engineer.** The exact config keys, flags and outputs, and the speed-up. All of it is kept.
- **AI enthusiast.** Why judging against a commit matters when the agent writes both the record and the rules.

**Stays**

- Every fact, example and JSON output.
- The fixes and the release links.

**Cut**

- The opening list of flags, replaced by outcomes.
- Some of the long JSON, trimmed to the line that matters.

**Added**

- A two-line lead on what urzua is: decision records plus a policy gate, for any record type.
- One outcome line before each section.
- A small figure for "judge against a commit", showing the base, the tip and the proposal.

**Outline**

1. *(lead)* What urzua is, and the three changes in one sentence each.
2. **Sort records into folders.** The outcome, then `recursive: true` and `--in`.
3. **Stop badly formed values in CI.** The outcome, then `field_formats` and the rule.
4. **Judge a change by the rules it started from.** The outcome, then `--at <rev>`.
5. **Fixes.** Single-record checks about 2.6 times faster, and dependency updates.
6. **Get it.**
