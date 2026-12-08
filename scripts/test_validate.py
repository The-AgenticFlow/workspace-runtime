"""Regression checks for skill discovery metadata."""

import tempfile
import unittest
from pathlib import Path

from validate import validate_command_references, validate_skill


class SkillMetadataTests(unittest.TestCase):
    def test_missing_linked_skill_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            command = Path(directory) / "plan.md"
            command.write_text("Read `.agents/skills/missing/SKILL.md` first.\n")
            with self.assertRaisesRegex(ValueError, "missing linked skill missing"):
                validate_command_references(command, {"forge-planning"})

    def test_mismatched_name_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            skill = Path(directory) / "forge-example" / "SKILL.md"
            skill.parent.mkdir()
            skill.write_text("---\nname: forge-other\ndescription: Example.\n---\n")
            with self.assertRaisesRegex(ValueError, "differs from directory"):
                validate_skill(skill)

    def test_duplicate_name_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            skill = Path(directory) / "forge-example" / "SKILL.md"
            skill.parent.mkdir()
            skill.write_text(
                "---\nname: forge-example\nname: forge-other\n"
                "description: Example.\n---\n"
            )
            with self.assertRaisesRegex(ValueError, "Duplicate"):
                validate_skill(skill)

    def test_missing_description_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            skill = Path(directory) / "forge-example" / "SKILL.md"
            skill.parent.mkdir()
            skill.write_text("---\nname: forge-example\n---\n")
            with self.assertRaisesRegex(ValueError, "description"):
                validate_skill(skill)

    def test_metadata_length_limits(self):
        with tempfile.TemporaryDirectory() as directory:
            skill = Path(directory) / ("a" * 65) / "SKILL.md"
            skill.parent.mkdir()
            skill.write_text(f"---\nname: {'a' * 65}\ndescription: Example.\n---\n")
            with self.assertRaisesRegex(ValueError, "skill name"):
                validate_skill(skill)

            skill = Path(directory) / "forge-example" / "SKILL.md"
            skill.parent.mkdir()
            skill.write_text(
                f"---\nname: forge-example\ndescription: {'a' * 1025}\n---\n"
            )
            with self.assertRaisesRegex(ValueError, "description"):
                validate_skill(skill)


if __name__ == "__main__":
    unittest.main()
