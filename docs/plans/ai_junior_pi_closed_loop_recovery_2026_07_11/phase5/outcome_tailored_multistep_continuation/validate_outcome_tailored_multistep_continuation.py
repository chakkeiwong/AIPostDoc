#!/usr/bin/env python3
"""Validate Phase 5ZB before exposure or at terminal continuation state."""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path
from typing import Any


REPO_ROOT = Path(__file__).resolve().parents[5]
PROGRAM_ROOT = Path("docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11")
RUN_ROOT = PROGRAM_ROOT / "phase5/outcome_tailored_multistep_continuation"
BUILDER_PATH = RUN_ROOT / "build_outcome_tailored_multistep_continuation.py"
CONTRACT_PATH = RUN_ROOT / "continuation_contract.json"
INVENTORY_PATH = RUN_ROOT / "immutable_predecessor_inventory.json"
CANDIDATE_PATH = RUN_ROOT / "candidate_bindings.json"
INVOCATION_PATH = RUN_ROOT / "invocation_manifest.json"
TRACE_PATH = RUN_ROOT / "continuation_trace.json"
DIAGNOSTIC_PATH = RUN_ROOT / "continuation_diagnostic.json"


def _module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, REPO_ROOT / path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"module_import_failed:{path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _builder():
    return _module(BUILDER_PATH, "phase5zb_builder")


def _load(path: Path) -> Any:
    return json.loads((REPO_ROOT / path).read_text(encoding="utf-8"))


