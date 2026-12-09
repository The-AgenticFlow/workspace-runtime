#!/usr/bin/env python3
"""Check source assets and create/validate a digest-pinned release manifest."""

import argparse
import json
import re
from pathlib import Path

import yaml
from command_skills import command_skills

ROOT = Path(__file__).resolve().parents[1]
ROLES = {"nexus", "forge", "sentinel", "vessel", "lore"}
SKILL_NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")


class UniqueKeysLoader(yaml.SafeLoader):
    """Reject duplicate front matter fields instead of silently replacing them."""


def construct_mapping(loader, node):
    mapping = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node)
        if not isinstance(key, str) or key in mapping:
            raise ValueError(f"Duplicate or invalid metadata key: {key!r}")
        mapping[key] = loader.construct_object(value_node)
    return mapping


UniqueKeysLoader.add_constructor(
    yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, construct_mapping
)


def validate_skill(path: Path) -> None:
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0] != "---":
        raise ValueError(f"{path}: missing YAML front matter")
    try:
        end = lines.index("---", 1)
    except ValueError as exc:
        raise ValueError(f"{path}: unclosed YAML front matter") from exc
    try:
        metadata = yaml.load("\n".join(lines[1:end]), Loader=UniqueKeysLoader)
    except (yaml.YAMLError, ValueError) as exc:
        raise ValueError(f"{path}: invalid YAML front matter: {exc}") from exc
    if not isinstance(metadata, dict):
        raise TypeError(f"{path}: front matter must be a mapping")
    name = metadata.get("name")
    description = metadata.get("description")
    if not isinstance(name, str) or len(name) > 64 or not SKILL_NAME.fullmatch(name):
        raise ValueError(f"{path}: invalid skill name: {name!r}")
    if name != path.parent.name:
        raise ValueError(
            f"{path}: name {name!r} differs from directory {path.parent.name!r}"
        )
    if (
        not isinstance(description, str)
        or not description.strip()
        or len(description) > 1024
    ):
        raise ValueError(f"{path}: missing or invalid description")


def validate_skills(directory: Path, prefix: str) -> None:
    if not directory.is_dir():
        raise ValueError(f"Missing skill directory: {directory}")
    skills = list(directory.iterdir())
    if not skills:
        raise ValueError(f"No skills in {directory}")
    for skill in skills:
        if not skill.is_dir() or not skill.name.startswith(prefix):
            raise ValueError(f"Unexpected skill entry: {skill}")
        path = skill / "SKILL.md"
        if not path.is_file():
            raise ValueError(f"Missing skill document: {path}")
        validate_skill(path)


def validate_command_references(command: Path, available_skills: set[str]) -> None:
    """A command's linked skills must be installed for the same role."""
    linked = re.findall(
        r"\.agents/skills/([a-z0-9]+(?:-[a-z0-9]+)*)/SKILL\.md",
        command.read_text(encoding="utf-8"),
    )
    for name in linked:
        if name not in available_skills:
            raise ValueError(f"{command}: missing linked skill {name}")


def validate(data, *, released=False):
    assert data["schema_version"] == 3
    assert re.fullmatch(r"\d+\.\d+\.\d+", data["runtime_version"])
    assert (ROOT / ".version").read_text().strip() == data["runtime_version"]
    assert set(data["roles"]) == ROLES and len(data["roles"]) == len(ROLES)
    assert set(data["images"]) == ROLES
    for role, image in data["images"].items():
        assert set(image["architectures"]) == {"linux/amd64", "linux/arm64"}
        assert (
            image["repository"] == f"ghcr.io/the-agenticflow/workspace-runtime-{role}"
        )
        if released:
            assert re.fullmatch(r"sha256:[0-9a-f]{64}", image["digest"])
        else:
            assert image["digest"] == "__IMAGE_DIGEST__"
    assert data["bootstrap"]["contract_version"] == 2
    assert data["bootstrap"]["credential_file"] == "/run/openflows/runtime.json"
    assert data["bootstrap"]["asset_install_command"] == "openflows-runtime install"
    assert data["bootstrap"]["asset_directory"] == ".openflows/artifacts"
    assert "harness" not in data
    assert data["programs"] == {
        "source": "openflows-release",
        "directory": "/opt/openflows/programs",
        "required": ["openflows", "openflows-harness"],
    }
    versions = data["compatibility"]["openflows_template_parameter_schema_versions"]
    min_manager_version = data["compatibility"]["minimum_manager_version"]
    assert all(isinstance(v, int) and v > 0 for v in versions)
    assert min_manager_version is None or (
        isinstance(min_manager_version, str) and bool(min_manager_version.strip())
    )
    if data["status"] == "compatible":
        assert versions
    else:
        assert data["status"] == "candidate" and not versions
    assert (ROOT / "runtime/lib/bootstrap.sh").is_file()
    assert (ROOT / "runtime/bin/openflows-credential-refresh").is_file()
    assert (ROOT / "runtime/VERSION").is_file()
    for role in ROLES:
        role_source = ROOT / "roles" / role
        assert (role_source / "agent.md").is_file()
        assert (role_source / "commands").is_dir()
        assert any((role_source / "commands").glob("*.md"))
        validate_skills(role_source / "skills", f"{role}-")
        generated = command_skills(ROOT, role)
        assert generated, f"No command skills for {role}"
        existing = {
            path.name
            for directory in (ROOT / "shared/skills", role_source / "skills")
            for path in directory.iterdir()
        }
        for path, content in generated.items():
            assert path.parent.name not in existing, f"Command skill collision: {path}"
            assert len(content) <= 65536, f"Command skill is too large: {path}"
        available = existing | {path.parent.name for path in generated}
        persona = (role_source / "agent.md").read_text(encoding="utf-8")
        for directory in (ROOT / "shared/commands", role_source / "commands"):
            for command in directory.glob("*.md"):
                if f"`{command.stem}`" not in persona:
                    raise ValueError(
                        f"{role_source / 'agent.md'}: missing command {command.stem}"
                    )
                validate_command_references(command, available)
    validate_skills(ROOT / "shared/skills", "shared-")
    for tree in (ROOT / "roles", ROOT / "shared"):
        for skill in tree.rglob("SKILL.md"):
            validate_skill(skill)
    assert (ROOT / "shared/skills/shared-harness-protocol/SKILL.md").is_file()
    mcp = json.loads((ROOT / "shared/config/.mcp.json").read_text())
    assert mcp == {"mcpServers": {}}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--digests-dir",
        type=Path,
        help="Directory containing one <role>.txt OCI digest per role",
    )
    args = parser.parse_args()
    template = json.loads((ROOT / "manifests/release.template.json").read_text())
    validate(template)
    if args.digests_dir:
        for role in ROLES:
            template["images"][role]["digest"] = (
                (args.digests_dir / f"{role}.txt").read_text().strip()
            )
        validate(template, released=True)
        (ROOT / "release-manifest.json").write_text(
            json.dumps(template, indent=2) + "\n"
        )
        print("Wrote release-manifest.json")
    else:
        print("Runtime assets and manifest template valid")


if __name__ == "__main__":
    main()
