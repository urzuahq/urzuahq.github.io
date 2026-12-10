# Plan: "What changed in December 2026", the first monthly roundup

This is for approval before any writing (decision 2740: monthly roundup; the v0.4.20 post becomes December's).

## Shape

- **URL:** `blog/2026-12/`, and every later month follows the same pattern. The v0.4.20 post keeps its URL and all its content. It gains one line at the top: "Part of What changed in December 2026", with a link. Nothing is cut.
- **Structure (version C):** an In-short box, one up-front picture of the month, an "In this post" list, then one section per tool.
- **Readers:** a CTO, a platform engineer and an AI enthusiast. Each section leads with what changed for a team, then the detail.
- **Figures:** fruit colours by meaning, no "Illustrative" label, and a phone version of each.
- **When:** a draft now, updated as releases land, and published at month end after your review.

## Outline

1. **In short:** the month in four or five lines, one per tool.
2. **The month in one picture:** a timeline of December's releases, one row per tool.
3. **urzua (v0.4.18 to v0.4.20):**
   - the v0.4.20 post's three changes, in full: records in folders, field formats, judging against a commit;
   - v0.4.18: `urzua explain` lists every test or file that cites a record (`evidenced_by`), and a new opt-in rule reports an accepted record nothing cites.
4. **garita (v0.3.0 to v0.5.0):**
   - v0.4.0 matches paths regardless of letter case and Unicode form, so `.Agent/x` cannot slip past a `.agent/**` rule;
   - v0.5.0 measures a CI change only against the remote's main branch, never a local one, and a run that cannot is reported as not run.
5. **decision-agent-kit v0.1.0, its first release:** a stop check in Claude Code and Codex, a Codex adapter, compaction in shadow mode, and a choice of decision models.
6. **podio:** in development, with no release yet. One line on what it does.
7. **Next month:** only what is already planned, such as urzua's R2 (23 December) skills work, marked as planned.

## Sources

The GitHub release notes for each tool, read on 2026-12-10, and the v0.4.20 post. Every claim comes from those.
