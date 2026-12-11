# OpenFlows Workspace Runtime

**The agent instructions and workspace images behind [OpenFlows](https://github.com/The-AgenticFlow/openflows).**

OpenFlows turns GitHub issues into reviewed pull requests in [Coder](https://coder.com) workspaces. This repository builds and publishes five role-specific images for that workflow. Each image bundles its role's instructions and tools with the skills, commands, and standards shared across the team.

| Role | What it does |
| --- | --- |
| **Nexus** | Assigns work and coordinates the team. |
| **Forge** | Plans and implements changes. |
| **Sentinel** | Reviews plans, code, and tests. |
| **Vessel** | Checks CI and merges approved work. |
| **Lore** | Maintains documentation and project history when enabled. |

## What's in an image

Each image contains one role's assets from [`roles/`](roles), common assets from [`shared/`](shared), and the runtime bootstrap. The `openflows` and `openflows-harness` programs come from the selected OpenFlows release. Provisioning must mount both programs at `/opt/openflows/programs` before bootstrap starts; the bootstrap adds that directory to `PATH` and checks for the programs before dispatch. The runtime image does not download or install them.

`openflows-runtime install` copies the packaged assets to `$HOME/.openflows/artifacts`. The image's role is fixed at build time, so an install cannot select another role. Published releases include five images and a schema 3 manifest that records their digests, the external program source, and compatibility information. Existing workspaces keep their pinned versions; see [release and rollback policy](RELEASING.md).

Role and shared command documents are installed in `.agents/commands`. Each command also has a generated Coder workspace skill in `.agents/skills`, so agents can discover an entry point through `read_skill` and the chat `/` menu. The skill directs the agent to read and perform the command document; referenced skills are loaded and applied before the agent continues. Controller directives and agents can still read the Markdown command file directly when the skill is unavailable. For example, `/plan` uses `.agents/commands/plan.md`; the legacy `ci_fix` directive maps to `read_skill("workspace/ci-fix")` and `.agents/commands/ci_fix.md`. See the [asset discovery contract](docs/role-asset-discovery.md) for delivery paths.

The [role asset discovery contract](docs/role-asset-discovery.md) maps each
source asset through image, artifacts, and workspace paths to its actual agent
consumer. It also records the checks still needed in live Coder chats.

This schema 3 contract requires the paired OpenFlows template and Manager integration. Existing OpenFlows releases that expect schema 2 and binaries in the runtime image must continue using their pinned runtime releases.

The [role tool matrix](docs/role-tools.md) records verified local capabilities,
controller and optional-tool gaps, permission boundaries, and reproducible checks.
Each persona loads the shared tool-capabilities skill before selecting an interface.

## Explore the repository

| Path | Contents |
| --- | --- |
| [`roles/<role>/`](roles) | Agent instructions, skills, commands, and role-specific standards. |
| [`shared/`](shared) | Skills, commands, security standard, and a Coder MCP configuration included in every image. |
| [`scripts/`](scripts) | Role packaging, asset installation, and validation. |
| [`manifests/`](manifests) | Versioned release manifest schema and template. |

For agent-content work, start with the [role capability matrix](docs/role-capability-matrix.md)
and [asset authoring contract](docs/asset-quality-contract.md). They inventory
current coverage, assign gaps to implementation issues, and define evidence
required for new and revised assets.

The [agent asset evaluation guide](docs/agent-asset-evaluations.md) covers repeatable
offline role tasks, evidence-based scoring, and reference/interface maintenance checks.

## Check a local build

From a checkout of this repository, with Python 3 and Docker installed:

```sh
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r scripts/requirements-validate.txt
python3 scripts/validate.py
docker build --platform linux/amd64 --build-arg ROLE=forge -t workspace-runtime-forge:dev .
docker run --rm workspace-runtime-forge:dev openflows-runtime check
```

Replace `forge` with `nexus`, `sentinel`, `vessel`, or `lore` to check another role. The [contribution guide](CONTRIBUTING.md) covers asset ownership and review requirements; [release guidance](RELEASING.md) covers publishing and rollback.

## License

[MIT](LICENSE).
