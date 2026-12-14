#!/usr/bin/env python3
"""Validate Phase 5Z pre-exposure or completed first-pass artifacts."""

from __future__ import annotations

import importlib.util
import hashlib
import json
from pathlib import Path
from typing import Any


REPO_ROOT = Path(__file__).resolve().parents[5]
PROGRAM_ROOT = Path("docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11")
RUN_ROOT = PROGRAM_ROOT / "phase5/multifamily_repair_loop"
BUILDER_PATH = RUN_ROOT / "build_multifamily_repair_loop.py"
CONTRACT_PATH = RUN_ROOT / "multifamily_contract.json"
INVOCATION_PATH = RUN_ROOT / "invocation_manifest.json"
TRACE_PATH = RUN_ROOT / "multifamily_trace.json"
DIAGNOSTIC_PATH = RUN_ROOT / "multifamily_diagnostic.json"


def _sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def _module():
    spec = importlib.util.spec_from_file_location(
        "phase5z_builder", REPO_ROOT / BUILDER_PATH
    )
    if spec is None or spec.loader is None:
        raise RuntimeError("phase5z_builder_import_failed")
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
    invocation_override: dict[str, Any] | None = None,
    response_overrides: dict[tuple[str, int], bytes] | None = None,
) -> dict[str, Any]:
    builder = _module()
    errors: list[str] = []
    warnings: list[str] = []
    expected = builder.build_contract()
    contract = contract_override if contract_override is not None else _load(CONTRACT_PATH)
    if contract != expected:
        errors.append("contract_or_dependency_drift")
    if contract.get("allowed_dynamic_prompt_fields") != list(
        builder.ALLOWED_DYNAMIC_PROMPT_FIELDS
    ):
        errors.append("dynamic_prompt_field_drift")
    stop = contract.get("stop_contract", {})
    expected_stop = {
        "complete_state_hash_scope": "canonical_PublicSeedState_sha256",
        "unchanged_threshold": 1,
        "every_spawn_attempt_consumes_slot": True,
        "retry": False,
        "followup": False,
        "budget_transfer": False,
        "prompt_repair_after_response": False,
        "family_substitution": False,
        "infrastructure_failure_consumes_and_stops": True,
    }
    if stop != expected_stop:
        errors.append("stop_contract_drift")
    if contract.get("limits", {}).get("total_invocation_ceiling") != 12:
        errors.append("total_budget_drift")
    for family in builder.FAMILIES:
        row = contract.get("families", {}).get(family, {})
        if row.get("invocation_ceiling") != builder.BUDGETS[family]:
            errors.append(f"family_budget_drift:{family}")
        if row.get("initial_state_sha256") != builder.EXPECTED_INITIAL_STATE_HASHES[family]:
            errors.append(f"family_state_drift:{family}")
        if row.get("propositions") != builder.family_propositions()[family]:
            errors.append(f"family_proposition_drift:{family}")
        if row.get("forbidden_contradictions") != builder.forbidden_contradictions()[family]:
            errors.append(f"family_contradiction_drift:{family}")
        first = REPO_ROOT / builder.prompt_path(family, 1)
        if not first.is_file() or first.read_bytes() != builder.build_prompt(
            family, 1, builder.build_initial_state(family), []
        ):
            errors.append(f"first_prompt_drift:{family}")

    invocation = invocation_override
    if invocation is None and (REPO_ROOT / INVOCATION_PATH).exists():
        invocation = _load(INVOCATION_PATH)
    invocation_rows: list[dict[str, Any]] = []
    terminal_manifest = False
    if invocation is not None:
        if invocation.get("schema_version") != "ai_junior_pi_phase5z_invocation_manifest.v1":
            errors.append("invocation_manifest_bad_schema")
        rows = invocation.get("rows")
        if not isinstance(rows, list):
            errors.append("invocation_rows_not_list")
            rows = []
        invocation_rows = [row for row in rows if isinstance(row, dict)]
        terminal_manifest = invocation.get("status") == "first_pass_complete"
        seen: set[tuple[str, int]] = set()
        for row in rows:
            if not isinstance(row, dict):
                errors.append("invocation_row_not_object")
                continue
            key = (row.get("family"), row.get("step"))
            family, step = key
            if (
                family not in builder.FAMILIES
                or not isinstance(step, int)
                or step not in range(1, builder.BUDGETS[family] + 1)
                or key in seen
            ):
                errors.append(f"invocation_key_invalid:{family}:{step}")
                continue
            seen.add(key)
            if row.get("slot_consumed") is not True or row.get("fork_turns") != "none":
                errors.append(f"invocation_accounting_invalid:{family}:{step}")
            if row.get("followups") != 0 or row.get("response_repaired") is not False:
                errors.append(f"invocation_retry_or_repair:{family}:{step}")
            if row.get("worker_tools_after_input_delivery") != 0:
                errors.append(f"invocation_tool_use:{family}:{step}")
            response_path = row.get("response_path")
            expected_path = builder.response_path(family, step).as_posix()
            if response_path != expected_path:
                errors.append(f"invocation_response_path:{family}:{step}")
            elif not (REPO_ROOT / builder.response_path(family, step)).is_file():
                errors.append(f"invocation_response_missing:{family}:{step}")
        if terminal_manifest:
            if seen != {(family, 1) for family in builder.FAMILIES}:
                errors.append("terminal_invocation_set_not_exact_first_slots")
            if invocation.get("budget_transfer") is not False:
                errors.append("terminal_budget_transfer_not_false")
            if invocation.get("followups") != 0:
                errors.append("terminal_followups_not_zero")
            if invocation.get("response_repair") is not False:
                errors.append("terminal_response_repair_not_false")
    complete_responses = any(
        (REPO_ROOT / builder.response_path(family, step)).exists()
        for family in builder.FAMILIES
        for step in range(1, builder.BUDGETS[family] + 1)
    ) or bool(response_overrides)
    replay = None
    if complete_responses:
        replay = builder.replay(response_overrides=response_overrides)
        errors.extend(replay["diagnostic"]["errors"])
        if terminal_manifest and response_overrides is None:
            diagnostic = replay["diagnostic"]
            if diagnostic.get("status") != "accepted_open_development_first_pass_trace":
                errors.append("terminal_diagnostic_not_complete")
            families = diagnostic.get("families", [])
            if {
                row.get("family") for row in families if isinstance(row, dict)
            } != set(builder.FAMILIES):
                errors.append("terminal_family_set_mismatch")
            for row in families:
                family = row.get("family")
                if row.get("stop_reason") == "awaiting_response":
                    errors.append(f"terminal_family_awaiting:{family}")
                if row.get("invocation_slots_consumed") != 1:
                    errors.append(f"terminal_family_slot_count:{family}")
                if row.get("stop_reason") != "unchanged_state_stop":
                    errors.append(f"terminal_family_stop_reason:{family}")
                if row.get("closure") is not False:
                    errors.append(f"terminal_family_closure_drift:{family}")
            if not diagnostic.get("first_pass_dispositions_immutable"):
                errors.append("terminal_first_pass_not_immutable")
            if diagnostic.get("comparative_score") is not None:
                errors.append("terminal_comparative_score_present")
            if not (REPO_ROOT / TRACE_PATH).is_file() or _load(TRACE_PATH) != replay["trace"]:
                errors.append("terminal_trace_drift")
            if not (REPO_ROOT / DIAGNOSTIC_PATH).is_file() or _load(DIAGNOSTIC_PATH) != diagnostic:
                errors.append("terminal_diagnostic_drift")
            for row in invocation_rows:
                family = row["family"]
                step = row["step"]
                raw = (REPO_ROOT / builder.response_path(family, step)).read_bytes()
                trace_row = replay["trace"][family][0]
                if trace_row.get("response_sha256") != _sha256_bytes(raw):
                    errors.append(f"terminal_response_hash_drift:{family}:{step}")
                if trace_row.get("response_bytes") != len(raw):
                    errors.append(f"terminal_response_size_drift:{family}:{step}")
            for family in ("PP", "MX"):
                row = next(item for item in families if item["family"] == family)
                candidate = REPO_ROOT / builder.candidate_path(family)
                if not candidate.is_file():
                    errors.append(f"terminal_candidate_missing:{family}")
                else:
                    content = candidate.read_text(encoding="utf-8")
                    if not content.endswith("\n"):
                        errors.append(f"terminal_candidate_newline:{family}")
                    digest = _sha256_bytes(content.rstrip("\n").encode("utf-8"))
                    if digest != row.get("candidate_delta_sha256"):
                        errors.append(f"terminal_candidate_content_drift:{family}")
                target = REPO_ROOT / builder.TARGET_PATHS[family]
                if _sha256_bytes(target.read_bytes()) != builder.EXPECTED_TARGET_HASHES[family]:
                    errors.append(f"terminal_target_source_drift:{family}")

    accepted = not errors
    return {
        "schema_version": "ai_junior_pi_phase5z_validation.v1",
        "accepted": accepted,
        "status": "accepted" if accepted else "blocked",
        "pre_exposure": not complete_responses,
        "errors": sorted(set(errors)),
        "warnings": warnings,
        "diagnostic": None if replay is None else replay["diagnostic"],
    }


def main() -> int:
    result = validate()
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result["accepted"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
