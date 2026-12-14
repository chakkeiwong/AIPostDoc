#!/usr/bin/env python3
"""Validate the Phase 5ZC interface freeze before source selection."""

from __future__ import annotations

import hashlib
import importlib.util
import json
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[5]
RUN_ROOT = Path(
    "docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/"
    "phase5/fixed_interface_new_br_task"
)
FREEZE_PATH = RUN_ROOT / "interface_freeze.json"
LEGEND_SOURCE = Path(
    "docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/phase5/"
    "outcome_tailored_interface_diagnostic/"
    "build_outcome_tailored_interface_diagnostic.py"
)
PROMPT_SOURCE = Path(
    "docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/phase5/"
    "multifamily_repair_loop/build_multifamily_repair_loop.py"
)
EXPECTED_ABSENT = (
    RUN_ROOT / "source_search_log.md",
    RUN_ROOT / "source_capture.json",
    RUN_ROOT / "source_evidence.md",
    RUN_ROOT / "task/BR-EXP-02.md",
    RUN_ROOT / "task_contract.json",
    RUN_ROOT / "prompts/BR-EXP-02-step-01.txt",
    RUN_ROOT / "prompts/BR-EXP-02-step-02.txt",
    RUN_ROOT / "responses/BR-EXP-02-step-01.raw.txt",
    RUN_ROOT / "responses/BR-EXP-02-step-02.raw.txt",
)


def _sha256(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def _load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, REPO_ROOT / path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"module_import_failed:{path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def validate() -> dict[str, object]:
    freeze = json.loads((REPO_ROOT / FREEZE_PATH).read_text(encoding="utf-8"))
    errors: list[str] = []

    if freeze.get("schema_version") != "ai_junior_pi_phase5zc_interface_freeze.v1":
        errors.append("bad_schema_version")
    if freeze.get("status") != "frozen_before_source_selection":
        errors.append("bad_freeze_status")
    if freeze.get("claim_scope") != (
        "one_task_fixed_interface_feasibility_conditional_on_source_and_task_fit_only"
    ):
        errors.append("claim_scope_drift")
    if freeze.get("task_id_reserved") != "BR-EXP-02" or freeze.get("task_family") != "BR":
        errors.append("task_identity_drift")
    if freeze.get("task_or_source_bytes_present_at_freeze") is not False:
        errors.append("source_present_at_freeze_claim")
    if freeze.get("task_or_source_paths_present_at_freeze") != []:
        errors.append("source_path_present_at_freeze_claim")
    if freeze.get("invocation_ceiling") != 2:
        errors.append("invocation_ceiling_drift")
    if freeze.get("response_size_limit_bytes") != 24576:
        errors.append("response_limit_drift")

    seen_roles: set[str] = set()
    for row in freeze.get("bindings", []):
        role = row.get("role")
        if not isinstance(role, str) or role in seen_roles:
            errors.append(f"binding_role_invalid:{role}")
            continue
        seen_roles.add(role)
        path = REPO_ROOT / row["path"]
        if not path.is_file():
            errors.append(f"binding_missing:{role}")
            continue
        payload = path.read_bytes()
        if _sha256(payload) != row.get("sha256") or len(payload) != row.get("bytes"):
            errors.append(f"binding_drift:{role}")

    legend_module = _load_module(LEGEND_SOURCE, "phase5zc_legend")
    legend = freeze.get("legend", {})
    if _sha256(legend_module.LEGEND_INSERTION) != legend.get("sha256"):
        errors.append("legend_hash_drift")
    if len(legend_module.LEGEND_INSERTION) != legend.get("bytes"):
        errors.append("legend_size_drift")

    prompt_module = _load_module(PROMPT_SOURCE, "phase5zc_prompt")
    if tuple(freeze.get("allowed_dynamic_prompt_fields", [])) != tuple(
        prompt_module.ALLOWED_DYNAMIC_PROMPT_FIELDS
    ):
        errors.append("dynamic_prompt_fields_drift")
    if freeze.get("response_size_limit_bytes") != prompt_module.MAX_RESPONSE_BYTES:
        errors.append("prompt_response_limit_drift")

    present = [path.as_posix() for path in EXPECTED_ABSENT if (REPO_ROOT / path).exists()]
    if present:
        errors.append("post_freeze_source_or_task_already_present:" + ",".join(present))

    return {
        "schema_version": "ai_junior_pi_phase5zc_interface_freeze_validation.v1",
        "status": "accepted" if not errors else "blocked",
        "accepted": not errors,
        "errors": sorted(errors),
        "binding_count": len(freeze.get("bindings", [])),
        "task_or_source_paths_present_now": present,
        "claim_scope": freeze.get("claim_scope"),
    }


def main() -> int:
    result = validate()
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result["accepted"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
