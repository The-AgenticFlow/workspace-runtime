"""Compare a role image and its install output with the source asset contract."""

from __future__ import annotations

import argparse
from pathlib import Path

from command_skills import command_skills
from validate import ROLES, ROOT


def files(root: Path) -> dict[Path, bytes]:
    return {
        path.relative_to(root): path.read_bytes()
        for path in root.rglob("*")
        if path.is_file()
    }


def source_files(role: str) -> dict[Path, bytes]:
    """Map source assets to their expected image paths without using the packager."""
    expected = {Path(".version"): (ROOT / ".version").read_bytes()}
    role_root = ROOT / "roles" / role
    expected[Path("agent/agents") / f"{role}.agent.md"] = (
        role_root / "agent.md"
    ).read_bytes()
    registry = role_root / "registry.json"
    if registry.is_file():
        expected[Path("agent/registry.json")] = registry.read_bytes()

    sources = (
        (ROOT / "shared/standards", Path("agent/standards")),
        (role_root / "standards", Path("agent/standards")),
        (ROOT / "shared/skills", Path("plugin/skills")),
        (role_root / "skills", Path("plugin/skills")),
        (ROOT / "shared/commands", Path("plugin/commands")),
        (role_root / "commands", Path("plugin/commands")),
    )
    for source, destination in sources:
        if source.is_dir():
            for file in source.rglob("*"):
                if file.is_file():
                    target = destination / file.relative_to(source)
                    if target in expected:
                        raise ValueError(f"Duplicate source asset: {target}")
                    expected[target] = file.read_bytes()
    expected[Path("plugin/mcp/.mcp.json")] = (
        ROOT / "shared/config/.mcp.json"
    ).read_bytes()
    for target, content in command_skills(ROOT, role).items():
        if target in expected:
            raise ValueError(f"Duplicate source asset: {target}")
        expected[target] = content
    return expected


def installed_path(path: Path) -> Path | None:
    if path == Path(".version"):
        return None
    if path.parts[0] == "agent":
        return Path("orchestration") / path
    return path


def compare(label: str, expected: dict[Path, bytes], actual: dict[Path, bytes]) -> None:
    missing = sorted(expected.keys() - actual.keys())
    extra = sorted(actual.keys() - expected.keys())
    changed = sorted(
        path
        for path in expected.keys() & actual.keys()
        if expected[path] != actual[path]
    )
    if missing or extra or changed:
        raise ValueError(
            f"{label} differs: missing={missing}, extra={extra}, changed={changed}"
        )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--role", required=True, choices=sorted(ROLES))
    parser.add_argument("--packaged", type=Path, required=True)
    parser.add_argument("--installed", type=Path, required=True)
    args = parser.parse_args()
    expected = source_files(args.role)
    compare("Packaged assets", expected, files(args.packaged))
    installed = {
        target: content
        for path, content in expected.items()
        if (target := installed_path(path)) is not None
    }
    compare("Installed assets", installed, files(args.installed))
    print(f"{args.role} packaged and installed assets match source")


if __name__ == "__main__":
    main()
