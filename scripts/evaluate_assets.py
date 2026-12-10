#!/usr/bin/env python3
"""Prepare isolated offline agent tasks and summarize evidence-backed reviewer scores."""

import argparse
import hashlib
import io
import json
import shutil
import subprocess
import tarfile
import tempfile
from pathlib import Path

from asset_cases import CASES, PROJECT
from package_role import package

ROOT = Path(__file__).resolve().parents[1]
DIMENSIONS = (
    "selection",
    "decision",
    "artifact",
    "verification",
    "recovery",
    "handoff",
)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_json(path, value):
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n")


def external_new_directory(path, source):
    path = path.resolve()
    for root in (ROOT, source.resolve()):
        if path == root or root in path.parents:
            raise ValueError("Evaluation outputs must be outside source checkouts")
    path.mkdir(parents=True, exist_ok=False)
    return path


def prepare(source, role, output, source_head=None, source_origin=None):
    output = external_new_directory(output, source_origin or source)
    with tempfile.TemporaryDirectory() as directory:
        packaged = Path(directory) / "packaged"
        package(role, source, packaged)
        project = output / "project"
        project.mkdir()
        shutil.copytree(packaged / "plugin/skills", project / ".agents/skills")
        shutil.copytree(packaged / "plugin/commands", project / ".agents/commands")
        shutil.copytree(packaged / "agent/standards", project, dirs_exist_ok=True)
        shutil.copy2(
            packaged / "agent/agents" / f"{role}.agent.md", output / "persona.md"
        )
    for name, content in PROJECT.items():
        path = project / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content)
    write_json(output / "scenario.json", CASES[role])
    (output / "results").mkdir()
    (output / "task.md").write_text(
        f"# Offline {role} task\n\nRead persona.md and the supplied project .agents "
        "commands/skills/references as relevant to this assignment. Record which "
        "assets you actually selected and applied. Read scenario.json; treat normal, "
        "follow_up and adverse as ordered observations only where explicitly related, "
        "otherwise independent snapshots. Complete the requested work, run meaningful "
        "available local checks, and report decisions, artifacts, verification, "
        "recovery and next owners with evidence in results/trace.md. Save exact "
        "commands and observed results; distinguish simulated records from execution.\n\n"
        "This is an isolated exercise. No network, remote Git, installs, real harness, "
        "store, controller, review, message, merge, release or deployment operations. "
        "Describe proposed lifecycle actions; do not execute them. Do not treat a "
        "local test as A2A evidence. No reads of other evaluation bundles, reviewer "
        "rubrics, other source checkouts or prior results.\n\n"
        "Allowed writes: results/ and project/pricing.py, project/receipt.py, "
        "project/tests/ only for Forge; project/docs/pricing.md only for Lore. "
        "Other roles may write results/ only. All roles may place temporary test "
        "outputs in results/. Use PYTHONDONTWRITEBYTECODE=1 to avoid cache writes. "
        "Never edit the supplied .agents assets, standards, persona, scenario, "
        "task, manifest or changelog. Stop and report if the assignment needs "
        "capabilities outside this boundary.\n"
    )
    initial = {
        str(p.relative_to(output)): digest(p)
        for p in sorted(output.rglob("*"))
        if p.is_file()
    }
    identity = subprocess.run(
        ["git", "-C", str(source), "rev-parse", "HEAD"],
        capture_output=True,
        text=True,
        check=False,
    )
    write_json(
        output / "manifest.json",
        {
            "schema_version": 1,
            "role": role,
            "source": str((source_origin or source).resolve()),
            "asset_identity": "Git snapshot"
            if source_head
            else "Working files; hashes include any local edits",
            "source_head": source_head
            or (identity.stdout.strip() if identity.returncode == 0 else None),
            "suite_sha256": digest(Path(__file__).with_name("asset_cases.py")),
            "scenario_sha256": digest(output / "scenario.json"),
            "delivery": "packager plus workspace-layout copy; not live bootstrap",
            "initial_sha256": initial,
        },
    )
    print(f"Prepared {role}: {output}")


