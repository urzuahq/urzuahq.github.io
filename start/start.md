# Set this repository up on urzua

You are a coding agent. A person asked you to set their repository up on urzua. Follow these steps in order. Every `urzua` command prints JSON: read `status`, and when a result has `next_action`, that is the command to run next.

Rules for the whole run:

- Ask the person the questions in step 1 before you change anything. Ask one at a time and give your recommendation with each.
- Write only configuration that `urzua doctor` accepts. Do not guess a key: `urzua doctor` reports an unrecognized key as an error.
- Do not rewrite, move or rename the person's existing records unless they said yes to it.
- Do not move a record to an accepting status yourself. A person accepts decisions.
- Work on a branch and finish with a pull request. Do not push to the default branch.

Reference, if you need more than this page: `install.md`, `adopt.md`, `config.md`, `agent-harness.md`, `ci.md` and `waivers-and-drift.md`. Read them at the release you install, so they match your binary: `https://github.com/urzuahq/urzua/blob/<tag>/docs/reference/<page>`, where `<tag>` is the release tag from step 3. The latest release is <https://github.com/urzuahq/urzua/releases/latest>.

## 1. Ask the person

1. **What records does this repository keep, or want to keep?** Decisions, specs, plans, bugs. If there are none yet, recommend starting with `adr` and `spec` from the built-in profiles (`adr`, `rfc`, `spec`, `prd`, `milestone`, `skill`, `command`).
2. **Who may accept a decision?** GitHub logins. Recommend the maintainers, and that agents may draft but not accept.
3. **Do agents write in this repository, and which ones?** If yes, recommend installing the agent harness so an agent's edit to a record is checked before it lands.
4. **Must finished work cite evidence?** A file, a test. Recommend yes for any record type with a "done" status.
5. **What should block a merge?** Recommend errors block and warnings report, then tighten later. `init` sets almost every rule to `warn`, so under the default `fail_on: error` little blocks until you raise a rule to `error` or set `fail_on: warning`. The `rules:` map it writes shows the level of each.

Write the answers down in the pull request description at the end, including anything the person declined and why.

## 2. Discover

```sh
git rev-parse --show-toplevel   # urzua must run inside a git repository
urzua --version                 # is it already installed?
ls .urzua/config.yaml           # is it already set up?
```

If `.urzua/config.yaml` exists, the repository is already on urzua: run `urzua doctor` and `urzua check`, report what they say, and stop here unless the person wants changes.

Look for existing records: directories of numbered markdown files such as `docs/adr/0001-use-postgres.md`.

## 3. Install

With the GitHub CLI installed and logged in, save the installer, then run it. Do not pipe it from `curl` into a shell. It installs the release you name to `$HOME/.local/bin` and verifies its build provenance:

```sh
tag=$(gh release view --repo urzuahq/urzua --json tagName --jq .tagName)
tmp=$(mktemp -d)
curl -fsSL --proto '=https' --tlsv1.2 -o "$tmp/install.sh" "https://raw.githubusercontent.com/urzuahq/urzua/$tag/scripts/install.sh"
sh "$tmp/install.sh" --version "$tag"
rm -rf "$tmp"
urzua --version
```

`--version` takes a release tag. `--dir <path>` (or the environment variable `URZUA_INSTALL_DIR`) installs somewhere other than `$HOME/.local/bin`; make sure that directory is on `PATH`. Set `URZUA_BIN` to the binary's path only if `urzua` is not on `PATH`; the git hooks read it, but the agent hooks need `urzua` on `PATH`.

Published builds are x86_64 Linux (glibc) and Apple Silicon macOS. Without `gh`, on another platform, or if the install is refused, read `install.md` at the latest release's tag and follow it. Do not pass `--no-verify` unless the person tells you to.

Add `.urzua/cache/` to `.gitignore`, and nothing else of urzua's: the rest of `.urzua/` is committed. If the person also adopts garita, add `.garita/receipts/` too.

## 4. Write the configuration

**No records yet.** Use the types the person chose:

```sh
urzua init --types adr,spec --dir docs
```

This writes `.urzua/config.yaml`, one directory per type under `docs/` (each holding an empty `.gitkeep`, which you commit so the directory exists), and a starter template for each type in `.urzua/templates/`. `urzua check` on this repository reports `ok` with `files_examined: 0`: adopting with no records is fine, and that line says the check ran on nothing, not that it found nothing.

`init --types` declares no required sections for `adr`. Declare them for the headings the person's decisions should carry, and turn on the rule that reads them: without `section.required`, a missing section is not reported. Merge this into the `record_types.adr` and `rules` keys `init` wrote:

```yaml
record_types:
  adr:
    sections:
      from: headings
      required:
        - {name: Context}
        - {name: Decision}
        - {name: Consequences}
rules:
  section.required: warn
```

A record type you declare by hand needs its directory: run `urzua new <type>`, or `mkdir` it and commit a `.gitkeep`. A `statuses.initial` without `transitions` is a load error, so declare both or neither. Declare every type before you run `urzua harness install` in step 5, which writes a drafting command for each; if you add a type later, run `urzua harness update`.

