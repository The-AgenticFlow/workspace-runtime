"""Prepare a schema 3 release manifest from exact candidate integration results."""

import hashlib
import json
import os
from pathlib import Path

from jsonschema import validate


def promote(raw, evidence, tag, schema):
    manifest = json.loads(raw)
    validate(manifest, schema)
    if (
        tag != "v" + manifest["runtime_version"]
        or manifest["status"] != "candidate"
        or manifest["compatibility"]["openflows_template_parameter_schema_versions"]
    ):
        raise ValueError("Expected a candidate for the selected tag")
    for role, image in manifest["images"].items():
        if image["repository"] != f"ghcr.io/the-agenticflow/workspace-runtime-{role}":
            raise ValueError(f"Wrong repository for {role}")
    if evidence["candidate_sha256"] != hashlib.sha256(raw).hexdigest() or evidence[
        "backends"
    ] != {"docker": "success", "kubernetes": "success"}:
        raise ValueError("Both backends must pass for the exact candidate manifest")
    manifest["status"] = "compatible"
    manifest["compatibility"] = evidence["compatibility"]
    validate(manifest, schema)
    if (
        not manifest["compatibility"]["openflows_template_parameter_schema_versions"]
        or not manifest["compatibility"]["minimum_manager_version"]
    ):
        raise ValueError("Missing tested template schema or Manager version")
    return manifest


if __name__ == "__main__":
    result = promote(
        Path("candidate-manifest.json").read_bytes(),
        json.loads(Path("evidence/result.json").read_text()),
        os.environ["TAG"],
        json.loads(Path("manifests/release.schema.json").read_text()),
    )
    Path("release-manifest.json").write_text(json.dumps(result, indent=2) + "\n")