def validate(
    *,
    contract_override: dict[str, Any] | None = None,
    inventory_override: dict[str, Any] | None = None,
    candidate_override: dict[str, Any] | None = None,
    prompt_overrides: dict[tuple[str, int], bytes] | None = None,
    invocation_override: dict[str, Any] | None = None,
    response_overrides: dict[tuple[str, int], bytes] | None = None,
    diagnostic_override: dict[str, Any] | None = None,
) -> dict[str, Any]:
    builder = _builder()
    errors: list[str] = []

    expected_contract = builder.build_contract()
    contract = contract_override or _load(CONTRACT_PATH)
    if contract != expected_contract:
        errors.append("contract_or_dependency_drift")
    if contract.get("claim_scope") != builder.CLAIM_SCOPE:
        errors.append("claim_scope_drift")
    if contract.get("legend_text") != builder.phase5za().LEGEND:
        errors.append("legend_text_drift")
    if contract.get("legend_insertion_sha256") != builder._sha256_bytes(
        builder.phase5za().LEGEND_INSERTION
    ):
        errors.append("legend_hash_drift")
    if contract.get("stop_contract", {}).get("family_local_budgets") != builder.BUDGETS:
        errors.append("family_budget_drift")
    if contract.get("stop_contract", {}).get("total_invocation_ceiling") != 6:
        errors.append("total_budget_drift")
    for field in (
        "comparative_score_authorized",
        "causal_effect_authorized",
        "held_out_status",
        "scientific_or_content_scoring_authorized",
    ):
        if contract.get(field) is not False:
            errors.append(f"contract_forbidden_promotion:{field}")

    expected_inventory = {
        "schema_version": "ai_junior_pi_phase5zb_predecessor_inventory.v1",
        "rows": builder.inventory_rows(),
    }
    inventory = inventory_override or _load(INVENTORY_PATH)
    if inventory != expected_inventory:
        errors.append("inventory_manifest_drift")
    for mapping in (builder.EXPECTED_UPSTREAM, builder.EXPECTED_DEPENDENCIES):
        for path, (digest, size) in mapping.items():
            target = REPO_ROOT / path
            if not target.is_file():
                errors.append(f"immutable_dependency_missing:{path}")
                continue
            payload = target.read_bytes()
            if builder._sha256_bytes(payload) != digest or len(payload) != size:
                errors.append(f"immutable_dependency_drift:{path}")

    predecessor_validator = _module(
        builder.PHASE5ZA_VALIDATOR_PATH, "phase5zb_phase5za_validator"
    ).validate()
    if not predecessor_validator.get("accepted"):
        errors.append("phase5za_terminal_validator_failed")
    if predecessor_validator.get("pre_exposure") is not False:
        errors.append("phase5za_not_terminal")

    expected_candidates = builder.candidate_bindings()
    candidates = candidate_override or _load(CANDIDATE_PATH)
    if candidates != expected_candidates:
        errors.append("candidate_binding_drift")
    z = builder.phase5z()
    for family in ("PP", "MX"):
        target = REPO_ROOT / z.TARGET_PATHS[family]
        if builder._sha256_bytes(target.read_bytes()) != z.EXPECTED_TARGET_HASHES[family]:
            errors.append(f"source_target_drift:{family}")

    prompt_overrides = prompt_overrides or {}
    for family in builder.FAMILIES:
        state, history, _ = builder.reconstruct_entry(family)
        expected = builder.build_prompt(family, 1, state, [history])
        actual = prompt_overrides.get(
            (family, 1),
            (REPO_ROOT / builder.prompt_path(family, 1)).read_bytes()
            if (REPO_ROOT / builder.prompt_path(family, 1)).is_file()
            else b"",
        )
        if actual != expected:
            errors.append(f"first_prompt_drift:{family}")
        if not actual.endswith(builder.phase5za().LEGEND_INSERTION):
            errors.append(f"legend_not_exact_terminal_insertion:{family}")
        if actual.count(builder.phase5za().LEGEND_INSERTION) != 1:
            errors.append(f"legend_insertion_count:{family}")

    invocation = invocation_override
    if invocation is None and (REPO_ROOT / INVOCATION_PATH).exists():
        invocation = _load(INVOCATION_PATH)
    terminal_manifest = False
    rows: list[dict[str, Any]] = []
    if invocation is not None:
        if invocation.get("schema_version") != "ai_junior_pi_phase5zb_invocation_manifest.v1":
            errors.append("invocation_bad_schema")
        raw_rows = invocation.get("rows")
        if not isinstance(raw_rows, list):
            errors.append("invocation_rows_not_list")
            raw_rows = []
        rows = [row for row in raw_rows if isinstance(row, dict)]
        terminal_manifest = invocation.get("status") == "continuation_complete"
        seen: set[tuple[str, int]] = set()
        seen_worker_ids: set[str] = set()
        counts = {family: 0 for family in builder.FAMILIES}
        for row in raw_rows:
            if not isinstance(row, dict):
                errors.append("invocation_row_not_object")
                continue
            family, step = row.get("family"), row.get("step")
            key = (family, step)
            if (
                family not in builder.FAMILIES
                or not isinstance(step, int)
                or step not in range(1, builder.BUDGETS[family] + 1)
                or key in seen
            ):
                errors.append(f"invocation_key_invalid:{family}:{step}")
                continue
            seen.add(key)
            counts[family] += 1
            worker_id = row.get("worker_id")
            if not isinstance(worker_id, str) or not worker_id.strip():
                errors.append(f"invocation_worker_id_missing:{family}:{step}")
            elif worker_id in seen_worker_ids:
                errors.append(f"invocation_worker_id_reused:{family}:{step}")
            else:
                seen_worker_ids.add(worker_id)
            if row.get("worker_identity_evidence") != (
                "root_recorded_collaboration_task_name_not_independently_attested"
            ):
                errors.append(f"invocation_worker_identity_scope:{family}:{step}")
            if row.get("slot_consumed") is not True or row.get("fork_turns") != "none":
                errors.append(f"invocation_accounting_invalid:{family}:{step}")
            if row.get("followups") != 0 or row.get("response_repaired") is not False:
                errors.append(f"invocation_retry_or_repair:{family}:{step}")
            if row.get("worker_tools_after_input_delivery") != 0:
                errors.append(f"invocation_tool_use:{family}:{step}")
            expected_prompt_path = builder.prompt_path(family, step)
            if row.get("prompt_path") != expected_prompt_path.as_posix():
                errors.append(f"invocation_prompt_path:{family}:{step}")
            else:
                prompt_file = REPO_ROOT / expected_prompt_path
                if not prompt_file.is_file():
                    errors.append(f"invocation_prompt_missing:{family}:{step}")
                elif row.get("prompt_sha256") != builder._sha256_bytes(
                    prompt_file.read_bytes()
                ):
                    errors.append(f"invocation_prompt_hash:{family}:{step}")
            if row.get("response_path") != builder.response_path(family, step).as_posix():
                errors.append(f"invocation_response_path:{family}:{step}")
            elif response_overrides is None and not (
                REPO_ROOT / builder.response_path(family, step)
            ).is_file():
                errors.append(f"invocation_response_missing:{family}:{step}")
        if any(counts[family] > builder.BUDGETS[family] for family in builder.FAMILIES):
            errors.append("family_budget_exceeded")
        if len(rows) > 6:
            errors.append("total_budget_exceeded")
        if terminal_manifest:
            expected_keys = {
                (family, step)
                for family in builder.FAMILIES
                for step in range(1, builder.BUDGETS[family] + 1)
            }
            if seen != expected_keys:
                errors.append("terminal_invocation_set_incomplete_or_extra")
        if invocation.get("followups") not in (None, 0):
            errors.append("terminal_followups_not_zero")
        if invocation.get("response_repair") not in (None, False):
            errors.append("terminal_response_repair_not_false")
        if invocation.get("budget_transfer") not in (None, False):
            errors.append("terminal_budget_transfer_not_false")

    exposed = response_overrides is not None or any(
        (REPO_ROOT / builder.response_path(family, step)).exists()
        for family in builder.FAMILIES
        for step in range(1, builder.BUDGETS[family] + 1)
    )
    if exposed and response_overrides is None and invocation is None:
        errors.append("live_exposure_without_invocation_manifest")
    if exposed and response_overrides is None and invocation is not None and not terminal_manifest:
        errors.append("live_exposure_without_terminal_manifest")

    replay = None
    if exposed:
        replay = builder.replay(response_overrides=response_overrides)
        diagnostic = diagnostic_override or replay["diagnostic"]
        if diagnostic.get("claim_scope") != builder.CLAIM_SCOPE:
            errors.append("diagnostic_claim_scope_drift")
        if diagnostic.get("comparative_score") is not None:
            errors.append("diagnostic_comparative_score_present")
        if diagnostic.get("causal_effect_estimate") is not None:
            errors.append("diagnostic_causal_effect_present")
        if diagnostic.get("held_out_status") is not False:
            errors.append("diagnostic_heldout_relabeling")
        if diagnostic.get("scientific_or_content_scoring_performed") is not False:
            errors.append("diagnostic_scientific_scoring_present")
        if diagnostic.get("phase5z_result_remains") != "COMPLETE_NEGATIVE_0_OF_3_CONTROLLER_TRANSFER_CLOSURES":
            errors.append("phase5z_result_rewritten")
        if diagnostic.get("phase5za_result_remains") != "COMPLETE_TUNED_FIRST_ACTION_FEASIBILITY_3_OF_3_REUSED_FIXTURES_ONLY":
            errors.append("phase5za_result_rewritten")
        if terminal_manifest:
            if diagnostic.get("status") != "complete_tuned_multistep_trace":
                errors.append("terminal_diagnostic_not_complete")
            if len(diagnostic.get("families", [])) != 3:
                errors.append("terminal_family_count_not_three")
            for family_row in diagnostic.get("families", []):
                if family_row.get("stop_reason") == "awaiting_response":
                    errors.append(f"terminal_family_awaiting:{family_row.get('family')}")
                if family_row.get("invocation_slots_consumed", 0) > family_row.get("invocation_ceiling", -1):
                    errors.append(f"terminal_family_budget_exceeded:{family_row.get('family')}")
            for family, trace_rows in replay["trace"].items():
                for row in trace_rows:
                    if row.get("copied_predecessor_response") is True:
                        errors.append(f"copied_predecessor_response:{family}:{row.get('step')}")
        if terminal_manifest and response_overrides is None:
            if not (REPO_ROOT / TRACE_PATH).is_file() or _load(TRACE_PATH) != replay["trace"]:
                errors.append("terminal_trace_drift")
            if not (REPO_ROOT / DIAGNOSTIC_PATH).is_file() or _load(DIAGNOSTIC_PATH) != replay["diagnostic"]:
                errors.append("terminal_diagnostic_drift")
            for row in rows:
                family, step = row["family"], row["step"]
                raw = (REPO_ROOT / builder.response_path(family, step)).read_bytes()
                trace_row = replay["trace"][family][step - 1]
                if trace_row.get("response_sha256") != builder._sha256_bytes(raw):
                    errors.append(f"terminal_response_hash_drift:{family}:{step}")

    return {
        "schema_version": "ai_junior_pi_phase5zb_validation.v1",
        "accepted": not errors,
        "status": "accepted" if not errors else "blocked",
        "pre_exposure": not exposed,
        "errors": sorted(set(errors)),
        "diagnostic": None if replay is None else replay["diagnostic"],
    }


def main() -> int:
    result = validate()
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result["accepted"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
