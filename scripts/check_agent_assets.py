#!/usr/bin/env python3
"""Check installed-layout links, JSON examples and selected interface drift."""

import argparse
import json
import re
import shutil
import subprocess
import tempfile
from pathlib import Path
from urllib.parse import unquote, urlsplit

from package_role import package
from validate import ROLES

ROOT = Path(__file__).resolve().parents[1]
RULES = ROOT / "docs/asset-interface-checks.json"


def anchors(text):
    found = set()
    counts = {}
    for heading in re.findall(r"^ {0,3}#{1,6}\s+(.+?)\s*#*\s*$", text, re.MULTILINE):
        slug = re.sub(r"[^\w\- ]", "", heading.lower()).replace(" ", "-")
        count = counts.get(slug, 0)
        counts[slug] = count + 1
        found.add(f"{slug}-{count}" if count else slug)
    found.update(re.findall(r'<a\s+(?:id|name)=[\'"]([^\'"]+)', text))
    return found


def targets(text):
    # Deliberately a focused Markdown subset: inline links and reference definitions.
    # Exclude fenced illustrative snippets from link validation.
    prose = re.sub(r"^```[^\n]*\n.*?^```\s*$", "", text, flags=re.MULTILINE | re.DOTALL)
    links = re.findall(r"""\]\((<[^>]+>|[^\s)]+)(?:\s+['"][^\n]*?['"])?\)""", prose)
    links += re.findall(r"^\s{0,3}\[[^\]]+\]:\s*(<[^>]+>|\S+)", prose, re.MULTILINE)
    return [link.strip("<>") for link in links]


def link_errors(path, root):
    text = path.read_text()
    errors = []
    for target in targets(text):
        parsed = urlsplit(target)
        if parsed.scheme or parsed.netloc:
            continue  # External availability needs its own authenticated check.
        destination = (
            (path.parent / unquote(parsed.path)).resolve() if parsed.path else path
        )
        if root.resolve() not in destination.parents and destination != root.resolve():
            errors.append(f"link escapes role bundle: {target}")
        elif not destination.exists():
            errors.append(f"missing link: {target}")
        elif (
            parsed.fragment
            and destination.suffix == ".md"
            and unquote(parsed.fragment) not in anchors(destination.read_text())
        ):
            errors.append(f"missing heading: {target}")
    for target in re.findall(r"`(\.agents/(?:skills|commands)/[\w./-]+)`", text):
        if not (root / target).exists():
            errors.append(f"missing workspace path: {target}")
    for name in re.findall(r"[\"`\']workspace/([a-z0-9][a-z0-9-]*)[\"`\']", text):
        if not (root / ".agents/skills" / name / "SKILL.md").is_file():
            errors.append(f"missing workspace skill: {name}")
    return errors


def inspect_tree(root, rules):
    errors, warnings = [], []
    for path in sorted(root.rglob("*.md")):
        label = str(path.relative_to(root))
        errors += [f"{label}: {error}" for error in link_errors(path, root)]
        text = path.read_text()
        for block in re.findall(
            r"^```json\s*\n(.*?)^```", text, re.MULTILINE | re.DOTALL
        ):
            try:
                json.loads(block)
            except json.JSONDecodeError as exc:
                errors.append(f"{label}: invalid JSON example: {exc}")
        shell = "\n".join(
            re.findall(
                r"^```(?:bash|sh|shell)\s*\n(.*?)^```", text, re.MULTILINE | re.DOTALL
            )
        )
        for rule in rules["obsolete_shell_examples"]:
            if re.search(rule["pattern"], shell):
                warnings.append(f"{label}: {rule['reason']} Owner: {rule['owner']}")
    return errors, warnings


def check(source, roles, rules):
    errors, warnings = [], []
    for role in roles:
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            packaged, workspace = base / "packaged", base / "workspace"
            package(role, source, packaged)
            workspace.mkdir()
            shutil.copytree(packaged / "plugin/skills", workspace / ".agents/skills")
            shutil.copytree(
                packaged / "plugin/commands", workspace / ".agents/commands"
            )
            shutil.copytree(packaged / "agent/standards", workspace, dirs_exist_ok=True)
            shutil.copy2(
                packaged / "agent/agents" / f"{role}.agent.md", workspace / "persona.md"
            )
            found, stale = inspect_tree(workspace, rules)
            errors += [f"{role}/{item}" for item in found]
            warnings += [f"{role}/{item}" for item in stale]
    return errors, warnings


def check_harness(binary, rules):
    errors = []
    for example in rules["harness_help"]:
        argv = [str(binary.resolve()), *example["command"], "--help"]
        try:
            result = subprocess.run(
                argv, capture_output=True, text=True, timeout=10, check=False
            )
        except (OSError, subprocess.TimeoutExpired) as exc:
            errors.append(
                f"CLI help unavailable: {example['command']} ({example['owner']}): {exc}"
            )
            continue
        output = result.stdout + result.stderr
        if result.returncode or any(flag not in output for flag in example["flags"]):
            errors.append(f"CLI help drift: {example['command']} ({example['owner']})")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=ROOT)
    parser.add_argument("--role", choices=sorted(ROLES), action="append")
    parser.add_argument(
        "--strict-interfaces",
        action="store_true",
        help="Fail on known obsolete shell examples too",
    )
    parser.add_argument(
        "--harness",
        type=Path,
        help="Optional trusted mounted binary; invokes --help only",
    )
    args = parser.parse_args()
    rules = json.loads(RULES.read_text())
    errors, warnings = check(args.source.resolve(), args.role or sorted(ROLES), rules)
    if args.harness:
        errors += check_harness(args.harness, rules)
    for item in warnings:
        print(f"WARNING {item}")
    for item in errors:
        print(f"ERROR {item}")
    print(f"Asset checks: {len(errors)} errors, {len(warnings)} interface warnings")
    if errors or (warnings and args.strict_interfaces):
        parser.exit(1)


if __name__ == "__main__":
    main()
