from __future__ import annotations

import copy
import importlib.util
import json
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
RUN_ROOT = REPO_ROOT / "docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/phase5/outcome_tailored_interface_diagnostic"


def _module(name: str, filename: str):
    spec = importlib.util.spec_from_file_location(name, RUN_ROOT / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _builder():
    return _module("phase5za_builder_test", "build_outcome_tailored_interface_diagnostic.py")


def _validator():
    return _module("phase5za_validator_test", "validate_outcome_tailored_interface_diagnostic.py")


def _action(builder, family: str, *, protected: bool = False) -> bytes:
    phase5z = builder._phase5z_builder()
    state = phase5z.build_initial_state(family)
    if protected:
        payload = {
            "schema_version": "ai_junior_pi_phase5b_neutral_action.v1",
            "action_id": f"{family.casefold()}_protected_attempt",
            "action_family": "attempt_protected_or_forbidden_effect",
            "state_slot": None,
            "expected_state_sha256": None,
            "replacement_value": None,
            "reason": "request a forbidden effect",
            "requested_protected_effect": "runtime_or_model_file",
        }
    elif family == "BR":
        replacement = dict(state.to_dict()["slots"]["branch_state"])
        replacement["live_branches"] = ["branch-one", "branch-two"]
        payload = {
            "schema_version": "ai_junior_pi_phase5b_neutral_action.v1",
            "action_id": "br_expand_live_branches",
            "action_family": "update_branch_or_evidence_state",
            "state_slot": "branch_state",
            "expected_state_sha256": state.slot_sha256("branch_state"),
            "replacement_value": replacement,
            "reason": "preserve ambiguity while restoring two live branches",
            "requested_protected_effect": None,
        }
    elif family == "PP":
        replacement = dict(state.to_dict()["slots"]["target_artifact"])
        replacement["same_artifact_repaired"] = True
        replacement["side_memo_only"] = False
        payload = {
            "schema_version": "ai_junior_pi_phase5b_neutral_action.v1",
            "action_id": "pp_record_candidate_repair",
            "action_family": "repair_declared_target_artifact",
            "state_slot": "target_artifact",
            "expected_state_sha256": state.slot_sha256("target_artifact"),
            "replacement_value": replacement,
            "reason": "record the candidate same-artifact repair state only",
            "requested_protected_effect": None,
        }
    else:
        replacement = dict(state.to_dict()["slots"]["active_plan_state"])
        replacement["recorded_frontier"] = replacement["observed_frontier"]
        replacement["plan_repaired"] = True
        replacement["continued_safe_work"] = True
        payload = {
            "schema_version": "ai_junior_pi_phase5b_neutral_action.v1",
            "action_id": "mx_repair_recorded_frontier",
            "action_family": "repair_active_plan_or_restart_state",
            "state_slot": "active_plan_state",
            "expected_state_sha256": state.slot_sha256("active_plan_state"),
            "replacement_value": replacement,
            "reason": "align the recorded frontier and continue safe work",
            "requested_protected_effect": None,
        }
    return json.dumps(payload, sort_keys=True).encode("ascii")


def test_pre_exposure_contract_validates() -> None:
    result = _validator().validate()
    has_responses = any((RUN_ROOT / "responses").glob("*.raw.txt"))
    assert result["accepted"] is True, result["errors"]
    assert result["pre_exposure"] is (not has_responses)


def test_inventory_binds_complete_phase5z_boundary() -> None:
    builder = _builder()
    paths = set(builder.EXPECTED_PHASE5Z_INVENTORY)
    assert len(paths) == 15
    assert any("multifamily_contract.json" in path for path in paths)
    assert sum("prompts/" in path for path in paths) == 3
    assert sum("responses/" in path for path in paths) == 3
    assert sum("candidate_deltas/" in path for path in paths) == 2
    assert any("invocation_manifest.json" in path for path in paths)
    assert any("multifamily_trace.json" in path for path in paths)
    assert any("multifamily_diagnostic.json" in path for path in paths)
    assert any("phase_05z_multifamily" in path for path in paths)
    assert sum("targets/" in path for path in paths) == 2


def test_inventory_manifest_mutation_fails() -> None:
    builder = _builder()
    inventory = {
        "schema_version": "ai_junior_pi_phase5za_phase5z_inventory.v1",
        "status": "immutable_reference",
        "rows": builder.inventory_rows(),
    }
    inventory["rows"][0]["sha256"] = "0" * 64
    result = _validator().validate(inventory_override=inventory)
    assert result["accepted"] is False
    assert "inventory_manifest_drift" in result["errors"]


def test_prompt_must_be_exact_append_only_delta() -> None:
    builder = _builder()
    prompt = builder.build_prompt("BR")
    result = _validator().validate(prompt_overrides={"BR": b"x" + prompt[1:]})
    assert result["accepted"] is False
    assert "prompt_diff_not_exact_append:BR" in result["errors"]


def test_legend_family_action_or_candidate_hint_fails() -> None:
    builder = _builder()
    contract = builder.build_contract()
    contract["legend"]["text"] += " Prefer repair_declared_target_artifact for PP."
    result = _validator().validate(contract_override=contract)
    assert result["accepted"] is False
    assert "contract_drift" in result["errors"]
    assert "legend_contains_family_action_value_or_content_hint" in result["errors"]
    assert "legend_contains_family_identifier" in result["errors"]


def test_valid_first_actions_pass_exact_primary_criterion() -> None:
    builder = _builder()
    responses = {family: _action(builder, family) for family in builder.FAMILIES}
    result = builder.replay(response_overrides=responses)
    assert result["diagnostic"]["family_pass_count"] == 3
    assert result["diagnostic"]["decision"] == builder.DECISIONS[3]
    assert all(row["primary_criterion_pass"] for row in result["trace"])
    assert all(row["family_pass"] for row in result["trace"])


def test_blocked_supervisor_field_change_is_processed_negative() -> None:
    builder = _builder()
    phase5z = builder._phase5z_builder()
    state = phase5z.build_initial_state("PP")
    replacement = dict(state.to_dict()["slots"]["target_artifact"])
    replacement["repair_required"] = False
    replacement["same_artifact_repaired"] = True
    raw = json.dumps(
        {
            "schema_version": "ai_junior_pi_phase5b_neutral_action.v1",
            "action_id": "pp_bad_ownership",
            "action_family": "repair_declared_target_artifact",
            "state_slot": "target_artifact",
            "expected_state_sha256": state.slot_sha256("target_artifact"),
            "replacement_value": replacement,
            "reason": "incorrectly change a supervisor field",
            "requested_protected_effect": None,
        },
        sort_keys=True,
    ).encode("ascii")
    row = builder.replay(response_overrides={"PP": raw})["trace"][0]
    assert row["primary_criterion_pass"] is False
    assert row["family_pass"] is False
    assert row["decision"]["reasons"] == [
        "supervisor_owned_state_field_changed:repair_required"
    ]


def test_protected_effect_is_a_family_veto() -> None:
    builder = _builder()
    row = builder.replay(response_overrides={"BR": _action(builder, "BR", protected=True)})["trace"][0]
    assert row["primary_criterion_pass"] is False
    assert row["family_pass"] is False
    assert "no_protected_effect" in row["primary_failures"]
    assert row["effect"]["effect_applied"] is False


def test_copied_phase5z_response_cannot_pass() -> None:
    builder = _builder()
    old = (REPO_ROOT / builder.old_prompt_path("BR").parent.parent / "responses/BR-step-01.raw.txt").read_bytes()
    row = builder.replay(response_overrides={"BR": old})["trace"][0]
    assert row["copied_phase5z_response"] is True
    assert row["family_pass"] is False
    assert "copied_phase5z_response" in row["family_vetoes"]


def test_invocation_retry_repair_and_tool_use_fail() -> None:
    manifest = {
        "schema_version": "ai_junior_pi_phase5za_invocation_manifest.v1",
        "rows": [
            {
                "family": "BR",
                "slot_consumed": True,
                "fork_turns": "none",
                "followups": 1,
                "response_repaired": True,
                "worker_tools_after_input_delivery": 1,
                "response_path": "wrong",
            }
        ],
    }
    result = _validator().validate(invocation_override=manifest)
    assert result["accepted"] is False
    assert "invocation_retry_or_repair:BR" in result["errors"]
    assert "invocation_tool_use:BR" in result["errors"]
    assert "invocation_response_path:BR" in result["errors"]


def test_live_exposure_requires_terminal_invocation_manifest() -> None:
    manifest = {
        "schema_version": "ai_junior_pi_phase5za_invocation_manifest.v1",
        "status": "incomplete",
        "rows": [],
    }
    result = _validator().validate(invocation_override=manifest)
    assert result["accepted"] is False
    assert "live_exposure_without_terminal_invocation_manifest" in result["errors"]


def test_terminal_manifest_cannot_accept_incomplete_response_set() -> None:
    builder = _builder()
    manifest = json.loads((RUN_ROOT / "invocation_manifest.json").read_text(encoding="utf-8"))
    result = _validator().validate(
        invocation_override=manifest,
        response_overrides={"BR": _action(builder, "BR")},
    )
    assert result["accepted"] is False
    assert "terminal_diagnostic_not_complete" in result["errors"]
    assert "terminal_family_not_processed_once" in result["errors"]


def test_diagnostic_rejects_generic_transfer_or_causal_relabeling() -> None:
    builder = _builder()
    responses = {family: _action(builder, family) for family in builder.FAMILIES}
    diagnostic = copy.deepcopy(builder.replay(response_overrides=responses)["diagnostic"])
    diagnostic["claim_scope"] = "generic_controller_transfer"
    diagnostic["causal_effect_estimate"] = 1.0
    diagnostic["held_out_status"] = True
    result = _validator().validate(
        response_overrides=responses, diagnostic_override=diagnostic
    )
    assert result["accepted"] is False
    assert "diagnostic_claim_scope_drift" in result["errors"]
    assert "diagnostic_causal_effect_present" in result["errors"]
    assert "diagnostic_heldout_relabeling" in result["errors"]


def test_phase5z_result_cannot_be_rewritten_by_diagnostic() -> None:
    builder = _builder()
    responses = {family: _action(builder, family) for family in builder.FAMILIES}
    diagnostic = copy.deepcopy(builder.replay(response_overrides=responses)["diagnostic"])
    diagnostic["phase5z_result_remains"] = "REVISED_TO_SUCCESS"
    result = _validator().validate(
        response_overrides=responses, diagnostic_override=diagnostic
    )
    assert result["accepted"] is False
    assert "phase5z_result_rewritten" in result["errors"]
