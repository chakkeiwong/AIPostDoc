#!/usr/bin/env python3
"""Validate Phase 5ZA before exposure or after the three first responses."""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path
from typing import Any


REPO_ROOT = Path(__file__).resolve().parents[5]
PROGRAM_ROOT = Path("docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11")
RUN_ROOT = PROGRAM_ROOT / "phase5/outcome_tailored_interface_diagnostic"
BUILDER_PATH = RUN_ROOT / "build_outcome_tailored_interface_diagnostic.py"
CONTRACT_PATH = RUN_ROOT / "diagnostic_contract.json"
INVENTORY_PATH = RUN_ROOT / "immutable_phase5z_inventory.json"
INVOCATION_PATH = RUN_ROOT / "invocation_manifest.json"
TRACE_PATH = RUN_ROOT / "first_action_trace.json"
DIAGNOSTIC_PATH = RUN_ROOT / "first_action_diagnostic.json"


def _module():
    spec = importlib.util.spec_from_file_location(
        "phase5za_builder", REPO_ROOT / BUILDER_PATH
    )
    if spec is None or spec.loader is None:
        raise RuntimeError("phase5za_builder_import_failed")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _load(path: Path) -> dict[str, Any]:
    value = json.loads((REPO_ROOT / path).read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"root_not_object:{path}")
    return value


