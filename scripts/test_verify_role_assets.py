"""Regression checks for packaged role assets."""

import tempfile
import unittest
from pathlib import Path

from package_role import package
from validate import ROOT
from verify_role_assets import compare, files, source_files


class RoleAssetsTests(unittest.TestCase):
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
