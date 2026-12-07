---
Stable-Id: 01M98CHDBSM1ZF4AZ1VPBWJR8X
Status: Accepted
Date: 2026-12-07
Author: brand domain agent, drafted for beauwilliams
Deciders: beauwilliams
---
# 3 — diff.decider-required fails closed on this repository

## Context

MILE-5 asks whether urzua's `diff.decider-required` should fail closed here. In CI the rule checks that the pull request's author is in `maintainers` (beauwilliams) for every gated move and every changed gated path. This repository declares no `evidence` kinds, so urzua's default, `pr-author`, applies and an approval does not count. A gated move is an ADR moving to Accepted, Rejected or Superseded. The gated paths are .claude, .git-hooks, .github/workflows, .github/CODEOWNERS, .urzua/config.yaml, .urzua/templates, .garita, .orch, CLAUDE.md and AGENTS.md. The rule reads who authored and approved from an actors file, which the CI gate action writes from the GitHub API.

With no actors file, a gated change is reported as `info` and the rule passes. That happens in three cases:

- the GitHub API call fails;
- a merge-queue run, which has no pull request number;
- a local run.

`require_evidence: true` turns that `info` into an error.

Agents here act as a separate GitHub App (urzuahq-agents[bot]), so authorship tells an agent from the maintainer. garita and CODEOWNERS also cover the gated paths. An ADR status move in `records/adr/` is not covered by either, because both match paths, not status. So for ADR acceptance this rule is the only CI check of who authored it. Agents may merge non-protected pull requests themselves (decision 1064), and a pull request that only accepts an ADR is not protected. Today, if the actors API call fails on such a pull request, the rule reports `info` and an agent could merge it.

urzua's own repository keeps `require_evidence` off, by its maintainer's decision of 2026-11-06. That was decided when agents there worked under the maintainer's token. They now author pull requests as the same App, so the question this record answers may apply there too. That is for urzua's own records to settle, not this one.

## Options considered

| Option | Pros | Cons |
|---|---|---|
| A. Keep `require_evidence` off | No config change. An API outage never blocks a pull request. Matches urzua's own repository. | During an outage, an App-authored ADR acceptance passes CI with only an `info` finding, and an agent may then merge it. |
| B. Fail closed (`require_evidence: true`) | A gated change with no actors file is an error, so the one CI check on ADR acceptance cannot pass silently. Costs nothing on the merge queue or on local runs today, since neither is in use. | During an API outage, a pull request with a gated change fails until CI is re-run. If the merge queue is turned on later, every merge-queue run with a gated change fails, since it has no actors file. |
| C. Keep it off and add `records/adr/` to garita's protected list and CODEOWNERS | Puts ADR changes behind maintainer review in checks that do not depend on the actors API. | Path rules cannot see status, so every ADR edit needs review: drafts, amendments and revision rows. The outage gap in this rule stays. |

## Decision

Proposed, not decided: option B. `diff.decider-required` fails closed on this repository.

Once accepted, the following becomes true.

- `.urzua/config.yaml` reads `diff.decider-required: {level: error, require_evidence: true}` under `rules`, in place of `diff.decider-required: error`. The maintainer makes this change, because `.urzua/config.yaml` is a protected path.
- In CI, a gated move or a changed gated path with no actors file is an error and blocks the pull request.
- The merge queue stays off until a separate record decides how its runs judge gated changes. Turning it on with this setting would fail every merge-queue run that carries a gated change.
- Local runs are unaffected, because no wired local run passes `--base`. A manual `urzua check --base` with no actors file would now report an error.

MILE-5's last Done means item asks for the merge-queue behaviour to be shown on a test run, and that cannot be shown while the queue is off. When accepting, the maintainer picks one of two routes:

- waive that item with the decision quoted;
- keep MILE-5 open until a queue run exists.

## Consequences

Good:

- An App-authored ADR acceptance cannot pass CI because an API call failed.
- The setting matches this repository's identity model, where a separate agent identity is what gives the rule its meaning.

Bad:

- A GitHub API outage blocks pull requests with gated changes until CI is re-run. How often the actors call fails is not known.
- Turning on the merge queue needs a decision first.
- This repository's setting differs from urzua's own until urzua decides the same question. Anywhere the two are compared should say so.

Where the options came from: a design council on 2026-12-07. Claude Opus, Claude Sonnet and Claude Fable each wrote a proposal from the same brief, and all three recommended B. A fresh agent scored them blind and ranked them Opus, Fable, Sonnet. This record is built on the Opus draft. It takes the choice of routes for the merge-queue item from Fable and the list of three cases with no actors file from Sonnet. All models are from one provider, because no other was asked for.

Before this record was written, the setting was tested on a copy of the repository at 6d9338a with urzua 0.4.19. CI pins the urzua gate at v0.4.17, and the setting was not run on that version.

- `diff.decider-required: {level: error, require_evidence: true}` loads. A planted change to CLAUDE.md, checked with `--base` and no actors file, reports `diff.decider-required` at error and blocks.
- With `diff.decider-required: error`, the same change is `info` and does not block.

> **Revision log**
>
> | Date | Change | Class |
> |---|---|---|
> | 2026-12-07 | Initial record. | **structural** |
> | 2026-12-07 | Recorded as approved in an agent session, not verified: ADR-3 Status moved from 'Proposed' to 'Accepted' (gate: type adr to Accepted, Rejected, Superseded, by 'maintainers'); by beauwilliams, answering urzua's question ff2549bbd8a7 in an agent session under the host 't3-code', as the host session reported them (name read from gh); the pull request check does not rely on it. | **structural** |
