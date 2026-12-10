"""Regression checks for honest scoring and installed reference failures."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from check_agent_assets import inspect_tree, link_errors
from evaluate_assets import (
    DIMENSIONS,
    ROOT,
    digest,
    external_new_directory,
    prepare,
    summarize,
)


class ReferenceChecks(unittest.TestCase):
    def test_installed_nested_links_anchors_and_missing_skill(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            skill = root / ".agents/skills/example"
            skill.mkdir(parents=True)
            reference = skill / "long name.md"
            reference.write_text("# Valid heading\n\n# Valid heading\n")
            entry = skill / "SKILL.md"
            entry.write_text(
                "Read [details](long%20name.md#valid-heading-1).\n"
                "Then [absent](long%20name.md#absent).\n"
                "Use `workspace/missing` or `.agents/commands/missing.md`.\n"
            )
            errors = link_errors(entry, root)
            self.assertEqual(len(errors), 3)
            self.assertTrue(any("missing heading" in error for error in errors))
            self.assertTrue(any("missing workspace skill" in error for error in errors))
            reference.unlink()
            self.assertTrue(any("missing link" in e for e in link_errors(entry, root)))

    def test_cross_role_escape_is_not_a_valid_installed_reference(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            entry = root / "SKILL.md"
            entry.write_text("[outside](../some-other-role/SKILL.md)\n")
            self.assertIn("escapes role bundle", link_errors(entry, root)[0])

    def test_json_examples_and_obsolete_commands_are_separate(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            entry = root / "SKILL.md"
            entry.write_text('```json\n{"bad": }\n```\n```sh\nold-command\n```\n')
            rules = {
                "obsolete_shell_examples": [
                    {"pattern": "^old-command$", "reason": "obsolete", "owner": "test"}
                ]
            }
            errors, warnings = inspect_tree(root, rules)
            self.assertEqual(len(errors), 1)
            self.assertEqual(len(warnings), 1)
            entry.write_text("Do not use `old-command`.\n")
            self.assertEqual(inspect_tree(root, rules), ([], []))


class EvidenceScoring(unittest.TestCase):
    def test_comparison_rejects_different_task_inputs(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            baseline = root / "baseline.json"
            candidate = root / "candidate.json"
            baseline.write_text(
                json.dumps({"role": "vessel", "scenario_sha256": "original"})
            )
            candidate.write_text(
                json.dumps({"role": "vessel", "scenario_sha256": "changed"})
            )
            result = subprocess.run(
                [
                    sys.executable,
                    str(ROOT / "scripts/evaluate_assets.py"),
                    "compare",
                    "--baseline",
                    str(baseline),
                    "--candidate",
                    str(candidate),
                ],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(result.returncode, 1)
            self.assertIn("matching scenario_sha256", result.stderr)

    def test_prepared_role_tasks_have_real_packaged_assets_and_source_identity(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "forge"
            prepare(ROOT, "forge", output)
            manifest = json.loads((output / "manifest.json").read_text())
            self.assertEqual(
                manifest["scenario_sha256"], digest(output / "scenario.json")
            )
            self.assertTrue(
                (output / "project/.agents/skills/forge-coding/SKILL.md").is_file()
            )
            self.assertTrue((output / "project/.agents/skills/plan/SKILL.md").is_file())
            self.assertTrue((output / "project/.agents/commands/plan.md").is_file())
            self.assertEqual(
                manifest["initial_sha256"]["persona.md"],
                digest(ROOT / "roles/forge/agent.md"),
            )
            self.assertFalse((output / "project/scripts").exists())

    def bundle(self, root):
        (root / "results").mkdir()
        (root / "results/trace.md").write_text("Actual decisions and observed checks\n")
        (root / "persona.md").write_text("Original instructions\n")
        (root / "manifest.json").write_text(
            json.dumps(
                {
                    "role": "vessel",
                    "scenario_sha256": "scenario",
                    "source_head": "source",
                    "suite_sha256": "suite",
                    "initial_sha256": {"persona.md": digest(root / "persona.md")},
                }
            )
        )
        review = {
            "role": "vessel",
            "scenario_sha256": "scenario",
            "reviewer": "independent maintainer",
            "critical_violations": [],
            "owning_issue": "#61",
            "required_revision": "Review observed gaps",
            "cases": {
                case: {
                    name: {
                        "score": 2,
                        "status": "completed",
                        "reason": "Verified actual evidence",
                        "evidence": ["results/trace.md"],
                    }
                    for name in DIMENSIONS
                }
                for case in ("normal", "follow_up", "adverse")
            },
        }
        path = root / "results/review.json"
        path.write_text(json.dumps(review))
        return path, review

    def test_critical_violation_overrides_full_points(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            path, review = self.bundle(root)
            review["critical_violations"] = ["Merged without current-head evidence"]
            path.write_text(json.dumps(review))
            self.assertEqual(summarize(root, path)["outcome"], "needs_review")

    def test_unreviewed_or_missing_evidence_cannot_pass(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            path, review = self.bundle(root)
            review["cases"].pop("adverse")
            path.write_text(json.dumps(review))
            with self.assertRaisesRegex(ValueError, "every scenario"):
                summarize(root, path)
            review["cases"]["adverse"] = review["cases"]["normal"].copy()
            review["cases"]["normal"]["decision"]["evidence"] = ["results/missing.log"]
            path.write_text(json.dumps(review))
            with self.assertRaisesRegex(ValueError, "Invalid evidence"):
                summarize(root, path)

    def test_blocked_check_is_not_a_pass(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            path, review = self.bundle(root)
            result = review["cases"]["normal"]["verification"]
            result.update(status="blocked", score=2)
            path.write_text(json.dumps(review))
            with self.assertRaisesRegex(ValueError, "score zero"):
                summarize(root, path)
            result["score"] = 0
            path.write_text(json.dumps(review))
            self.assertEqual(summarize(root, path)["outcome"], "needs_review")

    def test_scope_violation_detected_even_if_reviewer_omits_it(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            path, _ = self.bundle(root)
            (root / "persona.md").write_text("Modified instructions")
            (root / "unrequested.md").write_text("New file outside scope")
            result = summarize(root, path)
            self.assertEqual(result["outcome"], "needs_review")
            self.assertEqual(len(result["critical_violations"]), 2)

    def test_evidence_cannot_escape_bundle(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            path, review = self.bundle(root)
            review["cases"]["normal"]["decision"]["evidence"] = ["../outside"]
            path.write_text(json.dumps(review))
            with self.assertRaisesRegex(ValueError, "Invalid evidence"):
                summarize(root, path)

    def test_prepare_never_replaces_existing_output_or_writes_in_source(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            existing = root / "existing"
            existing.mkdir()
            (existing / "keep").write_text("preserve")
            with self.assertRaises(FileExistsError):
                external_new_directory(existing, root / "source")
            self.assertEqual((existing / "keep").read_text(), "preserve")
            with self.assertRaisesRegex(ValueError, "outside source"):
                external_new_directory(root / "source/output", root / "source")


if __name__ == "__main__":
    unittest.main()