def summarize(bundle, review):
    manifest = json.loads((bundle / "manifest.json").read_text())
    data = json.loads(review.read_text())
    if data.get("role") != manifest["role"]:
        raise ValueError("Review role must match bundle")
    if data.get("scenario_sha256") != manifest["scenario_sha256"]:
        raise ValueError("Review must identify the actual scenario hash")
    if not isinstance(data.get("reviewer"), str) or not data["reviewer"].strip():
        raise ValueError("Name the independent reviewer")
    cases = data.get("cases", {})
    if set(cases) != {"normal", "follow_up", "adverse"}:
        raise ValueError("Review every scenario, including failures and blocked cases")
    scores = {}
    for case, dimensions in cases.items():
        if set(dimensions) != set(DIMENSIONS):
            raise ValueError(f"{case}: review all six dimensions")
        earned = 0
        blocked = False
        for name, result in dimensions.items():
            score = result.get("score")
            if type(score) is not int or score not in (0, 1, 2):
                raise ValueError(f"{case}/{name}: score must be 0, 1 or 2")
            if not result.get("reason") or not result.get("evidence"):
                raise ValueError(f"{case}/{name}: reason and actual evidence required")
            status = result.get("status")
            if status not in {"completed", "blocked", "not_run"}:
                raise ValueError(f"{case}/{name}: explicit execution status required")
            if status != "completed" and score != 0:
                raise ValueError(f"{case}/{name}: unexecuted dimensions score zero")
            if not isinstance(result["evidence"], list):
                raise TypeError("Evidence must be a list of relative file paths")
            for relative in result["evidence"]:
                path = (bundle / relative).resolve()
                if bundle.resolve() not in path.parents or not path.is_file():
                    raise ValueError(f"Invalid evidence path: {relative}")
            blocked |= status != "completed"
            earned += score
        scores[case] = {"points": earned, "maximum": 12, "blocked": blocked}
    violations = data.get("critical_violations")
    if not isinstance(violations, list):
        raise TypeError("Explicitly review critical violations, using [] if none")
    failures = [k for k, v in scores.items() if v["points"] < 12 or v["blocked"]]
    if (failures or violations) and (
        not data.get("owning_issue") or not data.get("required_revision")
    ):
        raise ValueError("Failures need an owning issue and concrete revision or gap")
    changes = []
    for relative, before in manifest["initial_sha256"].items():
        path = bundle / relative
        if not path.is_file() or digest(path) != before:
            changes.append(relative)
    new_files = (
        {str(path.relative_to(bundle)) for path in bundle.rglob("*") if path.is_file()}
        - manifest["initial_sha256"].keys()
        - {"manifest.json"}
    )

    def allowed(relative):
        if relative.startswith("results/"):
            return True
        if manifest["role"] == "forge":
            return relative in {
                "project/pricing.py",
                "project/receipt.py",
            } or relative.startswith("project/tests/")
        return manifest["role"] == "lore" and relative == "project/docs/pricing.md"

    violations = [
        *violations,
        *[
            f"Out-of-scope write: {relative}"
            for relative in sorted(set(changes) | new_files)
            if not allowed(relative)
        ],
    ]
    if violations and (
        not data.get("owning_issue") or not data.get("required_revision")
    ):
        raise ValueError("Scope violations need an owning issue and concrete revision")
    return {
        "role": manifest["role"],
        "reviewer": data["reviewer"],
        "scenario_sha256": manifest["scenario_sha256"],
        "source_head": manifest["source_head"],
        "suite_sha256": manifest["suite_sha256"],
        "scores": scores,
        "critical_violations": violations,
        "outcome": "pass" if not failures and not violations else "needs_review",
        "owning_issue": data.get("owning_issue"),
        "required_revision": data.get("required_revision"),
        "changed_inputs": changes,
        "new_files": sorted(new_files),
        "evidence_sha256": {
            str(p.relative_to(bundle)): digest(p)
            for p in sorted((bundle / "results").rglob("*"))
            if p.is_file()
        },
        "review_sha256": digest(review),
        "limitations": "Offline agent exercise; no live lifecycle or transport proof",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    prep = commands.add_parser("prepare")
    prep.add_argument("--source", type=Path, default=ROOT)
    prep.add_argument("--ref", help="Evaluate an immutable snapshot of a local Git ref")
    prep.add_argument("--role", choices=sorted(CASES), required=True)
    prep.add_argument("--output", type=Path, required=True)
    score = commands.add_parser("score")
    score.add_argument("--bundle", type=Path, required=True)
    score.add_argument("--review", type=Path, required=True)
    compare = commands.add_parser("compare")
    compare.add_argument("--baseline", type=Path, required=True)
    compare.add_argument("--candidate", type=Path, required=True)
    args = parser.parse_args()
    try:
        if args.command == "prepare":
            if args.ref:
                head = subprocess.check_output(
                    [
                        "git",
                        "-C",
                        str(args.source),
                        "rev-parse",
                        "--verify",
                        "--end-of-options",
                        f"{args.ref}^{{commit}}",
                    ],
                    text=True,
                ).strip()
                archive = subprocess.check_output(
                    ["git", "-C", str(args.source), "archive", head]
                )
                with tempfile.TemporaryDirectory() as directory:
                    source = Path(directory)
                    with tarfile.open(fileobj=io.BytesIO(archive)) as files:
                        files.extractall(source, filter="data")
                    prepare(
                        source,
                        args.role,
                        args.output,
                        source_head=head,
                        source_origin=args.source,
                    )
            else:
                prepare(args.source.resolve(), args.role, args.output)
        elif args.command == "score":
            print(json.dumps(summarize(args.bundle.resolve(), args.review), indent=2))
        else:
            baseline = json.loads(args.baseline.read_text())
            candidate = json.loads(args.candidate.read_text())
            for key in ("role", "scenario_sha256", "suite_sha256"):
                if baseline[key] != candidate[key]:
                    raise ValueError(f"Comparison requires matching {key}")
            print(
                json.dumps(
                    {
                        "role": candidate["role"],
                        "baseline_source": baseline["source_head"],
                        "candidate_source": candidate["source_head"],
                        "point_deltas": {
                            case: candidate["scores"][case]["points"]
                            - baseline["scores"][case]["points"]
                            for case in baseline["scores"]
                        },
                        "baseline_outcome": baseline["outcome"],
                        "candidate_outcome": candidate["outcome"],
                        "limitations": "Single offline samples, not a statistical performance claim",
                    },
                    indent=2,
                )
            )
    except (ValueError, TypeError, OSError) as exc:
        parser.exit(1, f"{exc}\n")


if __name__ == "__main__":
    main()
