from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .models import ValidationResult


FIXTURE_SCHEMA = "dynaremcp.scholarly_harness.fixtures.v1"
H0_SCHEMA = "dynaremcp.scholarly_harness.h0.v1"
REPLAY_INPUT_SCHEMA = "dynaremcp.scholarly_harness.replay_inputs.v1"


def validate_h0_fixture_freeze(root: Path) -> ValidationResult:
    errors: list[str] = []
    manifest_path = root / "fixture_manifest.json"
    contract_path = root / "h0_contract.json"
    worker_root = root / "worker"
    oracle_root = root / "oracle"
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        contract = json.loads(contract_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return ValidationResult(False, (f"could not load H0 fixture freeze: {exc}",))
    if manifest.get("schema_version") != FIXTURE_SCHEMA:
        errors.append(f"fixture manifest schema must be {FIXTURE_SCHEMA}")
    if contract.get("schema_version") != H0_SCHEMA:
        errors.append(f"H0 contract schema must be {H0_SCHEMA}")
    cases = manifest.get("cases")
    if not isinstance(cases, list):
        errors.append("fixture manifest cases must be a list")
        cases = []
    ids = [str(case.get("case_id", "")) for case in cases if isinstance(case, dict)]
    if len(ids) != len(set(ids)):
        errors.append("fixture case IDs must be unique")
    required = set(contract.get("required_families", []))
    families = {str(case.get("family")) for case in cases if isinstance(case, dict)}
    missing = sorted(required - families)
    if missing:
        errors.append("missing required H0 failure families: " + ", ".join(missing))
    clean = sum(1 for case in cases if isinstance(case, dict) and case.get("family") == "clean_control")
    if clean < int(contract.get("clean_control_floor", 0)):
        errors.append("clean-control floor is not met")
    development = {str(case.get("case_id")) for case in cases if case.get("partition") == "development"}
    heldout = {str(case.get("case_id")) for case in cases if case.get("partition") == "heldout"}
    if development & heldout:
        errors.append("development and held-out fixture IDs overlap")
    if development != set(contract.get("development_fixture_ids", [])):
        errors.append("development fixture IDs do not match H0 contract")
    if heldout != set(contract.get("heldout_fixture_ids", [])):
        errors.append("held-out fixture IDs do not match H0 contract")
    if not worker_root.is_dir() or not oracle_root.is_dir():
        errors.append("worker and oracle roots must both exist")
    else:
        worker_paths = {path.resolve() for path in worker_root.rglob("*") if path.is_file()}
        oracle_paths = {path.resolve() for path in oracle_root.rglob("*") if path.is_file()}
        if worker_paths & oracle_paths:
            errors.append("worker and oracle files overlap")
        if any("oracle" in path.name.lower() for path in worker_paths):
            errors.append("worker root exposes an oracle-named file")
        replay_path = worker_root / "replay_inputs.json"
        try:
            replay = json.loads(replay_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"worker replay inputs are missing or invalid: {exc}")
        else:
            if replay.get("schema_version") != REPLAY_INPUT_SCHEMA:
                errors.append(f"worker replay input schema must be {REPLAY_INPUT_SCHEMA}")
            worker_cases = replay.get("cases")
            worker_ids = {
                str(case.get("worker_case_id")) for case in cases if isinstance(case, dict)
            }
            if not isinstance(worker_cases, dict) or set(worker_cases) != worker_ids:
                errors.append("worker replay case IDs do not match the frozen manifest")
            forbidden = {"case_id", "partition", "family", "expected", "hard_findings", "oracle"}
            for worker_id, worker_case in (worker_cases.items() if isinstance(worker_cases, dict) else []):
                serialized = json.dumps(worker_case, sort_keys=True).lower()
                leaked = sorted(field for field in forbidden if f'"{field}"' in serialized)
                if leaked:
                    errors.append(f"worker replay case {worker_id} leaks evaluation fields: {', '.join(leaked)}")
    return ValidationResult(
        not errors,
        tuple(errors),
        details={
            "case_count": len(cases),
            "development_count": len(development),
            "heldout_count": len(heldout),
            "clean_control_count": clean,
            "families": sorted(families),
        },
    )


def load_oracles(root: Path) -> dict[str, Any]:
    return json.loads((root / "oracle" / "failure_oracles.json").read_text(encoding="utf-8"))
