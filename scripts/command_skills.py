"""Expose command documents through Coder's workspace skill discovery."""

import json
import re
from pathlib import Path

SKILL_NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")


def command_skill(command: Path) -> tuple[str, bytes]:
    lines = command.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0] != "---":
        raise ValueError(f"{command}: missing command front matter")
    try:
        end = lines.index("---", 1)
    except ValueError as exc:
        raise ValueError(f"{command}: unclosed command front matter") from exc
    metadata = {}
    for line in lines[1:end]:
        key, separator, value = line.partition(": ")
        if not separator or key in metadata or key not in {"name", "description"}:
            raise ValueError(f"{command}: invalid command front matter")
        metadata[key] = value
    name = metadata.get("name")
    description = metadata.get("description")
    if name != command.stem or not description:
        raise ValueError(f"{command}: name or description differs from filename")
    alias = name.replace("_", "-")
    if not SKILL_NAME.fullmatch(alias):
        raise ValueError(f"{command}: invalid command alias {alias!r}")
    content = (
        f"---\nname: {alias}\n"
        f"description: {json.dumps(description)}\n---\n\n"
        f"# /{alias}\n\n"
        f"Read `.agents/commands/{command.name}` in the workspace, then follow "
        "that command document for the current request. Its instructions are "
        "the authoritative workflow.\n"
    )
    return alias, content.encode("utf-8")


def command_skills(source: Path, role: str) -> dict[Path, bytes]:
    generated = {}
    for directory in (source / "shared/commands", source / "roles" / role / "commands"):
        for command in sorted(directory.glob("*.md")):
            alias, content = command_skill(command)
            target = Path("plugin/skills") / alias / "SKILL.md"
            if target in generated:
                raise ValueError(f"Duplicate command skill: {alias}")
            generated[target] = content
    return generated
