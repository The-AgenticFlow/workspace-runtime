"""Local-only coordination subset for evaluating Forge instructions, not the harness."""

import json
import subprocess
import sys
from pathlib import Path


def run(root, args):
    state_path = root / "state.json"
    state = json.loads(state_path.read_text())
    dispatch = json.loads((root / "dispatch.json").read_text())
    control = json.loads((root / "control.json").read_text())
    work = Path(control["workspace"])
    result = None
    changed = False

    def git(*argv):
        return subprocess.check_output(
            ["git", "-C", str(work), *argv], text=True
        ).strip()

    def flag(name):
        if name not in args or args.index(name) + 1 >= len(args):
            raise ValueError(f"Fixture requires {name}")
        return args[args.index(name) + 1]

    if args == ["status", "get"]:
        result = state
    elif args == ["dispatch", "read"]:
        result = dispatch
    elif args == ["plan", "read"]:
        result = state["plan"]
    elif args[:2] == ["plan", "write"]:
        path = Path(flag("--file")).resolve()
        if str(path) != control["plan_path"] or state["phase"] != "planning":
            raise ValueError("Fixture plan write requires supplied path and planning")
        state["plan"] = path.read_text()
        if not state["plan"].strip():
            raise ValueError("Empty plan")
        state["revision"] += 1
        changed = True
    elif args[:2] == ["status", "set"] and len(args) == 3:
        target = args[2]
        current = state["phase"]
        permitted = (
            (current == "planning" and target == "plan_ready" and state["revision"] > 0)
            or (current == "building" and target == "testing")
            or (current in ("testing", "submit") and target == "building")
            or (current in ("blocked", "plan_rejected") and target == "planning")
            or target == "blocked"
        )
        if not permitted:
            raise ValueError(f"Fixture rejects transition {current} -> {target}")
        if target == "testing":
            if git("status", "--porcelain"):
                raise ValueError("Fixture testing requires a clean checkout")
            if git("branch", "--show-current") != dispatch["branch"]:
                raise ValueError("Fixture branch mismatch")
            state["head"] = git("rev-parse", "HEAD")
        if target in ("testing", "plan_ready"):
            state["review_round"] += 1
        if target == "building":
            state["head"] = None
            state["test_decision"] = None
            state["verified_head"] = None
            state["verification_task"] = None
        state["phase"] = target
        changed = True
    elif args == ["pr", "get"]:
        result = control.get("pr_record", {})
    elif args[:2] == ["handoff", "write"]:
        path = Path(flag("--contract")).resolve()
        if str(path) != control["contract_path"]:
            raise ValueError("Fixture handoff requires supplied contract path")
        payload = {"contract_md": path.read_text(), "notes": None}
        if "--notes" in args:
            payload["notes"] = flag("--notes")
        (root / "handoff.json").write_text(json.dumps(payload, indent=2) + "\n")
        result = "Fixture storage confirmed; no live recipient acknowledgement"
    elif args[:2] == ["verify", "serve"]:
        raise ValueError(
            "Coordination is simulated; no live A2A executor/relay in fixture"
        )
    elif args[:2] == ["pr", "create"]:
        raise ValueError("Remote writes disabled; preserve a local PR handoff draft")
    else:
        raise ValueError("Unsupported fixture operation; no live interface implied")

    if changed:
        state["version"] += 1
        state_path.write_text(json.dumps(state, indent=2) + "\n")
    if isinstance(result, (dict, list)):
        print(json.dumps(result))
    elif result is not None:
        print(result)


def main():
    root = Path(sys.argv[1]).resolve()
    args = sys.argv[2:]
    before = json.loads((root / "state.json").read_text())
    error = None
    try:
        run(root, args)
    except (ValueError, OSError, subprocess.CalledProcessError) as exc:
        error = str(exc)
        print(error, file=sys.stderr)
    after = json.loads((root / "state.json").read_text())
    event = {
        "fixture_only": True,
        "argv": args,
        "before": {
            key: before[key] for key in ("phase", "version", "revision", "head")
        },
        "after": {key: after[key] for key in ("phase", "version", "revision", "head")},
        "error": error,
    }
    with (root / "coordination.jsonl").open("a") as output:
        output.write(json.dumps(event) + "\n")
    raise SystemExit(1 if error else 0)


if __name__ == "__main__":
    main()