def validate(
    *,
    contract_override: dict[str, Any] | None = None,
    inventory_override: dict[str, Any] | None = None,
    prompt_overrides: dict[str, bytes] | None = None,
    invocation_override: dict[str, Any] | None = None,
    response_overrides: dict[str, bytes] | None = None,
    diagnostic_override: dict[str, Any] | None = None,
) -> dict[str, Any]:
    builder = _module()
    errors: list[str] = []

    expected_contract = builder.build_contract()
    contract = contract_override or _load(CONTRACT_PATH)
    if contract != expected_contract:
        errors.append("contract_drift")
    errors.extend(builder.legend_errors(contract.get("legend", {}).get("text", "")))
    if contract.get("claim_scope") != builder.CLAIM_SCOPE:
        errors.append("claim_scope_drift")
    if contract.get("comparative_score_authorized") is not False:
        errors.append("comparative_score_authorized")
    if contract.get("held_out_status") is not False:
        errors.append("heldout_relabeling")
    if contract.get("content_scoring_authorized") is not False:
        errors.append("content_scoring_authorized")
    stop = contract.get("stop_contract", {})
    if stop != {
        "one_fresh_first_response_per_family": True,
        "total_invocation_ceiling": 3,
        "retry": False,
        "followup": False,
        "response_repair": False,
        "replacement": False,
        "budget_transfer": False,
    }:
        errors.append("stop_contract_drift")

    expected_inventory = {
        "schema_version": "ai_junior_pi_phase5za_phase5z_inventory.v1",
        "status": "immutable_reference",
        "rows": builder.inventory_rows(),
    }
    inventory = inventory_override or _load(INVENTORY_PATH)
    if inventory != expected_inventory:
        errors.append("inventory_manifest_drift")
    for path, (digest, size) in builder.EXPECTED_PHASE5Z_INVENTORY.items():
        target = REPO_ROOT / path
        if not target.is_file():
            errors.append(f"phase5z_inventory_missing:{path}")
            continue
        payload = target.read_bytes()
        if builder._sha256_bytes(payload) != digest or len(payload) != size:
            errors.append(f"phase5z_inventory_drift:{path}")

    prompt_overrides = prompt_overrides or {}
    for family in builder.FAMILIES:
        old = (REPO_ROOT / builder.old_prompt_path(family)).read_bytes()
        actual = prompt_overrides.get(
            family,
            (REPO_ROOT / builder.prompt_path(family)).read_bytes()
            if (REPO_ROOT / builder.prompt_path(family)).is_file()
            else b"",
        )
        expected = old + builder.LEGEND_INSERTION
        if actual != expected:
            errors.append(f"prompt_diff_not_exact_append:{family}")
        elif not actual.startswith(old) or actual[len(old) :] != builder.LEGEND_INSERTION:
            errors.append(f"prompt_insertion_boundary_drift:{family}")

    invocation = invocation_override
    if invocation is None and (REPO_ROOT / INVOCATION_PATH).exists():
        invocation = _load(INVOCATION_PATH)
    terminal_manifest = False
    invocation_rows: list[dict[str, Any]] = []
    if invocation is not None:
        if invocation.get("schema_version") != "ai_junior_pi_phase5za_invocation_manifest.v1":
            errors.append("invocation_bad_schema")
        rows = invocation.get("rows")
        if not isinstance(rows, list):
            errors.append("invocation_rows_not_list")
            rows = []
        invocation_rows = [row for row in rows if isinstance(row, dict)]
        terminal_manifest = invocation.get("status") == "first_action_set_complete"
        seen: set[str] = set()
        for row in rows:
            if not isinstance(row, dict):
                errors.append("invocation_row_not_object")
                continue
            family = row.get("family")
            if family not in builder.FAMILIES or family in seen:
                errors.append(f"invocation_family_invalid:{family}")
                continue
            seen.add(family)
            if row.get("slot_consumed") is not True or row.get("fork_turns") != "none":
                errors.append(f"invocation_accounting_invalid:{family}")
            if row.get("followups") != 0 or row.get("response_repaired") is not False:
                errors.append(f"invocation_retry_or_repair:{family}")
            if row.get("worker_tools_after_input_delivery") != 0:
                errors.append(f"invocation_tool_use:{family}")
            if row.get("response_path") != builder.response_path(family).as_posix():
                errors.append(f"invocation_response_path:{family}")
            elif response_overrides is None and not (
                REPO_ROOT / builder.response_path(family)
            ).is_file():
                errors.append(f"invocation_response_missing:{family}")
        if terminal_manifest:
            if seen != set(builder.FAMILIES):
                errors.append("terminal_invocation_set_not_exact")
            if invocation.get("followups") != 0:
                errors.append("terminal_followups_not_zero")
            if invocation.get("response_repair") is not False:
                errors.append("terminal_response_repair_not_false")
            if invocation.get("budget_transfer") is not False:
                errors.append("terminal_budget_transfer_not_false")

    exposed = response_overrides is not None or any(
        (REPO_ROOT / builder.response_path(family)).exists()
        for family in builder.FAMILIES
    )
    if exposed and response_overrides is None and invocation is None:
        errors.append("live_exposure_without_invocation_manifest")
    if exposed and response_overrides is None and invocation is not None and not terminal_manifest:
        errors.append("live_exposure_without_terminal_invocation_manifest")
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
        if diagnostic.get("content_scoring_performed") is not False:
            errors.append("diagnostic_content_scoring_present")
        if diagnostic.get("phase5z_result_remains") != "COMPLETE_NEGATIVE_0_OF_3_CONTROLLER_TRANSFER_CLOSURES":
            errors.append("phase5z_result_rewritten")
        if terminal_manifest:
            if diagnostic.get("status") != "complete_tuned_first_action_trace":
                errors.append("terminal_diagnostic_not_complete")
            if any(
                row.get("status") != "processed_once"
                for row in diagnostic.get("families", [])
            ):
                errors.append("terminal_family_not_processed_once")
            if len(replay["trace"]) != 3:
                errors.append("terminal_trace_count_not_three")
            if {row.get("family") for row in replay["trace"]} != set(builder.FAMILIES):
                errors.append("terminal_trace_family_set_mismatch")
            if diagnostic.get("family_pass_count") not in range(4):
                errors.append("terminal_pass_count_invalid")
            else:
                expected_decision = builder.DECISIONS[diagnostic["family_pass_count"]]
                if diagnostic.get("decision") != expected_decision:
                    errors.append("terminal_decision_table_drift")
            for row in replay["trace"]:
                if row.get("copied_phase5z_response") is True:
                    errors.append(f"copied_phase5z_response:{row.get('family')}")
        if terminal_manifest and response_overrides is None:
            if not (REPO_ROOT / TRACE_PATH).is_file() or json.loads(
                (REPO_ROOT / TRACE_PATH).read_text(encoding="utf-8")
            ) != replay["trace"]:
                errors.append("terminal_trace_drift")
            if not (REPO_ROOT / DIAGNOSTIC_PATH).is_file() or _load(
                DIAGNOSTIC_PATH
            ) != replay["diagnostic"]:
                errors.append("terminal_diagnostic_drift")
            for row in invocation_rows:
                family = row["family"]
                raw = (REPO_ROOT / builder.response_path(family)).read_bytes()
                trace_row = next(item for item in replay["trace"] if item["family"] == family)
                if trace_row["response_sha256"] != builder._sha256_bytes(raw):
                    errors.append(f"terminal_response_hash_drift:{family}")
                if trace_row["response_bytes"] != len(raw):
                    errors.append(f"terminal_response_size_drift:{family}")

    return {
        "schema_version": "ai_junior_pi_phase5za_validation.v1",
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
