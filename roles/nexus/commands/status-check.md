---
name: status-check
description: Report Nexus progress, deferred exceptions and the next supported controller action using current evidence.
---

# /status-check

Load `workspace/nexus-orchestration`, or read
`.agents/skills/nexus-orchestration/SKILL.md` if skill loading is unavailable.
Apply its reporting template, recovery classification and routing procedure.

Inputs: current tickets, prepared assignable work, actual slots, CI flags, rework,
review delivery, ready PRs, gates and recovery diagnostics. Identify the snapshot
source/time or mark unavailable; do not infer live state from chat summaries.

Report counts by actual state, source-bound progress and each unresolved exception
with one next owner/action. Distinguish implementation report, PR opened, ready for
Vessel evaluation and confirmed merge. Use only supplied times and configured
thresholds; do not invent timers, crash diagnoses or completion signals.

If a next controller decision is requested, end with exactly one supported JSON
object after applying routing and gate limits. For a report-only request, preserve
the report without an invented mutation. On resume/rerun, reread actual state,
compare the last confirmed outcome and update the same handoff; do not replay an
old assignment or approval merely because acknowledgement is absent.
