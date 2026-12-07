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

Each image contains one role's assets from [`roles/`](roles) plus common assets from [`shared/`](shared). It also includes the `openflows-harness` and `openflows` binaries. Coder starts the workspace agent; the runtime image provides the role assets and coordination tools it uses.

`openflows-runtime install` copies the packaged assets to `$HOME/.openflows/artifacts`. The image's role is fixed at build time, so an install cannot select another role. Published releases include five images and a manifest that records their digests and compatibility information. Existing workspaces keep their pinned versions; see [release and rollback policy](RELEASING.md).

The current OpenFlows Terraform templates do not yet consume these images; connecting them to workspaces is a separate migration.

## Explore the repository

| Path | Contents |
| --- | --- |
| [`roles/<role>/`](roles) | Agent instructions, skills, commands, hooks, and role-specific standards. |
| [`shared/`](shared) | Skills, commands, security standard, and MCP template included in every image. |
| [`scripts/`](scripts) | Role packaging, asset installation, and validation. |
| [`manifests/`](manifests) | Versioned release manifest schema and template. |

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
