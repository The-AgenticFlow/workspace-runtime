# Changelog

## Unreleased

- Document the five-role capability baseline, prioritized content gaps, and asset authoring contract for new and revised agent guidance (#57).
- Decouple role images from OpenFlows program releases; declare external program delivery in a schema 3 runtime manifest.
- Correct skill metadata names for all five roles and shared skills so packaged skills match their installed directories.
- Install role personas in Coder's home instructions and define precedence over conflicting project instructions.

## 3.1.0 (2026-12-11)

<!-- Release notes generated using configuration in .github/release.yml at main -->

## What's Changed
### Other Changes
* feat(agents): define shared status and handoff contracts (#63) by @Ngha-Boris in https://github.com/The-AgenticFlow/workspace-runtime/pull/67


**Full Changelog**: https://github.com/The-AgenticFlow/workspace-runtime/compare/v3.0.0...v3.1.0

## 3.0.0 (2026-12-11)

<!-- Release notes generated using configuration in .github/release.yml at main -->

## What's Changed
### Other Changes
* feat(runtime)!: expose role commands as Coder skills by @Christiantyemele in https://github.com/The-AgenticFlow/workspace-runtime/pull/52
* fix(runtime): make role persona precedence explicit by @Christiantyemele in https://github.com/The-AgenticFlow/workspace-runtime/pull/54
* docs: define role capability matrix and asset quality contract (#57) by @Ngha-Boris in https://github.com/The-AgenticFlow/workspace-runtime/pull/66
* feat(agents): validate role tool capabilities and fallbacks (#64) by @Ngha-Boris in https://github.com/The-AgenticFlow/workspace-runtime/pull/68

## New Contributors
* @Ngha-Boris made their first contribution in https://github.com/The-AgenticFlow/workspace-runtime/pull/66

**Full Changelog**: https://github.com/The-AgenticFlow/workspace-runtime/compare/v2.0.0...v3.0.0

## 2.0.0 (2026-12-08)

<!-- Release notes generated using configuration in .github/release.yml at main -->

## What's Changed
### Other Changes
* fix(release): publish compatible runtime manifests by default by @Christiantyemele in https://github.com/The-AgenticFlow/workspace-runtime/pull/48
* refactor!: align role assets with Coder discovery by @Christiantyemele in https://github.com/The-AgenticFlow/workspace-runtime/pull/50


**Full Changelog**: https://github.com/The-AgenticFlow/workspace-runtime/compare/v1.0.0...v2.0.0

## 1.0.0 (2026-12-07)

<!-- Release notes generated using configuration in .github/release.yml at main -->

## What's Changed
### Other Changes
* ci(runtime)!: add gated manifest promotion workflow by @Christiantyemele in https://github.com/The-AgenticFlow/workspace-runtime/pull/46


**Full Changelog**: https://github.com/The-AgenticFlow/workspace-runtime/compare/v0.5.1...v1.0.0

## 0.5.1 (2026-12-07)

<!-- Release notes generated using configuration in .github/release.yml at main -->

## What's Changed
### Other Changes
* ci: validate skill metadata and role asset layouts by @Christiantyemele in https://github.com/The-AgenticFlow/workspace-runtime/pull/41


**Full Changelog**: https://github.com/The-AgenticFlow/workspace-runtime/compare/v0.5.0...v0.5.1

## 0.5.0 (2026-12-07)

<!-- Release notes generated using configuration in .github/release.yml at main -->

## What's Changed
### Features
* feat(runtime): decouple role images from OpenFlows programs by @Christiantyemele in https://github.com/The-AgenticFlow/workspace-runtime/pull/43


**Full Changelog**: https://github.com/The-AgenticFlow/workspace-runtime/compare/v0.4.2...v0.5.0

## 0.4.2 (2026-12-04)

<!-- Release notes generated using configuration in .github/release.yml at main -->

## What's Changed
### Other Changes
* fix(skills): align metadata names with role directories by @Christiantyemele in https://github.com/The-AgenticFlow/workspace-runtime/pull/38


**Full Changelog**: https://github.com/The-AgenticFlow/workspace-runtime/compare/v0.4.1...v0.4.2

## 0.4.1 (2026-11-30)

<!-- Release notes generated using configuration in .github/release.yml at main -->

## What's Changed
### Dependencies
* chore(deps): bump python from 3.12-alpine to 3.15-alpine by @dependabot[bot] in https://github.com/The-AgenticFlow/workspace-runtime/pull/21
* chore(deps): bump actions/download-artifact from 4.3.0 to 8.0.2 by @dependabot[bot] in https://github.com/The-AgenticFlow/workspace-runtime/pull/22
* chore(deps): bump googleapis/release-please-action from 4.4.1 to 5.0.0 by @dependabot[bot] in https://github.com/The-AgenticFlow/workspace-runtime/pull/23
* chore(deps): bump docker/setup-buildx-action from 3.12.0 to 4.4.1 by @dependabot[bot] in https://github.com/The-AgenticFlow/workspace-runtime/pull/24
* chore(deps): bump actions/upload-artifact from 4.6.2 to 7.0.2 by @dependabot[bot] in https://github.com/The-AgenticFlow/workspace-runtime/pull/25
* chore(deps): bump debian from `a72b443` to `8aa5a7b` by @dependabot[bot] in https://github.com/The-AgenticFlow/workspace-runtime/pull/28


**Full Changelog**: https://github.com/The-AgenticFlow/workspace-runtime/compare/v0.4.0...v0.4.1
## 0.4.0 (2026-11-23)

<!-- Release notes generated using configuration in .github/release.yml at main -->

## What's Changed
### Other Changes
* feat(runtime): bump bundled openflows to 1.9.0 by @NkwaTambe in https://github.com/The-AgenticFlow/workspace-runtime/pull/26


**Full Changelog**: https://github.com/The-AgenticFlow/workspace-runtime/compare/v0.3.1...v0.4.0

## 0.3.1 (2026-11-17)

<!-- Release notes generated using configuration in .github/release.yml at main -->

## What's Changed
### Other Changes
* fix(docker): remove unused openssh-client flagged by Trivy CVE-2026-60002 by @NkwaTambe in https://github.com/The-AgenticFlow/workspace-runtime/pull/19


**Full Changelog**: https://github.com/The-AgenticFlow/workspace-runtime/compare/v0.3.0...v0.3.1

## 0.3.0 (2026-11-17)

<!-- Release notes generated using configuration in .github/release.yml at main -->

## What's Changed
### Other Changes
* feat(runtime): bundle bootstrap library, controller binary, and schema-2 compatibility by @NkwaTambe in https://github.com/The-AgenticFlow/workspace-runtime/pull/16

## New Contributors
* @NkwaTambe made their first contribution in https://github.com/The-AgenticFlow/workspace-runtime/pull/16

**Full Changelog**: https://github.com/The-AgenticFlow/workspace-runtime/compare/v0.2.1...v0.3.0

## 0.2.1 (2026-11-16)

<!-- Release notes generated using configuration in .github/release.yml at main -->

## What's Changed
### Dependencies
* chore(deps): bump actions/checkout from 4.4.0 to 7.0.1 by @dependabot[bot] in https://github.com/The-AgenticFlow/workspace-runtime/pull/1
* chore(deps): bump docker/login-action from 3.7.0 to 4.8.0 by @dependabot[bot] in https://github.com/The-AgenticFlow/workspace-runtime/pull/2
* chore(deps): bump docker/build-push-action from 6.19.2 to 7.4.0 by @dependabot[bot] in https://github.com/The-AgenticFlow/workspace-runtime/pull/3
* chore(deps): bump actions/attest-build-provenance from 3.0.0 to 4.2.2 by @dependabot[bot] in https://github.com/The-AgenticFlow/workspace-runtime/pull/4

## New Contributors
* @dependabot[bot] made their first contribution in https://github.com/The-AgenticFlow/workspace-runtime/pull/1

**Full Changelog**: https://github.com/The-AgenticFlow/workspace-runtime/compare/v0.2.0...v0.2.1

## 0.2.0 (2026-11-15)

<!-- Release notes generated using configuration in .github/release.yml at main -->

## What's Changed
### Features
* feat: credit contributors in release changelog by @Christiantyemele in https://github.com/The-AgenticFlow/workspace-runtime/pull/10
### Other Changes
* chore: assign workspace runtime code ownership to NkwaTambe by @Christiantyemele in https://github.com/The-AgenticFlow/workspace-runtime/pull/12
* refactor: slim role images and remove Claude Code runtime by @Christiantyemele in https://github.com/The-AgenticFlow/workspace-runtime/pull/14
* ci: enforce runtime source quality and workflow security by @Christiantyemele in https://github.com/The-AgenticFlow/workspace-runtime/pull/13


**Full Changelog**: https://github.com/The-AgenticFlow/workspace-runtime/compare/v0.1.0...v0.2.0

## 0.1.0 (2026-11-14)


### Features

* package role-specific workspace runtime images ([#7](https://github.com/The-AgenticFlow/workspace-runtime/issues/7)) ([8741757](https://github.com/The-AgenticFlow/workspace-runtime/commit/87417571ff2022ffe11686519daf9a2177f54236))


### Bug Fixes

* validate release PR titles and dispatch CI ([#9](https://github.com/The-AgenticFlow/workspace-runtime/issues/9)) ([443bf54](https://github.com/The-AgenticFlow/workspace-runtime/commit/443bf548db2a02b53bf7210ee520b482dbd61501))

## Changelog

Release Please adds entries when a release PR is prepared.
