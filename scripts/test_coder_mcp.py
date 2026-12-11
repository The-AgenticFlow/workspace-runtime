"""Check the Coder MCP config reaches the agent working directory."""

import json
import os
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

from package_role import package
from validate import ROOT


class CoderMcpTests(unittest.TestCase):
    def test_shared_command_references_survive_workspace_install(self):
        for role in ("nexus", "forge", "sentinel", "vessel", "lore"):
            with self.subTest(role=role), tempfile.TemporaryDirectory() as directory:
                root = Path(directory)
                workspace = root / "workspace"
                workspace.mkdir()
                subprocess.run(["git", "init", "-q", str(workspace)], check=True)
                packaged = root / "packaged"
                assets = root / "assets"
                package(role, ROOT, packaged)
                subprocess.run(
                    ["sh", str(ROOT / "scripts/openflows-runtime"), "install"],
                    env=dict(
                        os.environ,
                        OPENFLOWS_IMAGE_ROLE=role,
                        OPENFLOWS_ROLE=role,
                        OPENFLOWS_ASSET_ROOT=str(packaged),
                        OPENFLOWS_ARTIFACTS_DIR=str(assets),
                    ),
                    check=True,
                    capture_output=True,
                )
                script = (
                    f'source "{ROOT / "runtime/lib/bootstrap.sh"}"\n'
                    'OF_HOME="$1/home" OF_WORKSPACE="$1/workspace" '
                    'ASSETS_DIR="$1/assets"\n'
                    'of_install_role_instructions "$2"\n'
                )
                subprocess.run(
                    ["bash", "-ec", script, "bash", directory, role],
                    check=True,
                    capture_output=True,
                )
                pending = [
                    workspace / ".agents/commands" / f"{command}.md"
                    for command in ("handoff", "status")
                ]
                visited = set()
                references = set()
                while pending:
                    path = pending.pop().resolve()
                    if path in visited:
                        continue
                    self.assertTrue(path.is_relative_to(workspace))
                    self.assertTrue(path.is_file(), str(path))
                    visited.add(path)
                    content = path.read_text()
                    pending.extend(
                        workspace / target
                        for target in re.findall(
                            r"`(\.agents/skills/[^`]+\.md)`", content
                        )
                    )
                    for target in re.findall(r"\[[^\]]+\]\(([^)]+)\)", content):
                        if target.startswith(("https://", "http://", "#")):
                            continue
                        reference = path.parent / target.split("#")[0]
                        references.add(reference.resolve())
                        pending.append(reference)
                self.assertTrue(references, "Shared workflows need their references")

    def test_installed_failure_workflows_use_shared_recovery_rule(self):
        workflows = {
            "forge": (
                "persona",
                ".agents/commands/ci_fix.md",
                ".agents/commands/address_review.md",
                ".agents/commands/segment-done.md",
                ".agents/skills/forge-ci-fix/SKILL.md",
                ".agents/skills/forge-coding/SKILL.md",
            ),
            "vessel": (
                "persona",
                ".agents/commands/check-ci.md",
                ".agents/commands/merge.md",
                ".agents/skills/vessel-ci-gate/SKILL.md",
                ".agents/skills/vessel-merge-protocol/SKILL.md",
            ),
        }
        lifecycle = ".agents/skills/shared-harness-protocol/references/lifecycle.md"
        forbidden = (
            r"Use `blocked` for an operational failure",
            r"If it fails, fix it or set `status=BLOCKED`",
            r"cannot reproduce or resolve the failure.*?set `status set blocked`",
            r"STATUS.json to `BLOCKED` with reason `REBASE_CONFLICT`",
        )
        for role, entries in workflows.items():
            with self.subTest(role=role), tempfile.TemporaryDirectory() as directory:
                root = Path(directory)
                workspace = root / "workspace"
                workspace.mkdir()
                subprocess.run(["git", "init", "-q", str(workspace)], check=True)
                package(role, ROOT, root / "packaged")
                subprocess.run(
                    ["sh", str(ROOT / "scripts/openflows-runtime"), "install"],
                    env=dict(
                        os.environ,
                        OPENFLOWS_IMAGE_ROLE=role,
                        OPENFLOWS_ROLE=role,
                        OPENFLOWS_ASSET_ROOT=str(root / "packaged"),
                        OPENFLOWS_ARTIFACTS_DIR=str(root / "assets"),
                    ),
                    check=True,
                    capture_output=True,
                )
                script = (
                    f'source "{ROOT / "runtime/lib/bootstrap.sh"}"\n'
                    'OF_HOME="$1/home" OF_WORKSPACE="$1/workspace" '
                    'ASSETS_DIR="$1/assets"\n'
                    'of_install_role_instructions "$2"\n'
                )
                subprocess.run(
                    ["bash", "-ec", script, "bash", directory, role],
                    check=True,
                    capture_output=True,
                )
                rule = (workspace / lifecycle).read_text()
                self.assertIn("REPAIRABLE setup failure", rule)
                self.assertIn("external", rule)
                for entry in entries:
                    with self.subTest(entry=entry):
                        path = (
                            root / "home/.coder/AGENTS.md"
                            if entry == "persona"
                            else workspace / entry
                        )
                        content = path.read_text()
                        self.assertIn(lifecycle, content)
                        for pattern in forbidden:
                            self.assertIsNone(re.search(pattern, content, re.DOTALL))

    def test_role_install_preserves_tracked_project_instructions(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            workspace = root / "workspace"
            workspace.mkdir()
            subprocess.run(["git", "init", "-q", str(workspace)], check=True)
            (workspace / "AGENTS.md").write_text("Project instructions\n")
            subprocess.run(
                ["git", "-C", str(workspace), "add", "AGENTS.md"], check=True
            )
            packaged = root / "packaged"
            package("forge", ROOT, packaged)
            assets = root / "assets"
            shutil.copytree(packaged / "agent", assets / "orchestration/agent")
            shutil.copytree(packaged / "plugin", assets / "plugin")
            script = (
                f'source "{ROOT / "runtime/lib/bootstrap.sh"}"\n'
                'OF_HOME="$1/home" OF_WORKSPACE="$1/workspace" '
                'ASSETS_DIR="$1/assets"\n'
                "of_install_role_instructions forge\n"
            )
            subprocess.run(["bash", "-ec", script, "bash", directory], check=True)
            self.assertEqual(
                (workspace / "AGENTS.md").read_text(), "Project instructions\n"
            )
            self.assertIn("FORGE", (root / "home/.coder/AGENTS.md").read_text())
            self.assertFalse((workspace / "forge.agent.md").exists())
            self.assertTrue((workspace / ".agents/.openflows-runtime-assets").exists())

    def test_runtime_install_drops_removed_cli_assets(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            packaged = root / "packaged"
            installed = root / "installed"
            package("forge", ROOT, packaged)
            for legacy in (
                "plugin/hooks/forge/session_start.sh",
                "plugin/skills/shared-claude-api/SKILL.md",
                "plugin/mcp/mcp.json.template",
            ):
                path = installed / legacy
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text("obsolete\n")
            env = os.environ.copy()
            env.update(
                OPENFLOWS_ROLE="forge",
                OPENFLOWS_ASSET_ROOT=str(packaged),
                OPENFLOWS_ARTIFACTS_DIR=str(installed),
            )
            subprocess.run(
                ["sh", str(ROOT / "scripts/openflows-runtime"), "install"],
                env=env,
                check=True,
                capture_output=True,
            )
            self.assertFalse((installed / "plugin/hooks").exists())
            self.assertFalse((installed / "plugin/skills/shared-claude-api").exists())
            self.assertFalse((installed / "plugin/mcp/mcp.json.template").exists())
            self.assertTrue((installed / "plugin/mcp/.mcp.json").is_file())

    def test_install_preserves_existing_workspace_config(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            workspace = root / "workspace"
            workspace.mkdir()
            subprocess.run(["git", "init", "-q", str(workspace)], check=True)
            config = root / "assets/plugin/mcp/.mcp.json"
            config.parent.mkdir(parents=True)
            config.write_text((ROOT / "shared/config/.mcp.json").read_text())
            script = (
                f'source "{ROOT / "runtime/lib/bootstrap.sh"}"\n'
                'OF_WORKSPACE="$1/workspace"\n'
                'ASSETS_DIR="$1/assets"\n'
                "of_install_coder_mcp\n"
            )
            subprocess.run(["bash", "-ec", script, "bash", directory], check=True)
            installed = workspace / ".mcp.json"
            self.assertEqual(json.loads(installed.read_text()), {"mcpServers": {}})
            self.assertEqual(installed.stat().st_mode & 0o777, 0o600)
            self.assertEqual(
                (workspace / ".git/info/exclude").read_text().count("/.mcp.json\n"),
                1,
            )

            installed.write_text('{"mcpServers":{"project":{}}}\n')
            subprocess.run(["bash", "-ec", script, "bash", directory], check=True)
            self.assertEqual(
                json.loads(installed.read_text()), {"mcpServers": {"project": {}}}
            )
            self.assertEqual(
                (workspace / ".git/info/exclude").read_text().count("/.mcp.json\n"),
                1,
            )


if __name__ == "__main__":
    unittest.main()
