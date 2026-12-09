"""Regression checks for packaged role assets."""

import tempfile
import unittest
from pathlib import Path

from command_skills import command_skills
from package_role import package
from validate import ROOT, validate_skill
from verify_role_assets import compare, files, source_files


class RoleAssetsTests(unittest.TestCase):
    def test_each_role_packages_discoverable_command_skills(self):
        for role in ("nexus", "forge", "sentinel", "vessel", "lore"):
            with self.subTest(role=role), tempfile.TemporaryDirectory() as directory:
                packaged = Path(directory) / "packaged"
                package(role, ROOT, packaged)
                for path, content in command_skills(ROOT, role).items():
                    self.assertEqual((packaged / path).read_bytes(), content)
                    validate_skill(packaged / path)
                    command = path.parent.name.replace("-", "_")
                    self.assertTrue(
                        (packaged / "plugin/commands" / f"{command}.md").exists()
                        or (
                            packaged / "plugin/commands" / f"{path.parent.name}.md"
                        ).exists()
                    )

    def test_missing_command_skill_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            packaged = Path(directory) / "packaged"
            package("forge", ROOT, packaged)
            (packaged / "plugin/skills/plan/SKILL.md").unlink()
            with self.assertRaisesRegex(ValueError, "plugin/skills/plan/SKILL.md"):
                compare("Packaged assets", source_files("forge"), files(packaged))

    def test_missing_packaged_persona_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            packaged = Path(directory) / "packaged"
            package("forge", ROOT, packaged)
            (packaged / "agent/agents/forge.agent.md").unlink()
            with self.assertRaisesRegex(ValueError, "forge.agent.md"):
                compare("Packaged assets", source_files("forge"), files(packaged))

    def test_missing_role_skills_are_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            packaged = Path(directory) / "packaged"
            package("forge", ROOT, packaged)
            for skill in (packaged / "plugin/skills").glob("forge-*"):
                for file in skill.rglob("*"):
                    if file.is_file():
                        file.unlink()
            with self.assertRaisesRegex(ValueError, "plugin/skills/forge-"):
                compare("Packaged assets", source_files("forge"), files(packaged))


if __name__ == "__main__":
    unittest.main()
