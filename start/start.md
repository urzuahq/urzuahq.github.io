# Set this repository up on urzua

You are a coding agent. A person asked you to set their repository up on urzua. Follow these steps in order. Every `urzua` command prints JSON: read `status`, and when a result has `next_action`, that is the command to run next.

Rules for the whole run:

- Ask the person the questions in step 1 before you change anything. Ask one at a time and give your recommendation with each.
- Write only configuration that `urzua doctor` accepts. Do not guess a key: `urzua doctor` reports an unrecognized key as an error.
- Do not rewrite, move or rename the person's existing records unless they said yes to it.
- Do not move a record to an accepting status yourself. A person accepts decisions.
- Work on a branch and finish with a pull request. Do not push to the default branch.

Reference, if you need more than this page: <https://github.com/urzuahq/urzua/tree/main/docs/reference> (`install.md`, `adopt.md`, `config.md`, `agent-harness.md`, `ci.md`).

## 1. Ask the person

1. **What records does this repository keep, or want to keep?** Decisions, specs, plans, bugs. If there are none yet, recommend starting with `adr` and `spec` from the built-in profiles (`adr`, `rfc`, `spec`, `prd`).
2. **Who may accept a decision?** GitHub logins. Recommend the maintainers, and that agents may draft but not accept.
3. **Do agents write in this repository, and which ones?** If yes, recommend installing the agent harness so an agent's edit to a record is checked before it lands.
4. **Must finished work cite evidence?** A file, a test. Recommend yes for any record type with a "done" status.
5. **What should block a merge?** Recommend errors block and warnings report, then tighten later. `init` sets its rules to `warn`, so under the default `fail_on: error` nothing blocks until you raise a rule to `error` or set `fail_on: warning`.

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

With the GitHub CLI installed and logged in, this installs the latest release to `$HOME/.local/bin` and verifies its build provenance:

```sh
tag=$(gh release view --repo urzuahq/urzua --json tagName --jq .tagName)
curl -fsSL --proto '=https' --tlsv1.2 -o urzua-install.sh "https://raw.githubusercontent.com/urzuahq/urzua/$tag/scripts/install.sh" && sh urzua-install.sh --version "$tag"
urzua --version
```

Published builds are x86_64 Linux (glibc) and Apple Silicon macOS. Without `gh`, on another platform, or if the install is refused, read <https://github.com/urzuahq/urzua/blob/main/docs/reference/install.md> and follow it. Do not pass `--no-verify` unless the person tells you to.

## 4. Write the configuration

**No records yet.** Use the types the person chose:

```sh
urzua init --types adr,spec --dir docs
```

This writes `.urzua/config.yaml`, one directory per type under `docs/`, and a starter template for each type in `.urzua/templates/`.

**Records already exist.** Preview, read the notices, then write:

```sh
urzua init --dry-run
urzua init
```

`init` proposes one record type per directory of numbered records and changes none of them. Its `notices` say what it could not infer. Tell the person what they say. If a `header-shape` notice appears, tell the person how many records use an unreadable header form and that each needs converting to YAML frontmatter by hand; records with no header at all are checked for sections and file names only. Then:

```sh
urzua check                 # expect findings, mostly about file names
urzua migrate ids           # dry run: records that would get a stable ID
urzua migrate filenames     # dry run: renames to TYPE-NNNN-slug.md
```

Show the person both dry runs. Add `--apply` to each only if they agree, `ids` first.

`init` never overwrites an existing config: it exits 2 and says so.

## 5. Apply the person's answers

Edit `.urzua/config.yaml`. Run `urzua doctor` after every edit.

- **Who may accept.** Under the `authority` key `init` wrote, name the people and gate the accepting statuses:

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

  Keep any other key `init` put under `authority`. Gate the record types the person chose, not `adr` if they did not choose it, and use the statuses the config declares for each type. To the `paths` gate, add `plugins` and `.claude-plugin` if you vendor the plugin.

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

  Use an adapter `urzua harness adapters` lists. If the person's agent is not listed, say so and skip this step. The hooks need `urzua` on `PATH`. To also refuse an agent's move to a gated status, enable the `acceptance` and `protected-paths` guardrails once the `authority` table above is in place. Claude Code can also load the hooks per machine as a plugin, with nothing written to the repository: see [adopt.md §10](https://github.com/urzuahq/urzua/blob/main/docs/reference/adopt.md#10-optional-agent-hooks).

- **Evidence and anything else.** `urzua rules` lists every rule the build ships and `urzua explain --rule <id>` says what one checks and what it needs declared. Turn a rule on only after declaring what it reads.

## 6. Wire the gates

If the repository already has git hooks it maintains itself, read [adopt.md §9](https://github.com/urzuahq/urzua/blob/main/docs/reference/adopt.md#9-wire-the-git-hooks) before running `urzua hooks install`.

```sh
urzua hooks install     # pre-commit and pre-push
```

For CI, add `.github/workflows/urzua.yml`, pinning both actions to a commit sha and `version` to the tag you installed:

```yaml
name: urzua
on: [pull_request, merge_group]
permissions:
  contents: read
  pull-requests: write
jobs:
  gate:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@<sha>
        with:
          fetch-depth: 0
      - uses: urzuahq/urzua/.github/actions/urzua-gate@<sha>
        with:
          version: <tag>
          base-ref: ${{ github.base_ref }}
          actors: "true"
```

With `actors: "true"`, the gate checks that whoever authored or approved a pull request is in the decider group for any gated change. If GitHub's API cannot be read, the gate warns and lets the change through as unverified. To fail closed instead, set `rules: {diff.decider-required: {level: error, require_evidence: true}}` in `.urzua/config.yaml`. That setting also fails any run without an actors file, so leave it off if you use a merge queue or run `urzua check --base` locally on gated changes. Leave `actors` out only if the config declares no `authority`.

## 7. Verify

```sh
urzua new adr "Adopt urzua for this repository's records"
git add -A
urzua doctor
urzua check
```

Use one of the types you declared in place of `adr` if the person did not choose it. `new` assigns the number and the stable ID. Fill the record in from the person's answers and leave its status at the initial one. `check` reads tracked files only, so stage before you check.

You are finished when `urzua doctor` reports no `error` and no `warn` you have not explained to the person, and `urzua check` exits 0. For a finding that cannot be fixed today, do not turn the rule off: `urzua waive --from-report` drafts a waiver that a person completes with a reason and an expiry date.

## 8. Close out

Commit everything `init`, `harness install` and you wrote, open a pull request, and tell the person, in a few lines:

- what is now checked, and what blocks a merge;
- each answer they gave, and what they declined;
- what `doctor` and `check` still report, word for word;
- the one thing only they can do: accept the first record.
