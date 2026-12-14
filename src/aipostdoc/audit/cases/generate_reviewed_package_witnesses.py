from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[4]
DATA = Path(__file__).with_name("data")
SPECS = (
    {
        "plugin_id": "born-pfeifer-reviewed-v1",
        "directory": ROOT
        / (
            "docs/AIpostdoc/literature/"
            "born_pfeifer_2018_foundation_corpus_2026_07_13/"
            "10_report_and_code_package"
        ),
        "output": "born_pfeifer_reviewed_package_witness.json",
        "allowed_drift_roles": ("runbook",),
    },
    {
        "plugin_id": "aguiar-gopinath-reviewed-v1",
        "directory": ROOT
        / (
            "docs/AIpostdoc/literature/"
            "aguiar_gopinath_2007_foundation_corpus_2026_07_14/"
            "10_report_and_code_package"
        ),
        "output": "aguiar_gopinath_reviewed_package_witness.json",
        "allowed_drift_roles": (),
    },
)


def canonical_json_bytes(value: Any) -> bytes:
    return (
        json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False)
        + "\n"
    ).encode("utf-8")


def build_witness(spec: dict[str, Any]) -> dict[str, Any]:
    directory = spec["directory"]
    manifest_path = directory / "package_manifest.json"
    validation_path = directory / "package_validation.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    validation = json.loads(validation_path.read_text(encoding="utf-8"))
    if validation.get("accepted") is not True or validation.get("errors") != []:
        raise ValueError(f"stored_package_validation_not_accepted:{spec['plugin_id']}")
    rows = manifest.get("files")
    if not isinstance(rows, list) or not rows:
        raise ValueError(f"package_manifest_rows_missing:{spec['plugin_id']}")
    allowed = set(spec["allowed_drift_roles"])
    drift: list[dict[str, str]] = []
    for index, row in enumerate(rows):
        path = ROOT / str(row.get("path", ""))
        if not path.is_file() or path.is_symlink():
            raise ValueError(f"package_source_missing:{spec['plugin_id']}:{index}")
        observed = hashlib.sha256(path.read_bytes()).hexdigest()
        if observed != row.get("sha256"):
            role = str(row.get("role", index))
            if role not in allowed:
                raise ValueError(f"package_source_hash_mismatch:{spec['plugin_id']}:{role}")
            drift.append(
                {
                    "role": role,
                    "path": str(row["path"]),
                    "expected_sha256": str(row["sha256"]),
                    "observed_sha256": observed,
                }
            )
    return {
        "schema_version": "audit_reviewed_package_witness.v1",
        "case_plugin": spec["plugin_id"],
        "source_artifact_sha256": {
            "package_manifest.json": hashlib.sha256(manifest_path.read_bytes()).hexdigest(),
            "package_validation.json": hashlib.sha256(validation_path.read_bytes()).hexdigest(),
        },
        "source_manifest_rows": [
            {"path": row["path"], "role": row["role"], "sha256": row["sha256"]}
            for row in rows
        ],
        "reviewed_package": {
            "package_id": manifest.get("package_id"),
            "schema_version": manifest.get("schema_version"),
            "scientific_status": manifest.get("scientific_status"),
            "verdict": manifest.get("verdict", manifest.get("provisional_verdict")),
            "independent_material_review_status": manifest.get(
                "independent_material_review_status"
            ),
            "git_commit_at_manifest_write": manifest.get("git_commit_at_manifest_write"),
            "validation_schema_version": validation.get("schema_version"),
            "validation_check_names": sorted(validation.get("checks", {})),
        },
        "promotion_validation": {
            "stored_validation_accepted": True,
            "stored_validation_errors": [],
            "source_validation_passed_with_declared_drift": True,
            "exact_hash_match_count": len(rows) - len(drift),
            "source_file_count": len(rows),
            "explanatory_non_scientific_drift": drift,
        },
        "reproducibility_scope": {
            "reviewed_record_replay_reproducible_from_bundle": True,
            "current_raw_package_revalidation_from_bundle": False,
            "fresh_scientific_execution": False,
            "raw_outputs_bundled": False,
        },
        "nonclaims": sorted(
            set(manifest.get("nonclaims", ()))
            | {
                "current_raw_package_revalidation_from_compact_bundle",
                "fresh_scientific_execution",
                "product_readiness",
            }
        ),
    }


def main() -> int:
    DATA.mkdir(parents=True, exist_ok=True)
    for spec in SPECS:
        output = DATA / spec["output"]
        temporary = output.with_suffix(".tmp")
        temporary.write_bytes(canonical_json_bytes(build_witness(spec)))
        os.replace(temporary, output)
        print(f"{output.name} {hashlib.sha256(output.read_bytes()).hexdigest()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
