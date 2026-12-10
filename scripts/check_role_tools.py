#!/usr/bin/env python3
"""Optional, isolated role-image checks; never connect to a live tenant or GitHub."""

import argparse
import hashlib
import json
import os
import subprocess
import time
import uuid
from pathlib import Path

ROLES = ("nexus", "forge", "sentinel", "vessel", "lore")
REDIS_IMAGE = (
    "redis@sha256:7f7d30b7fdd09467bac58198a1f166dd69789d348d4fe859cccb20e0cf287fbe"
)
TENANT = "runtime-tools-fixture"

PROBE = r"""
set -eu
test "$(id -u)" -eq 1000
mkdir -p "$HOME/workspace"
cd "$HOME/workspace"
openflows-runtime check
openflows-runtime install
git init -q .
source /opt/openflows/runtime/lib/bootstrap.sh
ASSETS_DIR="$HOME/.openflows/artifacts"
of_install_role_instructions "$OPENFLOWS_ROLE"
test -s ".agents/skills/shared-tool-capabilities/references/$OPENFLOWS_ROLE.md"
python3 - <<'PY'
import json
from pathlib import Path
config = Path.home() / '.openflows/artifacts/plugin/mcp/.mcp.json'
assert json.loads(config.read_text()) == {'mcpServers': {}}
PY
command -v git
command -v python3
command -v openflows-harness
openflows-harness status get > /tmp/status.json
openflows-harness dispatch read > /tmp/dispatch.json
python3 - <<'PY'
import json
import os
from pathlib import Path
state = json.loads(Path('/tmp/status.json').read_text())
dispatch = json.loads(Path('/tmp/dispatch.json').read_text())
assert state['version'] == 1
assert dispatch['ticket_id'] == os.environ['OPENFLOWS_TICKET']
report = {'role': os.environ['OPENFLOWS_ROLE'], 'evidence': 'isolated runtime fixture'}
Path('/tmp/capability-report.json').write_text(json.dumps(report))
assert json.loads(Path('/tmp/capability-report.json').read_text()) == report
PY
case "$OPENFLOWS_ROLE" in
  forge)
    mkdir -p "$HOME/.coder/plans"
    plan_file="$HOME/.coder/plans/PLAN-tools-fixture.md"
    printf '# Fixture plan\nInspect synthetic source; verify the fixture result.\n' > "$plan_file"
    openflows-harness plan write --file "$plan_file"
    openflows-harness plan read > /tmp/stored-plan.md
    python3 -c 'from pathlib import Path; import sys; assert Path(sys.argv[1]).read_text().rstrip() == Path("/tmp/stored-plan.md").read_text().rstrip()' "$plan_file"
    openflows-harness status get > /tmp/after.json
    python3 -c 'import json; s=json.load(open("/tmp/after.json")); assert s["revision"] == 1 and s["phase"] == "planning"'
    ;;
  sentinel)
    printf 'Fixture review: acceptance criterion lacks evidence.\n' > /tmp/review.md
    if openflows-harness gate decide --phase plan_ready --revision 99 --round 1 --verdict reject --report /tmp/review.md > /tmp/stale.log 2>&1; then
      echo 'Stale review target was accepted' >&2
      exit 1
    fi
    openflows-harness status get > /tmp/unchanged.json
    cmp /tmp/status.json /tmp/unchanged.json
    openflows-harness gate decide --phase plan_ready --revision 1 --round 1 --verdict reject --report /tmp/review.md
    openflows-harness status get > /tmp/after.json
    python3 -c 'import json; s=json.load(open("/tmp/after.json")); assert s["phase"] == "plan_rejected" and s["version"] == 2'
    ;;
  lore)
    openflows-harness docs status > /tmp/docs-status.json
    python3 -c 'import json; assert isinstance(json.load(open("/tmp/docs-status.json")), dict)'
    ;;
esac
if [ "$OPENFLOWS_ROLE" != sentinel ]; then
  openflows-harness status get > /tmp/before-denial.json
  printf 'Fixture report; this role cannot decide a Sentinel gate.\n' > /tmp/denied-review.md
  if openflows-harness gate decide --phase plan_ready --revision 1 --round 1 --verdict reject --report /tmp/denied-review.md > /tmp/denied.log 2>&1; then
    echo 'Non-Sentinel role was allowed to decide a review gate' >&2
    exit 1
  fi
  openflows-harness status get > /tmp/after-denial.json
  cmp /tmp/before-denial.json /tmp/after-denial.json
fi
case "$OPENFLOWS_ROLE" in
  forge | lore)
    mkdir -p docs
    printf 'Source: isolated fixture; no remote operation.\n' > docs/probe.md
    git -c user.name=ToolFixture -c user.email=tools@example.invalid add docs/probe.md
    git -c user.name=ToolFixture -c user.email=tools@example.invalid commit -qm 'docs: record fixture'
    git show HEAD:docs/probe.md > /tmp/committed.md
    cmp docs/probe.md /tmp/committed.md
    ;;
esac
for optional in gh node npm pdftoppm libreoffice; do
  if command -v "$optional" > /dev/null 2>&1; then
    printf 'optional %s: present; task qualification still required\n' "$optional"
  else
    printf 'optional %s: absent; capability gap\n' "$optional"
  fi
done
printf 'PASS %s: runtime reads and scoped fixture write\n' "$OPENFLOWS_ROLE"
"""


