"""Execute the documented plan sequence against a failing/successful upload."""

import os
import re
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class PlanReadinessTests(unittest.TestCase):
    def test_readiness_requires_successful_intended_plan_upload(self):
        contract = (
            ROOT / "roles/forge/skills/forge-coding/references/delivery-contract.md"
        ).read_text()
        example = next(
            block
            for block in re.findall(r"```sh\n(.*?)```", contract, re.DOTALL)
            if "plan write" in block
        )
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            harness = root / "openflows-harness"
            harness.write_text(
                "#!/bin/sh\n"
                'case "$1 $2" in\n'
                '  "plan write")\n'
                '    cat -- "$4" > "$stored_plan.tmp" || exit 1\n'
                '    mv "$stored_plan.tmp" "$stored_plan"\n'
                "    ;;\n"
                '  "status set") printf "%s" "$3" > "$ready_signal" ;;\n'
                "  *) exit 2 ;;\n"
                "esac\n"
            )
            harness.chmod(0o755)
            plan = root / "revised plan.md"
            stored = root / "stored-plan.md"
            ready = root / "ready"
            env = dict(
                os.environ,
                PATH=str(root) + os.pathsep + os.environ["PATH"],
                plan_file=str(plan),
                stored_plan=str(stored),
                ready_signal=str(ready),
            )
            for readable in (False, True):
                with self.subTest(readable=readable):
                    stored.write_text("Previous draft")
                    if readable:
                        plan.write_text("Intended revised plan")
                    result = subprocess.run(
                        ["sh", "-c", example],
                        env=env,
                        capture_output=True,
                        text=True,
                        check=False,
                    )
                    if readable:
                        self.assertEqual(result.returncode, 0, result.stderr)
                        self.assertEqual(stored.read_text(), plan.read_text())
                        self.assertEqual(ready.read_text(), "plan_ready")
                    else:
                        self.assertNotEqual(result.returncode, 0)
                        self.assertEqual(stored.read_text(), "Previous draft")
                        self.assertFalse(ready.exists())


if __name__ == "__main__":
    unittest.main()
