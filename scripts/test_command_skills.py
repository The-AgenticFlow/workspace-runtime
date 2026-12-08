"""Command documents must produce valid, unambiguous Coder skill aliases."""

import tempfile
import unittest
from pathlib import Path

from command_skills import command_skill
from validate import validate_skill


class CommandSkillTests(unittest.TestCase):
    def test_underscore_command_uses_kebab_case_alias(self):
        with tempfile.TemporaryDirectory() as directory:
            command = Path(directory) / "ci_fix.md"
            command.write_text(
                "---\nname: ci_fix\ndescription: Fix the current CI failure\n---\n"
            )
            alias, content = command_skill(command)
            skill = Path(directory) / alias / "SKILL.md"
            skill.parent.mkdir()
            skill.write_bytes(content)
            validate_skill(skill)
            self.assertIn(b".agents/commands/ci_fix.md", content)

    def test_mismatched_command_name_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            command = Path(directory) / "plan.md"
            command.write_text("---\nname: other\ndescription: Plan work\n---\n")
            with self.assertRaisesRegex(ValueError, "differs from filename"):
                command_skill(command)


if __name__ == "__main__":
    unittest.main()