**Records already exist.** Preview, read the notices, then write:

```sh
urzua init --dry-run
urzua init
```

`init` proposes one record type per directory of numbered records and changes none of them. Its `notices`, and the `notes` on each proposed type, say what it could not infer. Tell the person what they say. If it exits 2 because it found no record directory (for example, the files share too few headings for it to propose a type), show the person the message and ask how to go on. If a `header-shape` notice appears, tell the person how many records use an unreadable header form and that each needs converting to YAML frontmatter by hand; records with no header at all (`header_shape: none`) are checked for sections and file names only, and `urzua migrate ids` writes nothing to them. Then:

```sh
urzua check                 # expect findings, mostly about file names
urzua migrate ids           # dry run: records that would get a stable ID
urzua migrate filenames     # dry run: renames to TYPE-NNNN-slug.md
```

Show the person both dry runs. Add `--apply` to each only if they agree, `ids` first, then `git add -A` before the next `urzua check`, which reads tracked files only.

`init` never overwrites an existing config: it exits 2 and says so.

## 5. Apply the person's answers

Edit `.urzua/config.yaml`. Run `urzua doctor` after every edit.

Make every edit to `.urzua/config.yaml` and `.urzua/templates/` before you enable the `protected-paths` guardrail. A `paths` gate under `authority` only names who decides a change to them in CI; the guardrail is what refuses the edit. After that the harness refuses an agent's edit to them, and no override lifts the refusal: a person edits them in a plain editor or a terminal, by design (`ADR-89`). The same goes for the workflow in step 6, so write it before the guardrails are enabled in step 7.

- **Who may accept.** `authority` declares who may decide; `diff.decider-required` enforces it in CI (step 6). Under the `authority` key `init` wrote, name the people and gate the accepting statuses:

  ```yaml
  authority:
    decider_table: base
    deciders:
      maintainers: {logins: [their-login]}
    gates:
      - {type: adr, to: [Accepted, Rejected, Superseded], by: maintainers}
      - paths: [".claude", ".git-hooks", ".github/workflows", ".urzua/config.yaml", ".urzua/templates"]
        by: maintainers
  ```

  Keep any other key `init` put under `authority`. Gate the record types the person chose, not `adr` if they did not choose it, and use the statuses the config declares for each type. A type with no `statuses` cannot be gated, and `urzua doctor` refuses the config; `init` declares none for records that already existed, so declare that type's `statuses` first, or keep only the `paths` gate. To the `paths` gate, add `plugins` and `.claude-plugin` if you vendor the plugin.

- **What blocks a merge.** `init` writes these rules at `warn`, so a record with no decision or an unknown status still passes. If the person wants errors to block, raise the ones that mean a record is broken, changing each line where it already is under `rules:`:

  ```yaml
  rules:
    header.required-fields: error
    field.quality: error
    section.required: error
    status.undeclared-value: error
    status.transition-allowed: error
    pointer.resolution: error
  ```

  For records that already existed, `init` leaves most of these out, because each reads something the type does not declare yet: `required_fields` for the first two, `sections` (as in step 4) for `section.required`, `statuses` (with `transitions`) for the status rules, `pointer_fields` for the last. Declare that first, then add the rule, and raise it once its findings are fixed. A rule added without its declaration checks nothing. Records with no header can only have `section.required`.

- **Exceptions.** A waiver is a record that lets one finding through until a date. `init` writes no waiver type, and `urzua waive` needs one. If the person wants to allow exceptions, declare it now, before the config is protected, and give it its directory (`mkdir docs/waiver`, with a `.gitkeep`). Use:

  ```yaml
  record_types:
    waiver:
      dir: docs/waiver
      role: suppression
      prefix: WAIVER
      required_fields: [Rule, Scope, Reason]
      known_fields: [Expires, Variant, Key-path, Stable-Id]
      effective_requires: [Reason, Expires]
      header_shape: yaml-frontmatter
  rules:
    waiver.matches-nothing: warn
  ```

- **Agents.** `init` already wrote a `harness` key. Add to it, do not add a second one:

  ```yaml
  harness:
    outside_writes: shared
    adapters: [claude-code]
    instructions_file: AGENTS.md
    guardrails:
      editor-hook:   {enabled: true, on_unjudged: allow, pending_pair: allow}
      session-start: {enabled: true}
      post-command:  {enabled: true}
  ```

  ```sh
  urzua harness adapters            # the adapters this build ships
  urzua harness install --dry-run
  urzua harness install
  ```

  Use an adapter `urzua harness adapters` lists. If the person's agent is not listed, say so and skip this step. The hooks need `urzua` on `PATH`. Refusing an agent's move to a gated status is a separate step, taken last (step 7). Claude Code can also load the hooks per machine as a plugin, with nothing written to the repository: see section 10 of `adopt.md`.