def command(argv, *, check=True):
    return subprocess.run(argv, text=True, capture_output=True, check=check, timeout=90)


def check_images(harness: Path, image_prefix: str, tag: str) -> dict:
    prefix = f"runtime-tools-{uuid.uuid4().hex[:12]}"
    redis_name = f"{prefix}-redis"
    containers = [redis_name]
    results = {}

    def redis(*args):
        return command(
            ["docker", "exec", redis_name, "redis-cli", "--raw", *args]
        ).stdout.strip()

    try:
        command(
            [
                "docker",
                "run",
                "--pull=never",
                "--rm",
                "-d",
                "--name",
                redis_name,
                "--network",
                "none",
                REDIS_IMAGE,
                "redis-server",
                "--save",
                "",
                "--appendonly",
                "no",
            ]
        )
        for _ in range(30):
            ready = command(
                ["docker", "exec", redis_name, "redis-cli", "--raw", "PING"],
                check=False,
            )
            if ready.returncode == 0 and ready.stdout.strip() == "PONG":
                break
            time.sleep(0.1)
        else:
            raise RuntimeError("Fixture Redis did not become ready")

        for role in ROLES:
            ticket = f"T-tools-{role}"
            status = {
                "version": 1,
                "phase": "plan_ready" if role == "sentinel" else "planning",
                "role": "forge",
                "revision": 1 if role == "sentinel" else 0,
                "review_round": 1 if role == "sentinel" else 0,
                "plan": "# Fixture plan",
            }
            redis("SET", f"ns:{TENANT}:ticket:{ticket}:status", json.dumps(status))
            dispatch = {
                "ticket_id": ticket,
                "title": "Tool fixture",
                "body": "Synthetic task",
                "branch": None,
                "contract_path": None,
            }
            redis(
                "SET",
                f"ns:{TENANT}:ticket:{ticket}:dispatch:{role}",
                json.dumps(dispatch),
            )
            image = f"{image_prefix}-{role}:{tag}"
            image_id = command(
                ["docker", "image", "inspect", "--format", "{{.Id}}", image]
            ).stdout.strip()
            name = f"{prefix}-{role}"
            containers.append(name)
            argv = [
                "docker",
                "run",
                "--pull=never",
                "--rm",
                "--name",
                name,
                "--read-only",
                "--cap-drop=ALL",
                "--security-opt=no-new-privileges",
                "--user=1000:1000",
                "--workdir=/tmp",
                "--network",
                f"container:{redis_name}",
                "--tmpfs",
                "/home/coder:uid=1000,gid=1000,mode=0700",
                "--tmpfs",
                "/tmp:mode=1777",
                "-v",
                f"{harness}:/opt/openflows/programs/openflows-harness:ro",
                "-e",
                "REDIS_URL=redis://127.0.0.1:6379",
                "-e",
                f"OPENFLOWS_TENANT={TENANT}",
                "-e",
                f"OPENFLOWS_TICKET={ticket}",
                image,
                "bash",
                "-ec",
                PROBE,
            ]
            probe = command(argv)
            results[role] = {
                "image": image_id,
                "result": "passed",
                "output": probe.stdout,
            }

        # Diagnose absent external programs without supplying another interface.
        image = f"{image_prefix}-forge:{tag}"
        name = f"{prefix}-missing-program"
        containers.append(name)
        absent = command(
            [
                "docker",
                "run",
                "--pull=never",
                "--rm",
                "--name",
                name,
                "--network=none",
                "--read-only",
                "--cap-drop=ALL",
                "--security-opt=no-new-privileges",
                "--user=1000:1000",
                image,
                "sh",
                "-ec",
                (
                    "if command -v openflows-harness; then exit 1; fi; "
                    "echo 'Missing mounted harness: explicit capability gap'"
                ),
            ]
        )
        return {
            "harness_sha256": hashlib.sha256(harness.read_bytes()).hexdigest(),
            "redis_image": REDIS_IMAGE,
            "roles": results,
            "missing_program": absent.stdout.strip(),
            "limits": "Image fixtures only; no live Coder/controller/MCP/GitHub operation",
        }
    finally:
        for name in reversed(containers):
            command(["docker", "rm", "-f", name], check=False)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--harness", type=Path, required=True)
    parser.add_argument("--image-prefix", default="workspace-runtime")
    parser.add_argument("--tag", required=True, help="Tag of all five prebuilt images")
    args = parser.parse_args()
    harness = args.harness.resolve()
    if not harness.is_file() or not os.access(harness, os.X_OK):
        parser.error("--harness must name an executable Linux harness binary")
    try:
        print(json.dumps(check_images(harness, args.image_prefix, args.tag), indent=2))
    except subprocess.CalledProcessError as exc:
        raise SystemExit(
            f"Fixture command failed:\n{exc.stdout}\n{exc.stderr}"
        ) from exc


if __name__ == "__main__":
    main()
