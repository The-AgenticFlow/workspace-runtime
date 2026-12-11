# Conditional UI and diagnostic evidence

Apply only the section needed for the assigned review. Tool examples are not an
installed inventory. Discover the actual browser/renderer/SDK and use only exposed
interfaces within the runtime permissions. Source remains read-only.

## UI

Bind the target URL/build/version to the reviewed candidate. An old deployment
cannot prove the new head; a missing mapping is an evidence gap. Read existing
components, design tokens and acceptance criteria before judging appearance.
Do not impose a different font, framework, visual style or personal preference.

Select representative interactions and states: requested success behavior, invalid
input, loading/empty/error handling, keyboard/focus and applicable accessibility
requirements, responsive layout where in scope. Use actual assertions for behavior
and inspect rendered output for visual criteria. A build pass or static screenshot
cannot prove a form submits correctly or an interaction is accessible.

With available browser tools, inspect current DOM/rendered state, use stable
semantic locators, act within the authorized fixture and observe the result before
choosing the next action. Wait for a specific condition or readiness signal rather
than requiring network idle on a polling/streaming app. Do not invent an unavailable
Playwright API or require a particular headless/synchronous mode for every tool.

Record target/version, viewport where relevant, action/expected/actual behavior,
console/network diagnostics and the inspected screenshot/artifact reference. Never
submit real purchases, messages or unrelated external mutations as a UI check.
Use authorized test fixtures. Missing browser/dependency setup goes to Forge for
repair in building; unavailable external credentials/target goes to its owner.
Until required behavior/rendered evidence exists, keep that criterion unverified.

## Diagnostics

Prefer a concise reproduction and evidence-linked report over an unrelated demo
application. Inspect supplied reproduction artifacts and compare them with the
real code/target. A standalone recreated UI can demonstrate a hypothesis, but does
not prove the deployed candidate has the same defect or fix.

Do not create source, install a renderer, write dashboards into the repository or
alter tests under the guise of review. Propose a minimal test/reproduction in the
review report for Forge to implement. Use existing authorized screenshot/trace
outputs and permitted report destinations; a denied output path needs diagnosis,
not a disguised filename or another worker to bypass policy.

Only visualize actual supplied metrics with their source/head, units, denominator
and missing-data limits. Avoid implying coverage, timing or severity from invented
values or a decorative animation. Inspect the generated visual when tools permit;
if rendering/preview is unavailable, retain the useful report and name what remains
uninspected. Visual generation never grants messaging/publication permission.