- **Evidence and anything else.** `urzua rules` lists every rule the build ships and `urzua explain --rule <id>` says what one checks and what it needs declared. Turn a rule on only after declaring what it reads.

## 6. Wire the gates

If the repository already has git hooks it maintains itself, read section 9 of `adopt.md` before running `urzua hooks install`.

```sh
urzua hooks install     # pre-commit and pre-push
```

For CI, add `.github/workflows/urzua.yml`. Set `version` to the tag you installed, and pin both actions to a commit sha: the urzua action to that same tag's commit, and `actions/checkout` to its latest release's. These print the two, in that order:

```sh
gh api "repos/urzuahq/urzua/commits/$(gh release view --repo urzuahq/urzua --json tagName --jq .tagName)" --jq .sha
gh api "repos/actions/checkout/commits/$(gh release view --repo actions/checkout --json tagName --jq .tagName)" --jq .sha
```

`base-ref: ${{ github.base_ref }}` is enough, merge queue included:

```yaml
name: urzua
on: [pull_request, merge_group]
jobs:
  gate:
    runs-on: ubuntu-latest
    permissions:
      contents: read
      pull-requests: write
    steps:
      - uses: actions/checkout@<sha>
        with:
          persist-credentials: false
          fetch-depth: 0
      - uses: urzuahq/urzua/.github/actions/urzua-gate@<sha>
        with:
          version: <tag>
          base-ref: ${{ github.base_ref }}
          actors: "true"
```

Permissions are set on the job, and `pull-requests: write` only on the gate job, which posts the comment. For a fuller workflow with more jobs around the gate, see the urzuahq platform repository's CI template: <https://github.com/urzuahq/platform/blob/main/ci/templates/default/.github/workflows/ci.yml>.

`authority` only declares who may decide; `diff.decider-required` enforces it in CI. Turn it on by adding `diff.decider-required: error` under the `rules:` map `init` wrote (do not add a second `rules` key), and pass `actors: "true"` to the gate action so it writes the file of who authored and approved the pull request. Without the rule, the actors file is written and nothing reads it, and `urzua doctor` warns. With both, the gate checks that the pull request's author is in the decider group for any gated change. To count a current approval as well, add `evidence: [pr-author, pr-approver]` under `authority`; the default is `pr-author` only. With `decider_table: base` the gate reads the table from the base branch once it is merged there. Until then it reads the pull request's own table, so the pull request that adopts urzua is judged too: someone in the decider group must open it, or, with `pr-approver` in `evidence`, approve it. Otherwise the gate blocks it. If GitHub's API cannot be read, the rule reports it as `info`, the action prints a warning, and the change goes through as unverified; to fail closed instead, use `{level: error, require_evidence: expected}` for the rule, which fails a pull request run that has no actors file and leaves merge queue and local runs alone. Leave `actors` and the rule out only if the config declares no `authority`.

## 7. Verify

Everything the guardrails will protect is now written. Add the two guardrails to the `harness` key, as the last edit to `.urzua/config.yaml` and with the person's agreement, because from here the agent's edit tools refuse a change to it (a shell command that changes it is reported, not stopped):

```yaml
harness:
  adapters: [claude-code]
  guardrails:
    acceptance: {enabled: true, in_session: ask}
    protected-paths: {enabled: true}
```

Merge this into the `harness` key you already have; do not add a second one. Both guardrails default to `on_unjudged: deny`: an edit they cannot judge is refused. `in_session` defaults to `refuse`, which refuses an agent's move to a gated status outright. `ask` routes the move to the person instead, and is still refused where no person can be asked. Both guardrails need the `authority` gates from above.

```sh
urzua new adr "Adopt urzua for this repository's records"
git add -A
urzua doctor
urzua check
```

Use one of the types you declared in place of `adr` if the person did not choose it. `urzua new` refuses a type whose records have no header: write that record by hand instead, with the next number and the same headings as the others. `new` assigns the number and the stable ID. Fill the record in from the person's answers (`to_fill` in its output lists the fields) and leave its status at the initial one. `check` reads tracked files only, so stage before you check.

You are finished when `urzua doctor` reports no `error` and no `warn` you have not explained to the person, and `urzua check` exits 0. Expect one `warn` that stays, `harness-registration`: the hooks run only in a session opened in this repository, unless the person enables the plugin in their own settings. For a blocking finding that cannot be fixed today, do not turn the rule off: with the waiver type from step 5, `urzua waive --from-report --apply` drafts a waiver that a person completes with a reason and an expiry date.

## 8. Close out

Commit everything `init`, `harness install` and you wrote, the `.gitkeep` files included, open a pull request, and tell the person, in a few lines:

- what is now checked, what blocks a merge, and which of the step 5 rules you did not raise;
- each answer they gave, and what they declined;
- what `doctor` and `check` still report, word for word;
- what only they can do: accept the first record, and make the `gate` check required on the default branch (a ruleset or branch protection in the repository's settings). Until it is required, a pull request that fails the gate can still be merged.
