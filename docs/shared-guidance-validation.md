# Shared guidance validation (#63)

Reviewed 2026-12-10 on branch `codex/63-shared-agent-guidance`, based on
workspace-runtime `f6306dab9263705dc267d412785bdc7c50ad42c4`.
Owner: OpenFlows maintainers, shared runtime assets.

## Scope and sources

This change addresses shared status, handoff and security content. It moves the
existing shared lifecycle procedure to a loaded reference, rather than defining a
new graph. Forge and Vessel failure workflows also load that rule explicitly;
repairable code/test/setup failures use building rework, while external
prerequisites retain the blocked path. No MCP servers, bootstrap contract, manifest
schema or template compatibility are changed.
There is no persistent-data migration; consumers receive content through their
normal pinned runtime update. Existing workspaces retain pinned content.

The authoring baseline is the role capability matrix, tasks C1/C2 and gaps G9
plus shared unsupported-security claims in G8. The branch includes the capability
contract through the merge from main.

Interface inspection used a clean OpenFlows checkout at
`90e601f53e24678a681c5994aa14dba1117c1ae2`, harness crate 1.2.1:

- [CLI](https://github.com/The-AgenticFlow/openflows/blob/90e601f53e24678a681c5994aa14dba1117c1ae2/crates/openflows-harness/src/main.rs): command names, flags and dispatch.
- [Store operations](https://github.com/The-AgenticFlow/openflows/blob/90e601f53e24678a681c5994aa14dba1117c1ae2/crates/openflows-harness/src/store.rs): status reads, dispatch absence,
  handoff file read, payload fields and replacement write.
- [Lifecycle](https://github.com/The-AgenticFlow/openflows/blob/90e601f53e24678a681c5994aa14dba1117c1ae2/crates/config/src/lifecycle.rs): default status and role-checked transitions.
- `crates/pocketflow-core/src/store.rs`: lifecycle read and transition storage.

The local debug binary SHA-256 was
`df64d81c67e212a66250c0b984a4bcaac4ecdc9413e1760f4e62386d7e8b0955`.
Redis 7.4.12 ran in a disposable container, image
`redis@sha256:7f7d30b7fdd09467bac58198a1f166dd69789d348d4fe859cccb20e0cf287fbe`,
bound to a random localhost port, with persistence disabled and synthetic tenant
`runtime-63-fixture`. No project Redis, GitHub write, live dispatch or secret was
used. Direct Redis fixture setup below is a maintainer test technique, not a
supported role workflow or a new CLI/API contract.

The source provenance and local validation details on this page are maintainer
documentation, excluded from packaged and installed runtime instructions.

## Results

| Check actually executed | Observed result |
| --- | --- |
| `status --help`, `handoff write --help` | Commands/flags match the reference. |
| Status read without a stored lifecycle | Default planning object, version/revision/round 0 and null head. It does not prove assignment. |
| Dispatch read without dispatch | Nonzero exit, `No dispatch found`; no fabricated assignment. |
| Fixture status/dispatch reads using each of the five role strings | Each returned candidate H1 and stale verified head H0, with lifecycle bytes unchanged. These are local CLI reads, not proof of controller integration or live role permissions. |
| Forge handoff write | Stored exact Markdown in `contract_md` and supplied `notes`; printed storage acknowledgement. Lifecycle bytes unchanged. |
| Same handoff write repeated | Identical stored payload. This does not establish exactly-once hook delivery or recipient receipt. |
| Missing contract file | Nonzero exit with file-read diagnostic; previous handoff unchanged. |
| `handoff read` | Rejected as an unrecognized subcommand; guidance does not invent one. |
| Fixture head changed to H2 | Fresh read returned the new version/head; old handoff retained H1. Its evidence must be treated as stale. |
| Sentinel `status set submit` from fixture testing state | Rejected; lifecycle version stayed unchanged. Reporting cannot substitute for the role's gate operation. |
| All-role package → asset install → workspace instructions | Regression test follows shared commands into the installed skill and every linked local reference for Nexus, Forge, Sentinel, Vessel and Lore. All targets remain within the workspace and exist. |
| Forge linux/amd64 image build and workspace smoke check | Image built successfully; coordination, CLI and lifecycle references survived image packaging, asset install and workspace instruction delivery. |
| Repository source validation and unit suite | Valid assets/manifest and 16 passing tests, including all-role reference installation and Forge/Vessel recovery regression checks. |
| Ruff, Codespell and skill quick validation | Passed. |

## Representative scenario review

Applied the shared templates to the scenario in
[coordination.md](../shared/skills/shared-harness-protocol/references/coordination.md#representative-all-role-scenario):
H1 needs setup repair, H0 verification is stale, then H2 appears while handoff
transport is unavailable. This is a manual procedure walkthrough, not an autonomous
five-agent performance evaluation.

| Role | Reviewed status / handoff outcome |
| --- | --- |
| Nexus | Preserve controller snapshot age and setup diagnostic; next owner Forge. No worker-store write or assumed live refresh. |
| Forge | Distinguish incomplete verification from failed assertions; retain actual branch/dirty setup work. Resume repair under its own workflow. Harness contract storage is used only for the requested Forge-to-Sentinel handoff. |
| Sentinel | Retain H0 result as stale and H1 execution as incomplete; provide actionable setup feedback to Forge through the review workflow. No invented approval. |
| Vessel | Preserve exact-head CI/review gaps and leave merge pending. No merge from H0 success. |
| Lore | Keep source-linked facts separate from unverified behavior and release claims; missing merge/source context remains an explicit question. |
| Every role after H2 / unavailable transport | Preserve prior H1 summary as history, mark freshness/delivery unverified where appropriate, name the missing capability and next owner. Do not copy H1 evidence onto H2 or claim a delivered message. |

These examples establish a common procedure without embedding role-specific
review, merge, deployment or documentation workflows in the shared skill. Live
Coder/controller task evaluations, transport-loss/hook-delivery tests and cross-role
broader lifecycle contradiction audit remain #65, #64/#30 and #17 work respectively.
The specific Forge/Vessel failure-transition conflicts found in review are fixed
here. The installed-workflow regression failed on the ten originally affected entry points
before repair, then passed after explicit rule loading and contradictory guidance
were corrected. It also covers Vessel's merge skill so repairable merge conflicts
cannot reinstate the old worker-file blocked instruction. This is a structural regression check, not a live agent verdict.

## Rerun structural checks

From a configured workspace-runtime checkout:

```sh
python3 scripts/validate.py
python3 -m unittest discover -s scripts -p 'test_*.py'
ruff check scripts
ruff format --check scripts
codespell shared scripts/test_coder_mcp.py docs/shared-guidance-validation.md
```

## Rerun the local CLI example

Use an OpenFlows harness binary built from the source commit above and Docker.
Preload the pinned Redis image explicitly. The following standalone Python snippet
creates its own disposable fixture container and always removes it. Replace only
the local `harness` path with that build's absolute path. It must not be adapted
to point at a live tenant/store. It needs host permission to use Docker and the
local loopback socket; it is not a CI or Coder integration test.

```python
import json
from pathlib import Path
import subprocess
import tempfile
import time
import uuid

harness = Path('/absolute/path/to/openflows-harness')
image = 'redis@sha256:7f7d30b7fdd09467bac58198a1f166dd69789d348d4fe859cccb20e0cf287fbe'
name = 'shared-guidance-' + uuid.uuid4().hex[:12]
key = 'ns:runtime-63-fixture:ticket:T-example:'

def command(argv, **kwargs):
    return subprocess.run(argv, text=True, capture_output=True, check=True,
                          timeout=30, **kwargs).stdout.strip()

try:
    command(['docker', 'run', '--rm', '-d', '--name', name,
             '-p', '127.0.0.1::6379', image,
             'redis-server', '--save', '', '--appendonly', 'no'])
    port = command(['docker', 'port', name, '6379/tcp']).rsplit(':', 1)[1]
    for attempt in range(30):
        try:
            assert command(['docker', 'exec', name, 'redis-cli', '--raw', 'PING']) == 'PONG'
            break
        except (subprocess.CalledProcessError, AssertionError):
            time.sleep(0.1)
    else:
        raise RuntimeError('Fixture Redis did not become ready')
    env = dict(PATH='/usr/bin:/bin', REDIS_URL='redis://127.0.0.1:' + port,
               OPENFLOWS_TENANT='runtime-63-fixture',
               OPENFLOWS_TICKET='T-example', OPENFLOWS_ROLE='forge')
    with tempfile.TemporaryDirectory() as directory:
        def run(*args):
            return command([str(harness), *args], env=env, cwd=directory)

        def redis(*args):
            return command(['docker', 'exec', name, 'redis-cli', '--raw', *args])

        assert json.loads(run('status', 'get'))['version'] == 0
        state = dict(version=7, phase='testing', role='forge', revision=2,
                     review_round=3, head='1' * 40, verified_head='0' * 40)
        redis('SET', key + 'status', json.dumps(state))
        before = redis('GET', key + 'status')
        for role in ('nexus', 'forge', 'sentinel', 'vessel', 'lore'):
            env['OPENFLOWS_ROLE'] = role
            actual = json.loads(run('status', 'get'))
            assert actual['head'] == '1' * 40
            assert actual['verified_head'] == '0' * 40
            assert redis('GET', key + 'status') == before
        env['OPENFLOWS_ROLE'] = 'forge'
        contract = Path(directory) / 'handoff.md'
        contract.write_text('T-example: verification incomplete at H1; owner Forge\n')
        args = ('handoff', 'write', '--contract', str(contract), '--notes', 'Fixture')
        run(*args)
        stored = redis('GET', key + 'handoff')
        assert json.loads(stored) == dict(contract_md=contract.read_text(), notes='Fixture')
        run(*args)
        assert redis('GET', key + 'handoff') == stored
        assert redis('GET', key + 'status') == before
        print('All-role status reads and handoff roundtrip passed')
finally:
    subprocess.run(['docker', 'rm', '-f', name], capture_output=True, check=False)
```

For adverse checks in that disposable fixture only: read an unseeded dispatch,
provide a nonexistent contract file, invoke `handoff read`, and attempt Sentinel's
direct `status set submit`. Require nonzero exit and preserve the prior lifecycle
and handoff records. To check stale context, change only the fixture status head
and version; confirm that the old handoff content is not rewritten automatically.
These commands are diagnostics for the documented boundaries, not suggested live
workflow actions. Keep actual outputs/version identities with any later rerun.
