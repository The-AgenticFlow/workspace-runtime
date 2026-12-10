# Harness status and handoff interfaces

Owner: OpenFlows maintainers, shared runtime assets; upstream interface owner:
OpenFlows harness maintainers. Callers: shared protocol, `/status`, `/handoff`, and
[coordination.md](coordination.md). Revalidate on harness/template/transport or
permission changes. Last inspected and locally exercised: 2026-12-10.

## Source and version boundary

Source: OpenFlows commit `90e601f53e24678a681c5994aa14dba1117c1ae2`, harness crate
1.2.1, specifically
[main.rs](https://github.com/The-AgenticFlow/openflows/blob/90e601f53e24678a681c5994aa14dba1117c1ae2/crates/openflows-harness/src/main.rs),
[store.rs](https://github.com/The-AgenticFlow/openflows/blob/90e601f53e24678a681c5994aa14dba1117c1ae2/crates/openflows-harness/src/store.rs),
and [lifecycle types](https://github.com/The-AgenticFlow/openflows/blob/90e601f53e24678a681c5994aa14dba1117c1ae2/crates/config/src/lifecycle.rs).
Examples use the local debug binary from that clean checkout with isolated test
Redis, not a provisioned Coder role. This does not certify every OpenFlows release
or provide runtime credentials. The selected release mounts the actual programs.

Confirm the installed interface with `openflows-harness status --help` and
`openflows-harness handoff write --help`. Environment/tenant/ticket/role must come
from the active template or workflow. Do not print credential files, Redis URLs
or full environment dumps to diagnose missing access. Do not point example
commands at a production ticket just to test their syntax.

## Read status

For a configured, assigned worker:

```sh
openflows-harness status get
openflows-harness dispatch read
```

The inspected `status get` returns a lifecycle JSON object. Relevant fields are
`phase`, `version`, `revision`, `review_round`, `head`, `verified_head`,
`verification_task`, `pr_number`, decisions, `feedback` and `history`. Read fields
actually returned by the installed release; do not infer approvals from filenames.
`dispatch read` prints the role-specific dispatch including `ticket_id`, title,
body, optional branch and contract path; it fails when no dispatch exists.

An absent lifecycle currently decodes to a default `planning` object with
version/revision/round zero, empty role/plan and null head. Despite older CLI help
saying "empty JSON if unset", a default object alone proves no assignment. An
empty/invalid response, missing dispatch or read error must be reported as missing
context rather than a live assigned task. `ts` and report retrieval time have
different meanings; keep both labeled.

Read `plan read` for an actual plan-dependent decision and `pr get` for recorded
PR identity when relevant; an empty plan or `{}` PR record is missing evidence,
not completion. Controller roles use their supplied context rather than inventing
the injected worker settings. No MCP server is assumed by these commands.

## Write the Forge-to-Sentinel handoff record

Use only when the assigned Forge workflow requests this contract transport. Write
the common payload from [coordination.md](coordination.md#handoff) to the exact
permitted file location supplied by that workflow. Resolve its absolute path
before passing it to the CLI. For illustration, with that path in `contract_file`:

```sh
openflows-harness handoff write --contract "$contract_file" --notes 'Context preserved for Sentinel; verification gaps remain explicit'
```

`--contract` is required; `--notes` is optional. The CLI reads UTF-8 file content
and stores a JSON payload with `contract_md` and `notes`. It replaces the one
ticket handoff record and prints `Wrote: ...` on success. It does not advance
lifecycle or acknowledge consumption by Sentinel. The transport has no revision
compare-and-set or recipient routing: recheck state and preserve the exact input
before attempting a write, and never use it as an all-role messaging channel.

A missing file yields an error, not a stored blank handoff. `handoff read` is not
a supported CLI command in this version; use the workflow's authorized record
view if supplied, or report storage acknowledgement only. Do not use Redis
commands inside a role workspace as an improvised read/write API.

## Rerun and diagnosis

- Report-only reads may be repeated on resume or explicit request, with refreshed
  observation time. Do not poll continuously while awaiting an agent review.
- `status set <phase>` is a mutation, not a status refresh. Its validity depends
  on current state and role; it is never a workaround for a stale report. Follow
  [lifecycle.md](lifecycle.md) and the owning workflow before any transition.
- A repeated identical handoff write replaces the stored payload with the same
  content, but a hook/controller may react to each execution. Storage equality is
  not exactly-once delivery. Avoid duplicate sends and unbounded retries.
- If a write fails or times out, keep the source file and sanitized diagnostic.
  Establish whether state/content changed before any reassessed retry; when no
  authorized view is available, report uncertainty and escalate rather than
  claiming or guessing success.
- Missing CLI, dispatch, credentials or reference path needs a precise capability
  report and next owner. Neither a fallback chat summary nor local test success
  substitutes for missing live coordination evidence.
