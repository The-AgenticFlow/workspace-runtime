# Conditional specialist procedures

Owner: OpenFlows maintainers (Forge/runtime). Callers: coding and the relevant
specialist skill. Reviewed 2026-12-10; refresh on project design system, SDK,
artifact format, renderer, protocol, permissions or tool versions. Common gates
and delivery: [delivery-contract.md](delivery-contract.md). Do not load every
section or add specialist work merely because a change touches a UI or tool.

| Requested work | Select skill / section |
| --- | --- |
| Product UI/component | forge-frontend-design, UI below |
| Stateful browser artifact | forge-web-artifacts-builder, Artifacts below |
| Generative visual or layout design | forge-algorithmic-art / forge-canvas-design, Visuals below |
| MCP implementation/integration | forge-mcp-builder, MCP below |
| Reusable agent capability | forge-skill-creator, Skills below |

## UI

Inspect the actual framework/components, design tokens, interaction requirements
and available browser/test tools. Reuse established project design and versions;
do not impose a new font/library/style to satisfy a generic aesthetic rule. Plan
loading, empty, invalid, error and success behavior. Verify real interactions,
keyboard/focus/accessibility, responsive layout and relevant performance with
available project checks and rendered inspection. A build or screenshot alone
does not prove the interaction. If browser support is unavailable, preserve code
checks and explicit unverified UI criteria rather than claim visual success.

## Artifacts

Choose the requested delivery format and the smallest appropriate project-native
stack. No React/Node/bundler or component library is installed by this skill. Use
the target project's existing versions and actual build/export process. Exercise
state transitions, forms and persistence/export seams where relevant, inspect
the delivered artifact and record reproducible commands, source data and limits.
Unreachable data or an absent renderer needs a specific permitted fallback/owner;
never invent live data or label an uninspected export complete.

## Visuals

Establish the source meaning, audience, visual constraints and requested output
before choosing layout, generative technique or seed. Use actual available tools;
P5 or a canvas library is optional, not implied. Preserve seed/parameters when
reproducibility matters, inspect contrast/legibility/crop/loop or interactions,
and check the final format/dimensions. A diagnostic visual must correspond to
source facts. Missing data/tools or preview remains an explicit gap; do not
substitute unsupported metrics or a format that fails the request.

## MCP

Identify actual consumer operations and whether an existing CLI/controller path
already satisfies the need. Inspect the project-pinned SDK and protocol/transport
documentation before selecting implementation; do not assume a generic SSE/HTTP
name or `npx` is compatible/installed. Record authoritative source/version, schema,
credential delivery and least permitted scope. The shared MCP config is empty.

Exercise representative scoped read/write, invalid arguments, denied scope,
authentication/transport failure and uncertain-write recovery in the intended
consumer/staging environment. An editor-host test or implementation file alone
does not establish role availability. Configure only an authorized, validated
consumer, preserve unrelated `.mcp.json`, and never embed credentials or expose
administrator access just to make a server work. If qualification is missing,
preserve implementation/evidence and the precise missing operation/owner rather
than claiming the server is available.

## Skills

Establish a repeated task need, trigger/boundary, intended role/consumer and the
minimum useful procedure. Reuse existing guidance; put detailed conditional material
in a reference linked at its point of use. Preserve repository metadata/name and
packaging conventions; no invented plugin manifest or live registry edit.

Verify caller/reference paths and actual installation, then evaluate a realistic
task and adverse case using the intended asset without supplying expected answers.
Record source inputs, decisions, artifacts, errors and recovery; revise based on
observed failures. File presence and metadata validity do not prove agent quality.
Missing tool/delivery qualification remains a gap with a specific owner, not a
reason to broaden permissions or imply automatic external activation.
