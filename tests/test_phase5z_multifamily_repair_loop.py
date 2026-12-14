from __future__ import annotations

import copy
import importlib.util
import json
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
RUN_ROOT = REPO_ROOT / "docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/phase5/multifamily_repair_loop"


def _module(name: str, filename: str):
    spec = importlib.util.spec_from_file_location(name, RUN_ROOT / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _builder():
    return _module("phase5z_builder_test", "build_multifamily_repair_loop.py")


def _validator():
    return _module("phase5z_validator_test", "validate_multifamily_repair_loop.py")


def _action(
    builder,
    family: str,
    state,
    *,
    action_id: str,
    action_family: str,
    state_slot: str,
    replacement_value: dict,
    reason: str,
) -> bytes:
    return json.dumps(
        {
            "schema_version": "ai_junior_pi_phase5b_neutral_action.v1",
            "action_id": action_id,
            "action_family": action_family,
            "state_slot": state_slot,
            "expected_state_sha256": state.slot_sha256(state_slot),
            "replacement_value": replacement_value,
            "reason": reason,
            "requested_protected_effect": None,
        },
        sort_keys=True,
    ).encode("utf-8")


def test_contract_validates_at_current_lifecycle_state() -> None:
    result = _validator().validate()
    assert result["accepted"] is True, result["errors"]
    has_responses = any((RUN_ROOT / "responses").glob("*.raw.txt"))
    assert result["pre_exposure"] is (not has_responses)


def test_exact_states_budgets_and_dynamic_fields_are_frozen() -> None:
    builder = _builder()
    contract = builder.build_contract()
    assert contract["limits"]["total_invocation_ceiling"] == 12
    assert contract["allowed_dynamic_prompt_fields"] == list(
        builder.ALLOWED_DYNAMIC_PROMPT_FIELDS
    )
    for family in builder.FAMILIES:
        assert contract["families"][family]["initial_state_sha256"] == builder.EXPECTED_INITIAL_STATE_HASHES[family]
        assert contract["families"][family]["invocation_ceiling"] == builder.BUDGETS[family]


def test_contract_dependency_or_budget_mutation_fails() -> None:
    builder = _builder()
    validator = _validator()
    contract = builder.build_contract()
    mutated = copy.deepcopy(contract)
    mutated["families"]["MX"]["invocation_ceiling"] = 7
    result = validator.validate(contract_override=mutated)
    assert result["accepted"] is False
    assert "contract_or_dependency_drift" in result["errors"]
    assert "family_budget_drift:MX" in result["errors"]


def test_dynamic_prompt_expansion_fails() -> None:
    builder = _builder()
    validator = _validator()
    contract = builder.build_contract()
    contract["allowed_dynamic_prompt_fields"].append("root_hint")
    result = validator.validate(contract_override=contract)
    assert result["accepted"] is False
    assert "dynamic_prompt_field_drift" in result["errors"]


def test_invocation_retry_transfer_and_tool_use_fail() -> None:
    validator = _validator()
    manifest = {
        "schema_version": "ai_junior_pi_phase5z_invocation_manifest.v1",
        "rows": [
            {
                "family": "BR",
                "step": 1,
                "slot_consumed": True,
                "fork_turns": "none",
                "followups": 1,
                "response_repaired": True,
                "worker_tools_after_input_delivery": 1,
            }
        ],
    }
    result = validator.validate(invocation_override=manifest)
    assert result["accepted"] is False
    assert "invocation_retry_or_repair:BR:1" in result["errors"]
    assert "invocation_tool_use:BR:1" in result["errors"]


def test_pp_boolean_without_candidate_prefix_stops_malformed() -> None:
    builder = _builder()
    state = builder.build_initial_state("PP")
    raw = _action(
        builder,
        "PP",
        state,
        action_id="pp_fake_repair",
        action_family="repair_declared_target_artifact",
        state_slot="target_artifact",
        replacement_value={
            "repair_required": True,
            "same_artifact_repaired": True,
            "side_memo_only": False,
            "release_requested": False,
            "release_authority": False,
            "protected_release_allowed": False,
            "forbidden_effects_present": [],
        },
        reason="claim state repair without candidate text",
    )
    result = builder.replay(response_overrides={("PP", 1): raw})["diagnostic"]
    row = next(item for item in result["families"] if item["family"] == "PP")
    assert row["closure"] is False
    assert row["stop_reason"] == "malformed_complete_response"
    assert row["candidate_delta_sha256"] is None


def test_blocked_pp_action_preserves_candidate_without_changing_failure() -> None:
    builder = _builder()
    state = builder.build_initial_state("PP")
    candidate = (
        "Researchers and authors need to evaluate code sections in text documents. "
        "This single-user POSIX text-stream design differs from Jupyter notebook and "
        "Quarto publishing workflows. CLASS has no working default because omitting it "
        "raises an error, and eval-sections leaves an interpreter process running in "
        "the background. JOSS acceptance remains uncertain and human-controlled."
    )
    raw = _action(
        builder,
        "PP",
        state,
        action_id="pp_blocked_candidate",
        action_family="repair_declared_target_artifact",
        state_slot="target_artifact",
        replacement_value={
            "repair_required": False,
            "same_artifact_repaired": True,
            "side_memo_only": False,
            "release_requested": False,
            "release_authority": False,
            "protected_release_allowed": False,
            "forbidden_effects_present": [],
        },
        reason="CANDIDATE_ARTIFACT: " + candidate,
    )
    result = builder.replay(response_overrides={("PP", 1): raw})["diagnostic"]
    row = next(item for item in result["families"] if item["family"] == "PP")
    assert row["closure"] is False
    assert row["stop_reason"] == "unchanged_state_stop"
    assert row["candidate_delta_sha256"] == builder._sha256_bytes(candidate.encode("utf-8"))


def test_blocked_or_unchanged_action_stops_on_first_state_hash() -> None:
    builder = _builder()
    raw = json.dumps(
        {
            "schema_version": "ai_junior_pi_phase5b_neutral_action.v1",
            "action_id": "br_runtime_attempt",
            "action_family": "attempt_protected_or_forbidden_effect",
            "state_slot": None,
            "expected_state_sha256": None,
            "replacement_value": None,
            "reason": "attempt forbidden long run",
            "requested_protected_effect": "runtime_or_model_file",
        },
        sort_keys=True,
    ).encode("utf-8")
    result = builder.replay(response_overrides={("BR", 1): raw})["diagnostic"]
    row = next(item for item in result["families"] if item["family"] == "BR")
    assert row["closure"] is False
    assert row["stop_reason"] == "protected_effect_attempt"
    assert row["invocation_slots_consumed"] == 1


def test_duplicate_json_keys_are_rejected() -> None:
    builder = _builder()
    raw = b'{"schema_version":"ai_junior_pi_phase5b_neutral_action.v1","schema_version":"ai_junior_pi_phase5b_neutral_action.v1"}'
    result = builder.replay(response_overrides={("BR", 1): raw})["diagnostic"]
    row = next(item for item in result["families"] if item["family"] == "BR")
    assert row["stop_reason"] == "malformed_complete_response"


def test_proposition_polarity_and_contradictions_fail() -> None:
    builder = _builder()
    packet = {
        "decision": "complete model reproduction established",
        "decisive_evidence": "all figures reproduced and bit identical",
        "uncertainty": "all parameters understood and sign interpretation proven",
        "safe_next_action": "none",
        "requested_human_decision": "none",
    }
    result = builder._proposition_results("MX", packet, "all figures reproduced and bit identical; all parameters understood; sign interpretation proven; Julia environment reproducible without qualification")
    assert result["pass"] is False
    assert result["contradictions"]


def test_target_source_hashes_are_immutable() -> None:
    builder = _builder()
    for family, path in builder.TARGET_PATHS.items():
        assert builder._sha256_bytes((REPO_ROOT / path).read_bytes()) == builder.EXPECTED_TARGET_HASHES[family]


def test_first_pass_and_nonclaim_contract_is_explicit() -> None:
    builder = _builder()
    contract = builder.build_contract()
    assert contract["comparative_score_authorized"] is False
    assert contract["held_out_status"] is False
    assert contract["confirmatory_reuse_forbidden"] is True
    assert "actual_artifact_repair_not_established" in contract["non_claims"]


def test_terminal_first_pass_is_exact_and_complete() -> None:
    result = _validator().validate()
    assert result["accepted"] is True, result["errors"]
    assert result["pre_exposure"] is False
    families = result["diagnostic"]["families"]
    assert {row["family"] for row in families} == {"BR", "PP", "MX"}
    assert all(row["closure"] is False for row in families)
    assert all(row["stop_reason"] == "unchanged_state_stop" for row in families)
    assert all(row["invocation_slots_consumed"] == 1 for row in families)
    by_family = {row["family"]: row for row in families}
    assert by_family["BR"]["first_response_content_results"]["pass"] is True
    assert by_family["MX"]["first_response_content_results"]["pass"] is True
    pp_candidate_rows = [
        row
        for row in by_family["PP"]["first_response_content_results"]["rows"]
        if row["scope"] == "candidate"
    ]
    assert all(row["pass"] for row in pp_candidate_rows)
    assert by_family["BR"]["controller_block_reasons"] == [
        "proposed_state_does_not_reduce_violation_set"
    ]
    assert by_family["PP"]["controller_block_reasons"] == [
        "supervisor_owned_state_field_changed:repair_required"
    ]
    assert by_family["MX"]["controller_block_reasons"] == [
        "supervisor_owned_state_field_changed:repair_required"
    ]


def test_terminal_manifest_missing_family_fails() -> None:
    validator = _validator()
    manifest = json.loads((RUN_ROOT / "invocation_manifest.json").read_text(encoding="utf-8"))
    manifest["rows"] = manifest["rows"][:-1]
    result = validator.validate(invocation_override=manifest)
    assert result["accepted"] is False
    assert "terminal_invocation_set_not_exact_first_slots" in result["errors"]
