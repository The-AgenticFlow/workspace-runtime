# Role capability matrix

Baseline for [#57](https://github.com/The-AgenticFlow/workspace-runtime/issues/57)
under [epic #56](https://github.com/The-AgenticFlow/workspace-runtime/issues/56).
Reviewed on 2026-12-10 against source commit
`f6306dab9263705dc267d412785bdc7c50ad42c4` (runtime assets 2.0.0).

This is a source-content assessment for maintainers. It does not certify agent
performance or tool availability in a consuming Coder environment. The companion
[asset authoring contract](asset-quality-contract.md) defines what new and revised
assets must demonstrate. Delivery paths and live discovery evidence remain in the
[asset discovery contract](role-asset-discovery.md).

## Coverage and priorities

- **Partial:** actionable guidance exists, but at least one required decision,
  example, verification, recovery, or tool prerequisite is missing.
- **Outline:** an asset names the capability but does not provide a reproducible
  task procedure.
- **Missing:** no focused source asset covers the task or reference requirement.
- **Demonstrated:** a consuming-agent evaluation establishes decisions, artifacts,
  verification, recovery, and handoff for the recorded version. No capability in
  this baseline has that evidence; file presence is never sufficient.

Priorities are implementation recommendations: **P0** prevents an unsafe decision
or fabricated success; **P1** makes recurring work executable and recoverable;
**P2** improves specialist output after the core workflow is reliable. These are
content priorities, not GitHub labels or an instruction to change lifecycle state.

## Source inventory

Every role includes its [persona](../roles/), the shared
[harness protocol](../shared/skills/shared-harness-protocol/SKILL.md),
[handoff](../shared/commands/handoff.md) and [status](../shared/commands/status.md)
commands, and [SECURITY.md](../shared/standards/SECURITY.md). The shared MCP
[configuration](../shared/config/.mcp.json) is `{"mcpServers": {}}`: it provides
no MCP operations. Generated command skills are wrappers around command documents,
not additional task procedures.

The lists below inventory all 37 role skills and 12 role commands. None of the
role skill directories currently contains a supporting script, template, or
`references/` document; references are inline text or external links. Counts
exclude the shared skill, two shared commands, and generated wrappers.

### Nexus: 7 skills, 3 commands

- Persona and orchestration metadata: [agent.md](../roles/nexus/agent.md),
  [registry.json](../roles/nexus/registry.json) (Lore disabled by default).
- Core skills: [nexus-orchestration](../roles/nexus/skills/nexus-orchestration/SKILL.md),
  [nexus-triage](../roles/nexus/skills/nexus-triage/SKILL.md).
- Specialist skills: [nexus-doc-coauthoring](../roles/nexus/skills/nexus-doc-coauthoring/SKILL.md),
  [nexus-internal-comms](../roles/nexus/skills/nexus-internal-comms/SKILL.md),
  [nexus-skill-creator](../roles/nexus/skills/nexus-skill-creator/SKILL.md),
  [nexus-slack-gif-creator](../roles/nexus/skills/nexus-slack-gif-creator/SKILL.md),
  [nexus-xlsx](../roles/nexus/skills/nexus-xlsx/SKILL.md).
- Commands: [assign](../roles/nexus/commands/assign.md),
  [gate-approve](../roles/nexus/commands/gate-approve.md),
  [status-check](../roles/nexus/commands/status-check.md).
- Standards/references: shared security only; controller context fields and JSON
  examples live in the persona. No focused routing, capacity, or recovery reference.

### Forge: 9 skills, 4 commands

- Persona: [agent.md](../roles/forge/agent.md).
- Core skills: [forge-planning](../roles/forge/skills/forge-planning/SKILL.md),
  [forge-coding](../roles/forge/skills/forge-coding/SKILL.md),
  [forge-ci-fix](../roles/forge/skills/forge-ci-fix/SKILL.md).
- Specialist skills: [forge-algorithmic-art](../roles/forge/skills/forge-algorithmic-art/SKILL.md),
  [forge-canvas-design](../roles/forge/skills/forge-canvas-design/SKILL.md),
  [forge-frontend-design](../roles/forge/skills/forge-frontend-design/SKILL.md),
  [forge-mcp-builder](../roles/forge/skills/forge-mcp-builder/SKILL.md),
  [forge-skill-creator](../roles/forge/skills/forge-skill-creator/SKILL.md),
  [forge-web-artifacts-builder](../roles/forge/skills/forge-web-artifacts-builder/SKILL.md).
- Commands: [plan](../roles/forge/commands/plan.md),
  [segment-done](../roles/forge/commands/segment-done.md),
  [address_review](../roles/forge/commands/address_review.md),
  [ci_fix](../roles/forge/commands/ci_fix.md).
- Standards/references: [CODING.md](../roles/forge/standards/CODING.md) and shared
  security. Coding defaults are Rust-specific. MCP builder links the external
  specification and refers to SDK docs without a version or reproducible example.

### Sentinel: 6 skills, 1 command

- Persona: [agent.md](../roles/sentinel/agent.md).
- Core skills: [sentinel-review](../roles/sentinel/skills/sentinel-review/SKILL.md),
  [sentinel-criteria](../roles/sentinel/skills/sentinel-criteria/SKILL.md).
- Specialist skills: [sentinel-algorithmic-art](../roles/sentinel/skills/sentinel-algorithmic-art/SKILL.md),
  [sentinel-frontend-design](../roles/sentinel/skills/sentinel-frontend-design/SKILL.md),
  [sentinel-web-artifacts-builder](../roles/sentinel/skills/sentinel-web-artifacts-builder/SKILL.md),
  [sentinel-webapp-testing](../roles/sentinel/skills/sentinel-webapp-testing/SKILL.md).
- Command: [review](../roles/sentinel/commands/review.md).
- Standards/references: [CODING.md](../roles/sentinel/standards/CODING.md),
  [REVIEW.md](../roles/sentinel/standards/REVIEW.md), shared security, and inline
  review checklists. Criteria still refer to `CONTRACT.md` and `patterns.md`
  without establishing that the target project supplies them.

### Vessel: 6 skills, 2 commands

- Persona: [agent.md](../roles/vessel/agent.md).
- Core skills: [vessel-ci-gate](../roles/vessel/skills/vessel-ci-gate/SKILL.md),
  [vessel-merge-protocol](../roles/vessel/skills/vessel-merge-protocol/SKILL.md).
- Specialist skills: [vessel-internal-comms](../roles/vessel/skills/vessel-internal-comms/SKILL.md),
  [vessel-mcp-builder](../roles/vessel/skills/vessel-mcp-builder/SKILL.md),
  [vessel-pdf](../roles/vessel/skills/vessel-pdf/SKILL.md),
  [vessel-webapp-testing](../roles/vessel/skills/vessel-webapp-testing/SKILL.md).
- Commands: [check-ci](../roles/vessel/commands/check-ci.md),
  [merge](../roles/vessel/commands/merge.md).
- Standards/references: [REVIEW.md](../roles/vessel/standards/REVIEW.md), shared
  security, and inline merge checklist. Merge guidance references
  `scripts/sync-worktrees.sh`, which this runtime repository does not ship;
  do not assume it exists in the target project.

### Lore: 9 skills, 2 commands

- Persona: [agent.md](../roles/lore/agent.md).
- Core skills: [lore-documentation](../roles/lore/skills/lore-documentation/SKILL.md),
  [lore-changelog](../roles/lore/skills/lore-changelog/SKILL.md).
- Specialist skills: [lore-brand-guidelines](../roles/lore/skills/lore-brand-guidelines/SKILL.md),
  [lore-doc-coauthoring](../roles/lore/skills/lore-doc-coauthoring/SKILL.md),
  [lore-docx](../roles/lore/skills/lore-docx/SKILL.md),
  [lore-pdf](../roles/lore/skills/lore-pdf/SKILL.md),
  [lore-pptx](../roles/lore/skills/lore-pptx/SKILL.md),
  [lore-theme-factory](../roles/lore/skills/lore-theme-factory/SKILL.md),
  [lore-xlsx](../roles/lore/skills/lore-xlsx/SKILL.md).
- Commands: [document-pr](../roles/lore/commands/document-pr.md),
  [update-changelog](../roles/lore/commands/update-changelog.md).
- Standards/references: shared security; brand/theme instructions and changelog
  format live in skills. The changelog skill links Keep a Changelog, but supplies
  no rule for projects using generated releases such as this repository's
  [release process](../RELEASING.md).

## Task contracts and observed gaps

These rows describe the required task baseline, not newly available behavior.
Task IDs connect the inventory to the gap backlog below. Tools are required
capabilities to confirm in the consuming environment, not promised MCP names.

### Nexus tasks

| Task / coverage / source assets | Inputs and decisions | Tools and output artifact | Verification, failure recovery, handoff owner |
| --- | --- | --- | --- |
| N1 Intake and assignment — partial; triage, orchestration, assign, persona | Current issues, acceptance criteria, dependencies, `assignable_tickets`, worker capacity and recovery context. Decide eligibility, priority and one idle worker without duplicate assignment. | Repository issue read and controller-supplied context; one controller JSON decision with ticket, worker, issue URL and rationale. | Recheck eligibility/capacity and controller acceptance; stale status or no capacity means refresh/defer with reason. Ambiguous requirements go to the human via Nexus; accepted assignment goes to Forge. Missing: competing-ticket worked example and stale-context rule (G1). |
| N2 Monitor and recover — partial; status-check, persona, internal-comms | Workers, pending PRs, retries, timers, orphaned tickets and blockers. Decide resume, route to merge, defer or escalate. | Controller context and permitted repository reads; dated status/recovery decision with affected ticket and exact next action. | Reconcile observed state with the decision and bound retries; distinguish repairable setup from external prerequisites. Forge owns implementation recovery, Vessel PR recovery, Nexus human escalation. Missing: stale worker and exhausted retry examples (G1). |
| N3 Command gate — partial; gate-approve, orchestration, security | Exact proposed argv, working directory, affected scope, task need and authorization. Decide necessity, reversibility and permission. | Controller command-gate interface; one approve/reject decision tied to the suspended worker and request evidence. | Confirm decision targets the current request; policy denial or insufficient scope information requires rejection/clarification, not broader access. Nexus owns the decision; requesting worker resumes only through controller acknowledgement. Missing: unsafe-command example and diagnostic contract (G1/G8). |
| N4 Planning and communication artifacts — outline; coauthoring, internal-comms, xlsx, GIF and skill supervision | Source metrics/history, audience, output format, requested capability and delivery permission. Decide source sufficiency and whether the artifact helps the task. | Verified file/analysis/rendering tools; a source-linked plan, status report, workbook, GIF or capability proposal. Messaging requires a separately verified interface. | Validate claims, formulas, rendered output and requested destination. Missing sources/tools require a precise gap report; do not invent metrics or send through assumed Slack access. Nexus owns routing; Lore owns documentation production when enabled. Missing: executable examples and tool prerequisites (G2/G8). |

### Forge tasks

| Task / coverage / source assets | Inputs and decisions | Tools and output artifact | Verification, failure recovery, handoff owner |
| --- | --- | --- | --- |
| F1 Investigate and plan — partial; planning, plan, persona | Dispatch, current state, source, tests, actual branch and deployment target if relevant. Decide affected components, prerequisites, segments and acceptance checks. | Harness reads and repository/file reads; grounded plan at the supplied chat plan path, uploaded revision and round. | Each criterion maps to source and a check; missing deployment context yields a precise question. Rejected plans are revised using current feedback. Forge authors; Sentinel reviews. Missing: unfamiliar-repository and incomplete-deployment worked examples (G3). |
| F2 Implement and verify — partial; coding, segment-done, CODING | Approved plan/current building state, project conventions, toolchain and tests. Decide smallest change, meaningful checks and required dependencies. | Git, project build/test tools and available harness executor; code diff, committed head, test results and work summary. | Run actual project checks and preserve executor setup across temporary checkouts. A missing local dependency is repairable; fix setup before requesting review. Forge owns repair; Sentinel owns independent verification. Missing: test-selection/debugging reference and language-neutral standards (G3). |
| F3 Rework and PR handoff — partial; coding, ci-fix, address_review, ci_fix | Current PR branch/head, review findings, failed job details and harness state. Decide reproduction, conflicts, scope and whether the plan must change. | Git, check logs and harness PR/review interfaces; finding-to-fix mapping, new tested head and recorded PR. | Reproduce failures, repeat applicable gates for the new head, retain existing PR identity. Unresolvable external credentials/access go to Nexus; code/setup repairs remain Forge's. Missing: conflicting-feedback and bounded diagnostic examples (G3); state contradictions belong to X1. |
| F4 Specialist implementation — outline; frontend, artifacts, art, canvas, MCP builder and skill creator | Product/task requirements, existing design/protocol, target format and environment. Decide specialist workflow and required references. | Verified browser, compiler/SDK or artifact tools; working UI, visual artifact, MCP implementation or role asset. | Test representative use and error paths; inspect UI/artifact output. Missing SDK/browser/tool support requires setup or a precise fallback. Forge implements; Sentinel verifies. Missing: focused SDK/design/test references and invocation links (G4/G8). |

### Sentinel tasks

| Task / coverage / source assets | Inputs and decisions | Tools and output artifact | Verification, failure recovery, handoff owner |
| --- | --- | --- | --- |
| S1 Review plan — partial; review skill/command, criteria, persona | Exact stored revision/round, dispatch and relevant source. Decide criterion completeness, feasibility and prerequisites. | Harness reads and code inspection; criterion-to-evidence report and plan verdict. | Bind findings to reviewed inputs; incomplete plans require actionable rejection, not Sentinel rewriting the plan. Forge owns revision; Sentinel rechecks it. Missing: incomplete-plan example and tailored severity rules (G5). |
| S2 Independent implementation/PR verification — partial; review skill/command, criteria and standards | Approved plan, candidate head, executor results, PR diff and current round. Decide meaningful checks, evidence sufficiency and justified verdict. | Harness A2A verification and exact-head repository reads; report with command, head, exit/output and criterion result. | Reject failed, missing, timed-out or stale evidence. Diagnose malformed argv versus unavailable executor; Forge repairs setup/code, Nexus handles external access. Missing: executable failure/flaky-check examples and risk-based coverage guidance (G5). |
| S3 UI and diagnostic review — outline; webapp-testing, frontend critique, diagnostic artifacts/art | Target URL, UI criteria, candidate version, representative interactions and browser availability. Decide functional, accessibility and visual checks. | Verified browser/test harness and rendering tools; assertions, screenshots and actionable reproduction report. | Verify state-specific waits and behavior rather than only page load; unavailable browser means a recorded verification gap. Forge owns fixes; Sentinel reruns checks. Missing: complete reproduction fixture and diagnostics recovery (G5/G8). |

### Vessel tasks

| Task / coverage / source assets | Inputs and decisions | Tools and output artifact | Verification, failure recovery, handoff owner |
| --- | --- | --- | --- |
| V1 Inspect CI and reviews — partial/conflicting; check-ci, ci-gate, persona | Current PR/head, required checks, review policy, approvals and mergeability. Decide ready, pending, failed or missing evidence. | Controller GitHub integration, check/status and review reads; exact-head readiness report listing incomplete gates. | Re-read head before acting; missing/stale/timed-out checks cannot establish success. Failed jobs go to Forge; missing policy/access goes to Nexus. Missing: mixed-check report and absent-CI negative case (G6); conflicting success rule goes to X1. |
| V2 Merge and confirm — partial/conflicting; merge, merge-protocol, REVIEW | Ready PR, current tested head, required approvals, branch policy and permitted merge method. Decide whether authorization and evidence still hold. | Verified GitHub merge/read operations; confirmed merge SHA/URL and controller completion event. | Confirm remote merge before completion; head change invalidates old evidence. On ambiguous response, read remote state before retrying. Conflicts go to Forge; policy failures to Nexus/human. Missing: partial merge response and safe retry procedure (G6/G8); legacy worktree mutation goes to X1. |
| V3 Deployment/incident and reporting — outline; persona, internal-comms, MCP builder, webapp-testing, PDF | Explicit deployment request, target/environment, release identity, health criteria and rollback authorization. Decide whether deployment is in scope and a recovery is safe. | Verified deployment/read/health tools and renderer; observed deployment/health report, incident log or PDF. | Confirm running release and health; partial failure requires observed state and an authorized recovery path, never assumed rollback success. Vessel owns diagnostics; Nexus routes external action; Lore may document. Missing: target-specific runbook, permission boundary and inspected report example (G6/G8). |

### Lore tasks

| Task / coverage / source assets | Inputs and decisions | Tools and output artifact | Verification, failure recovery, handoff owner |
| --- | --- | --- | --- |
| L1 Document a change — outline; documentation, coauthoring, document-pr, persona | Merged PR/source revision, diff, existing docs, audience and claims. Decide changed behavior, authoritative source and output location. | Repository/source reads and documentation editor; source-linked documentation diff or ADR. | Check examples against source and resolve conflicting claims; missing PR context yields a precise source request. Lore owns writing; implementation owner validates technical claims, Nexus routes unresolved questions. Missing: source hierarchy and rerun/update contract (G7). |
| L2 Changelog/history — partial; changelog, update-changelog, persona | Verified merged change, source revision, existing entries and project release policy. Decide user impact, category and duplicate status. | Repository/release reads and text editor; one traceable entry following the project's format. | Compare with diff and existing entries; repeated execution must update or reuse the entry. Missing impact/source must remain unresolved, not invented. Lore owns entry; maintainers own publication. Missing: generated-release and missing-source examples (G7). |
| L3 Document and data artifacts — outline; docx, PDF, pptx, xlsx, brand, theme | Authoritative source/data, audience, format, theme and toolchain. Decide layout, calculations and reference reuse. | Verified generation, formula recalculation and rendering/inspection tools; document/deck/PDF/workbook plus QA evidence. | Inspect rendered pages/slides, check formulas/source totals and fix defects before delivery. Missing renderer or source data requires an explicit limitation or requested alternative format. Lore owns corrections and handoff to requester. Missing: render/repair loop, complete examples and tool setup (G7/G8). |

### Shared tasks

| Task / coverage / source assets | Inputs and decisions | Tools and output artifact | Verification, failure recovery, handoff owner |
| --- | --- | --- | --- |
| C1 Status and handoff — partial; shared protocol, status, handoff | Current state/revision/round/head, completed and pending work, dirty files, evidence and next recipient. Decide report-only versus authorized action and what the recipient needs next. | Available harness/context reads and Git; evidence-linked status or handoff with one next action and named owner. | Confirm receipt/state when a write is required; stale state requires reread, unavailable transport means no claimed delivery. Sender retains ownership until handoff is established; Nexus routes escalation. Missing: handoff payload schema, rerun behavior and role-specific examples (G9). |
| C2 Security and capability preflight — partial; SECURITY, protocol and role tool mentions | Requested operation, authorization, available tools, credential delivery and scoped data. Decide permitted operation and useful unavailable-tool path. | Capability inspection and authorized diagnostics; sanitized capability/error report. | No invented server, automatic scrubber or permission. Policy denial is not retried unchanged. Requesting role owns diagnosis; Nexus/human owns missing external access. Missing: verified safeguards and operation-specific fallbacks (G8/G9). |

## Tool and MCP needs

The [Dockerfile](../Dockerfile) supplies Git, curl, jq, Python and basic system
tools. OpenFlows programs are mounted externally; no agent CLI, Node toolchain,
browser, document libraries or MCP server is supplied by that Dockerfile.
Controller-side integrations and workspace tools are separate environments.
Never treat tools available in a maintainer's editor as proof of role availability.

| Consumer / tasks | Required operations and permission boundary | Current evidence and unavailable-tool path | Owner |
| --- | --- | --- | --- |
| Nexus N1–N3 | Issue/context reads; controller assignment/gate decisions; no direct worker store mutation | Persona/commands describe controller context, while orchestration skill describes store edits. No live controller interface verified here. Preserve a decision draft and request current context/interface through Nexus's operator. | #58 + #64; contradictions #17 |
| Forge F1–F4 | Harness state/plan/PR operations; Git and project-specific build/test/SDK tools in assigned workspace | Source instructions exist; external harness release and project toolchain must be checked at consumption. Repair local setup during permitted implementation; escalate unavailable external credentials/services precisely. | #59 + #64 |
| Sentinel S1–S3 | Harness review decisions and A2A commands in Forge; PR reads; browser checks where required | A2A syntax is documented, not executed by this baseline. No browser is bundled. Missing executor evidence prevents approval; request Forge repair rather than claim independent success. | #60 + #64 |
| Vessel V1–V3 | Exact-head GitHub checks/reviews/merge; explicit deployment operations only with target authorization | `check_ci_status`, `merge_pr` and `has_workflows` are named in skills without a configured MCP server here. Require controller capability evidence or report the missing operation; leave merge pending. | #61 + #64 |
| Lore L1–L3; Nexus N4; Vessel V3 | Source/history reads; document/data generation and rendering; messaging only where separately authorized | Library names are suggestions, not installed capabilities. Verify interpreter/libraries/renderers and destination access; request setup or an acceptable alternate artifact, and report unverified output. | #62 (Lore), #58 (Nexus), #61 (Vessel) + #64 |
| All C1–C2 | Harness handoff/status, scoped file reads/writes, diagnostic evidence without secret exposure | Empty shared MCP config; no shipped `agent-forge` implementation proves the security document's automatic scanning/history-rewrite claims. Do not rely on those claims; report the missing safeguard and use verified project checks. | #63 + #64 |

## Prioritized implementation backlog

Issue links in this section are owning implementation work, not claims of
completion. Each gap remains open until its owner provides the evidence in the
last column and applies the authoring contract to the selected assets.

| Gap / priority / tasks | Existing coverage and needed change | Owning issue | Required completion evidence |
| --- | --- | --- | --- |
| G1 P1 N1–N3 | Revise triage/orchestration and all three command playbooks; add a focused routing/recovery reference with input freshness, capacity, decision acknowledgements and bounded retries. | [#58](https://github.com/The-AgenticFlow/workspace-runtime/issues/58) | Multi-ticket routing trace including stale worker, no capacity and unsafe command; exact decision and recovery owner. |
| G2 P2 N4 | Extend specialist outlines with source-backed metrics/comms examples, capability supervision criteria and explicit load points for references. | [#58](https://github.com/The-AgenticFlow/workspace-runtime/issues/58) | Reproducible artifact with source checks and missing-data/tool case; no assumed messaging access. |
| G3 P1 F1–F3 | Revise coding standards and commands; add test-selection/debugging and setup/review recovery references, with repository-specific worked cases. | [#59](https://github.com/The-AgenticFlow/workspace-runtime/issues/59) | Multi-file change trace from plan to rework and PR handoff; setup failure fixed and retested. |
| G4 P2 F4 | Expand specialist skills through focused UI/SDK/artifact/skill-authoring references and explicit selection boundaries. | [#59](https://github.com/The-AgenticFlow/workspace-runtime/issues/59) | Working specialist example, inspected result, failure path and verified reference/tool versions. |
| G5 P0 S1–S3 | Revise criteria/standards and review workflow; add evidence/severity report templates and failing, flaky, stale-head and executor-diagnostic examples. Remove assumptions about target-project files. | [#60](https://github.com/The-AgenticFlow/workspace-runtime/issues/60) | Criterion-to-evidence verdict trace; incomplete plan and missing/stale evidence cannot approve. |
| G6 P0 V1–V3 | Revise CI/merge playbooks; add readiness report and partial-operation recovery runbook. Separate merge work from explicitly requested deployment capabilities. | [#61](https://github.com/The-AgenticFlow/workspace-runtime/issues/61) | Mixed-check/current-head decision and ambiguous merge response; no missing-signal success or unauthorized deployment. |
| G7 P1 L1–L3 | Revise documentation/changelog commands and artifact skills; add source reconciliation, idempotent entry and render/repair references. | [#62](https://github.com/The-AgenticFlow/workspace-runtime/issues/62) | Source-linked update/entry, missing-source response and generated artifact corrected after inspection. |
| G8 P0 all tool rows | Create a verified operation/permission/fallback reference per consuming environment; replace assumed tools and unsupported security automation claims. Keep shared config minimal. | [#64](https://github.com/The-AgenticFlow/workspace-runtime/issues/64), with content fixes in #58–#63 | Reproducible permitted read/write evidence, tool/interface versions, sanitization and missing-tool case in the consuming role environment. |
| G9 P1 C1–C2 | Revise shared status/handoff/security; add common evidence/payload templates and point-of-use reference links without copying role workflows. | [#63](https://github.com/The-AgenticFlow/workspace-runtime/issues/63) | All-role handoff/status scenario with rerun and unavailable transport; next owner and delivery status explicit. |
| G10 P1 all tasks | Create baseline/revised task cases and focused reference/example maintenance checks; existing tests establish packaging/metadata, not decisions or output quality. | [#65](https://github.com/The-AgenticFlow/workspace-runtime/issues/65) | Per-role multi-step and adverse evaluations with observable scoring, sanitized results and rerun instructions, including failures. |

### Findings routed outside this epic's content work

| Finding | Evidence and routing |
| --- | --- |
| X1 Lifecycle/state contradictions | Nexus orchestration says to edit worker slots while assign/gate commands return controller decisions. Vessel CI skill treats missing/unknown CI as success while check-ci/persona require current-head success. Shared status still mentions human testing approval; protocol marks it TODO. Forge rework commands describe setting submit separately. Route reconciliation and lifecycle validation to [#17](https://github.com/The-AgenticFlow/workspace-runtime/issues/17); role tickets consume its verified outcome. This inventory neither chooses a new lifecycle nor repairs those assets. |
| X2 Delivery/discovery and writer ownership | Live Coder command invocation, competing provisioning writers, and reference availability after packaging belong to [#30](https://github.com/The-AgenticFlow/workspace-runtime/issues/30) and the discovery contract. Content authors must still specify intended reference paths and loading; delivery proof is separate from task-quality proof. |

## Baseline evidence and maintenance

Source review covered every persona, core skill/command, specialist skill inventory,
standards and inline references, plus packaging/validation scripts. Maintainers can
reproduce the structural baseline from a configured checkout:

```sh
python3 scripts/validate.py
python3 -m unittest discover -s scripts -p 'test_*.py'
```

These checks validate metadata, command references and packaging/install behavior;
they do not score agent task selection, output quality, or live tool integrations.
No baseline/revised consuming-agent evaluation was run for #57. #65 owns that
evaluation system; role issues must collect task evidence as they change content.

OpenFlows maintainers own this matrix and the authoring contract. On any role,
shared workflow, tool-interface or reference change, update affected task IDs,
coverage, source revision and owning gaps in the same PR. Preserve old evaluation
results with their tested revisions rather than relabeling them as current.
Completion of #57 establishes this inventory and contract; it closes none of G1–G10,
X1 or X2 and changes no runtime/schema compatibility requirement.
