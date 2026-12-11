---
name: vessel-ci-gate
description: Inspect current-head CI evidence and missing signals before a Vessel merge decision.
---

# CI gate

Load `workspace/shared-tool-capabilities`, or read
`.agents/skills/shared-tool-capabilities/SKILL.md` if skill loading is unavailable.
Apply the Vessel reference before choosing a CI/workflow read interface. Internal
GitHub client methods are not automatically exposed MCP tools.

Identify the pending PR and actual head from current controller context. Use only
the available authorized controller integration to obtain workflow/check results,
required-check policy, reviews and mergeability. If an operation or its access is
unavailable, preserve the PR/head and exact missing capability for Nexus/operator;
do not claim checks ran or infer success from an empty result.

Report successful, failing, pending and missing/timed-out required checks
separately, with their head and source. A workflow directory or old green result
does not establish current-head required-check success. Missing CI configuration
requires a precise CI-setup report, not a synthetic successful status.

Follow `/check-ci` and the persona's current-head merge gate for the role decision.
Rework belongs to Forge through the existing controller workflow. Resume checks
on the workflow's trigger or bounded configured retry; do not poll an unchanged
authentication error or manufacture a result to end a timeout.
