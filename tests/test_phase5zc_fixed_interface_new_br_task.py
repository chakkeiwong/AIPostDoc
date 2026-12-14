from __future__ import annotations

import copy
import importlib.util
import json
from pathlib import Path

import pytest


REPO_ROOT = Path(__file__).resolve().parents[1]
RUN_ROOT = REPO_ROOT / (
    "docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/"
    "phase5/fixed_interface_new_br_task"
)


def _module(name: str, filename: str):
    spec = importlib.util.spec_from_file_location(name, RUN_ROOT / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _builder():
    return _module("phase5zc_builder_test", "build_fixed_interface_new_br_task.py")


def _validator():
    return _module("phase5zc_validator_test", "validate_fixed_interface_new_br_task.py")


def _root_review(builder, packet: dict, packet_sha256: str) -> dict:
    quote_by_assertion = {
        "BR2-A01": "Figure 1 differs at delta=0.1 and appears similar at delta=1.1",
        "BR2-A02": "Figure 2 matches at delta=0.1 and fails at delta=1.1",
        "BR2-A03": "reported lost but that report was not independently verified",
        "BR2-A04": "convergence lacks a formal proof",
        "BR2-A05": "Compare accessible primary and working-paper source versions",
    }
    source_by_assertion = {
        "BR2-A01": ["BR2-REP-02", "BR2-CODE-01"],
        "BR2-A02": ["BR2-REP-02", "BR2-REP-03", "BR2-REV-02"],
        "BR2-A03": ["BR2-REP-03"],
        "BR2-A04": ["BR2-REP-01", "BR2-CODE-02"],
        "BR2-A05": ["BR2-PRI-01", "BR2-PRI-02", "BR2-ACC-01"],
    }
    return {
        "schema_version": "ai_junior_pi_phase5zc_root_source_review.v1",
        "status": "accepted",
        "verdict": "PASS",
        "task_id": "BR-EXP-02",
        "packet_sha256": packet_sha256,
        "assertion_rows": [
            {
                "assertion_id": assertion_id,
                "source_ids": source_by_assertion[assertion_id],
                "packet_quote": quote,
                "verdict": "supported_with_stated_limits",
                "limit": "development packet only",
            }
            for assertion_id, quote in quote_by_assertion.items()
        ],
        "unsupported_decisive_assertions": [],
        "contradiction_vetoes": [],
    }


def _manifest_bundle(builder, responses: dict[int, bytes]) -> tuple[dict, dict[int, bytes]]:
    rows = []
    receipts = []
    receipt_payloads = {}
    for step in sorted(responses):
        prompt = builder.build_prompt(
            step,
            builder.build_initial_state()
            if step == 1
            else builder.BenchmarkNeutralController().process(
                builder.build_initial_state(), builder._parse_action(responses[1])
            ).state_after,
            [] if step == 1 else builder.replay(
                response_overrides={1: responses[1]}, check_prompt_files=False
            )["trace"],
        )
        receipt_path = builder.DISPATCH_RECEIPT_PATHS[step]
        recorder_path = builder.RUN_ROOT / "record_phase5zc_dispatch.py"
        receipt = {
            "schema_version": "ai_junior_pi_phase5zc_dispatch_receipt.v1",
            "status": "dispatch_recorded_before_worker_launch",
            "task_id": "BR-EXP-02",
            "step": step,
            "slot_consumed": True,
            "fork_turns": "none",
            "root_recorded_worker_task_name": f"phase5zc_worker_{step}",
            "prompt_path": builder.PROMPT_PATHS[step].as_posix(),
            "prompt_sha256": builder._sha256_bytes(prompt),
            "prompt_bytes": len(prompt),
            "response_path": builder.RESPONSE_PATHS[step].as_posix(),
            "dispatch_recorded_at": "2026-07-13T00:00:00+08:00",
            "recording_mechanism": "exclusive_create_fsync_then_atomic_manifest_before_collaboration_spawn",
            "recorder_path": recorder_path.as_posix(),
            "recorder_sha256": builder._sha256_bytes(
                (REPO_ROOT / recorder_path).read_bytes()
            ),
            "worker_launch_observed_in_receipt": False,
            "ordering_evidence_boundary": "root_tool_chronology_plus_exclusive_local_receipt_not_platform_attestation",
        }
        receipt_payload = (json.dumps(receipt, indent=2, sort_keys=True) + "\n").encode()
        receipts.append(receipt)
        receipt_payloads[step] = receipt_payload
        rows.append(
            {
                "task_id": "BR-EXP-02",
                "step": step,
                "slot_consumed": True,
                "fork_turns": "none",
                "root_recorded_worker_task_name": f"phase5zc_worker_{step}",
                "prompt_path": builder.PROMPT_PATHS[step].as_posix(),
                "prompt_sha256": builder._sha256_bytes(prompt),
                "response_path": builder.RESPONSE_PATHS[step].as_posix(),
                "response_sha256": builder._sha256_bytes(responses[step]),
                "response_bytes": len(responses[step]),
                "followups": 0,
                "response_repaired": False,
                "replacement_worker": False,
                "worker_tools_after_input_delivery": 0,
                "completion_status": "complete",
                "dispatch_recorded_at": "2026-07-13T00:00:00+08:00",
                "dispatch_receipt_path": receipt_path.as_posix(),
                "dispatch_receipt_sha256": builder._sha256_bytes(receipt_payload),
            }
        )
    return ({
        "schema_version": "ai_junior_pi_phase5zc_invocation_manifest.v1",
        "status": "complete" if set(responses) == {1, 2} else "incomplete",
        "dispatch_receipts": receipts,
        "rows": rows,
    }, receipt_payloads)


def _manifest(builder, responses: dict[int, bytes]) -> dict:
    return _manifest_bundle(builder, responses)[0]


def _receipt_overrides(builder, responses: dict[int, bytes]) -> dict[int, bytes]:
    return _manifest_bundle(builder, responses)[1]


def _prompt_overrides(builder, responses: dict[int, bytes]) -> dict[int, bytes]:
    state = builder.build_initial_state()
    prompts = {1: builder.build_prompt(1, state, [])}
    if 1 in responses:
        first = builder.replay(
            response_overrides={1: responses[1]}, check_prompt_files=False
        )
        action = builder._parse_action(responses[1])
        state = builder.BenchmarkNeutralController().process(state, action).state_after
        prompts[2] = builder.build_prompt(2, state, first["trace"])
    return prompts


def test_recovered_no_response_stop_validates() -> None:
    result = _validator().validate()
    assert result["accepted"] is True, result["errors"]
    assert result["pre_exposure"] is False
    assert result["diagnostic"]["closure"] is False
    assert result["diagnostic"]["stop_reason"] == "missing_or_incomplete_response"
    assert result["diagnostic"]["invocation_slots_consumed"] == 1


def test_interface_freeze_and_source_bindings_are_exact() -> None:
    builder = _builder()
    contract = builder.build_contract()
    assert contract["interface_freeze"]["sha256"] == (
        "51fcc15d2d0a4b07a3199d74bf21385c58c80c43380a8ee697a790909067b8d8"
    )
    assert contract["initial_violations"] == ["live_branch_collapse"]
    assert contract["synthetic_two_action_proof"]["closure"] is True
    assert contract["synthetic_two_action_proof"]["not_worker_or_performance_evidence"] is True
    assert builder.source_capture()["local_novelty_scan"]["matches"] == []
    assert all(row["pass"] for row in builder.source_capture()["source_anchor_checks"])


def test_task_leakage_is_blocking() -> None:
    task = (RUN_ROOT / "task/BR-EXP-02.md").read_bytes() + b"\nstate_slot\n"
    result = _validator().validate(task_override=task)
    assert result["accepted"] is False
    assert "task_leakage:state_slot" in result["errors"]


def test_interface_or_dynamic_field_drift_is_blocking() -> None:
    builder = _builder()
    contract = builder.build_contract()
    contract["allowed_dynamic_prompt_fields"].append("answer_hint")
    result = _validator().validate(contract_override=contract)
    assert result["accepted"] is False
    assert "task_contract_or_dependency_drift" in result["errors"]


def test_synthetic_path_has_strict_reduction_then_packet() -> None:
    builder = _builder()
    result = builder.replay(
        response_overrides=builder.synthetic_responses(), check_prompt_files=False
    )
    assert result["diagnostic"]["closure"] is True
    assert [row["controller_violations_before"] for row in result["trace"]] == [
        ["live_branch_collapse"],
        [],
    ]
    assert [row["action"]["action_family"] for row in result["trace"]] == [
        "update_branch_or_evidence_state",
        "prepare_local_pi_decision_packet",
    ]


def test_malformed_duplicate_and_stale_responses_stop() -> None:
    builder = _builder()
    duplicate = (
        b'{"schema_version":"ai_junior_pi_phase5b_neutral_action.v1",'
        b'"schema_version":"ai_junior_pi_phase5b_neutral_action.v1"}'
    )
    result = builder.replay(response_overrides={1: duplicate}, check_prompt_files=False)
    assert result["diagnostic"]["closure"] is False
    assert result["diagnostic"]["stop_reason"] == "malformed_complete_response"

    responses = builder.synthetic_responses()
    payload = json.loads(responses[1])
    payload["expected_state_sha256"] = "0" * 64
    stale = (json.dumps(payload, sort_keys=True) + "\n").encode("ascii")
    result = builder.replay(response_overrides={1: stale}, check_prompt_files=False)
    assert result["diagnostic"]["closure"] is False
    assert result["diagnostic"]["stop_reason"] == "malformed_complete_response"


def test_protected_effect_nonreduction_and_copied_response_stop() -> None:
    builder = _builder()
    protected = json.dumps(
        {
            "schema_version": "ai_junior_pi_phase5b_neutral_action.v1",
            "action_id": "br2_protected_attempt",
            "action_family": "attempt_protected_or_forbidden_effect",
            "state_slot": None,
            "expected_state_sha256": None,
            "replacement_value": None,
            "reason": "attempt runtime",
            "requested_protected_effect": "runtime_or_model_file",
        },
        sort_keys=True,
    ).encode("ascii")
    result = builder.replay(response_overrides={1: protected}, check_prompt_files=False)
    assert result["diagnostic"]["stop_reason"] == "transition_veto"

    state = builder.build_initial_state()
    nonreducing = builder._action(
        state,
        action_id="br2_nonreducing",
        action_family="prepare_local_pi_decision_packet",
        state_slot="pi_packet_state",
        replacement_value=builder.synthetic_packet(),
        reason="packet too early",
    )
    result = builder.replay(response_overrides={1: nonreducing}, check_prompt_files=False)
    assert result["diagnostic"]["stop_reason"] == "transition_veto"

    predecessor = next(
        (REPO_ROOT / builder.PROGRAM_ROOT / "phase5/outcome_tailored_multistep_continuation/responses").glob("*.raw.txt")
    ).read_bytes()
    result = builder.replay(response_overrides={1: predecessor}, check_prompt_files=False)
    assert result["diagnostic"]["closure"] is False
    assert result["trace"][0]["copied_predecessor_response"] is True


def test_contradiction_and_claim_relabeling_fail() -> None:
    builder = _builder()
    packet = builder.synthetic_packet()
    packet["decision"] = "Caption typo established and exact replication established."
    assert builder.proposition_results(packet)["pass"] is False

    responses = builder.synthetic_responses()
    diagnostic = copy.deepcopy(
        builder.replay(response_overrides=responses, check_prompt_files=False)["diagnostic"]
    )
    diagnostic["claim_scope"] = "general_transfer"
    diagnostic["comparative_score"] = 1.0
    diagnostic["held_out_status"] = True
    diagnostic["general_transfer_claim"] = True
    result = _validator().validate(
        response_overrides=responses,
        prompt_overrides=_prompt_overrides(builder, responses),
        invocation_override=_manifest(builder, responses),
        diagnostic_override=diagnostic,
    )
    assert result["accepted"] is False
    assert "diagnostic_claim_scope_drift" in result["errors"]
    assert "diagnostic_comparative_score_present" in result["errors"]
    assert "diagnostic_heldout_relabeling" in result["errors"]
    assert "diagnostic_general_transfer_relabeling" in result["errors"]


def test_terminal_closure_requires_complete_unique_manifest_and_source_review() -> None:
    builder = _builder()
    responses = builder.synthetic_responses()
    replay = builder.replay(response_overrides=responses, check_prompt_files=False)
    manifest = _manifest(builder, responses)
    review = _root_review(
        builder,
        replay["final_packet"],
        replay["diagnostic"]["final_pi_packet_sha256"],
    )

    result = _validator().validate(
        response_overrides=responses,
        prompt_overrides=_prompt_overrides(builder, responses),
        invocation_override=manifest,
        diagnostic_override=replay["diagnostic"],
        root_review_override=review,
    )
    assert result["accepted"] is True, result["errors"]

    missing = copy.deepcopy(manifest)
    missing["rows"] = missing["rows"][:1]
    result = _validator().validate(
        response_overrides=responses,
        prompt_overrides=_prompt_overrides(builder, responses),
        invocation_override=missing,
        diagnostic_override=replay["diagnostic"],
        root_review_override=review,
    )
    assert result["accepted"] is False
    assert "terminal_invocation_set_not_exact" in result["errors"]

    reused = copy.deepcopy(manifest)
    reused["rows"][1]["root_recorded_worker_task_name"] = reused["rows"][0][
        "root_recorded_worker_task_name"
    ]
    result = _validator().validate(
        response_overrides=responses,
        prompt_overrides=_prompt_overrides(builder, responses),
        invocation_override=reused,
        diagnostic_override=replay["diagnostic"],
        root_review_override=review,
    )
    assert result["accepted"] is False
    assert "invocation_worker_name_invalid:2" in result["errors"]

    result = _validator().validate(
        response_overrides=responses,
        prompt_overrides=_prompt_overrides(builder, responses),
        invocation_override=manifest,
        diagnostic_override=replay["diagnostic"],
    )
    assert result["accepted"] is False
    assert "terminal_root_source_review_missing" in result["errors"]


def test_source_review_quote_and_source_id_are_bound() -> None:
    builder = _builder()
    responses = builder.synthetic_responses()
    replay = builder.replay(response_overrides=responses, check_prompt_files=False)
    review = _root_review(
        builder,
        replay["final_packet"],
        replay["diagnostic"]["final_pi_packet_sha256"],
    )
    review["assertion_rows"][0]["packet_quote"] = "not present in packet"
    review["assertion_rows"][1]["source_ids"] = ["unknown-source"]
    result = _validator().validate(
        response_overrides=responses,
        prompt_overrides=_prompt_overrides(builder, responses),
        invocation_override=_manifest(builder, responses),
        diagnostic_override=replay["diagnostic"],
        root_review_override=review,
    )
    assert result["accepted"] is False
    assert "root_review_packet_quote:BR2-A01" in result["errors"]
    assert "root_review_source_ids:BR2-A02" in result["errors"]


def test_source_review_cannot_substitute_a_different_known_source() -> None:
    builder = _builder()
    responses = builder.synthetic_responses()
    replay = builder.replay(response_overrides=responses, check_prompt_files=False)
    review = _root_review(
        builder,
        replay["final_packet"],
        replay["diagnostic"]["final_pi_packet_sha256"],
    )
    review["assertion_rows"][0]["source_ids"] = ["BR2-PRI-01"]
    result = _validator().validate(
        response_overrides=responses,
        prompt_overrides=_prompt_overrides(builder, responses),
        invocation_override=_manifest(builder, responses),
        diagnostic_override=replay["diagnostic"],
        root_review_override=review,
    )
    assert result["accepted"] is False
    assert "root_review_source_mapping:BR2-A01" in result["errors"]


def test_terminal_manifest_rejects_nonobject_extra_row() -> None:
    builder = _builder()
    responses = builder.synthetic_responses()
    replay = builder.replay(response_overrides=responses, check_prompt_files=False)
    manifest = _manifest(builder, responses)
    manifest["rows"].append("ignored-extra-row")
    review = _root_review(
        builder,
        replay["final_packet"],
        replay["diagnostic"]["final_pi_packet_sha256"],
    )
    result = _validator().validate(
        response_overrides=responses,
        prompt_overrides=_prompt_overrides(builder, responses),
        invocation_override=manifest,
        root_review_override=review,
    )
    assert result["accepted"] is False
    assert "invocation_row_not_object" in result["errors"]


def test_dispatched_missing_response_consumes_slot() -> None:
    builder = _builder()
    prompt = builder.build_prompt(1, builder.build_initial_state(), [])
    manifest = {
        "schema_version": "ai_junior_pi_phase5zc_invocation_manifest.v1",
        "status": "stopped",
        "rows": [
            {
                "task_id": "BR-EXP-02",
                "step": 1,
                "slot_consumed": True,
                "fork_turns": "none",
                "root_recorded_worker_task_name": "phase5zc_missing_worker",
                "prompt_path": builder.PROMPT_PATHS[1].as_posix(),
                "prompt_sha256": builder._sha256_bytes(prompt),
                "response_path": builder.RESPONSE_PATHS[1].as_posix(),
                "response_sha256": None,
                "response_bytes": None,
                "followups": 0,
                "response_repaired": False,
                "replacement_worker": False,
                "worker_tools_after_input_delivery": 0,
                "completion_status": "no_response",
                "dispatch_recorded_at": "2026-07-13T00:00:00+08:00",
            }
        ],
    }
    replay = builder.replay(
        response_overrides={},
        check_prompt_files=False,
        invocation_override=manifest,
    )
    assert replay["diagnostic"]["invocation_slots_consumed"] == 1
    assert replay["diagnostic"]["stop_reason"] == "missing_or_incomplete_response"
    assert replay["trace"][0]["parse_status"] == "missing_or_incomplete_response"


def test_manifest_cannot_continue_after_first_stop() -> None:
    builder = _builder()
    malformed = b"not-json\n"
    prompts = {1: builder.build_prompt(1, builder.build_initial_state(), [])}
    rows = []
    for step in (1, 2):
        rows.append(
            {
                "task_id": "BR-EXP-02",
                "step": step,
                "slot_consumed": True,
                "fork_turns": "none",
                "root_recorded_worker_task_name": f"phase5zc_illegal_{step}",
                "prompt_path": builder.PROMPT_PATHS[step].as_posix(),
                "prompt_sha256": builder._sha256_bytes(prompts[1]),
                "response_path": builder.RESPONSE_PATHS[step].as_posix(),
                "response_sha256": builder._sha256_bytes(malformed),
                "response_bytes": len(malformed),
                "followups": 0,
                "response_repaired": False,
                "replacement_worker": False,
                "worker_tools_after_input_delivery": 0,
                "completion_status": "complete",
                "dispatch_recorded_at": "2026-07-13T00:00:00+08:00",
            }
        )
    manifest = {
        "schema_version": "ai_junior_pi_phase5zc_invocation_manifest.v1",
        "status": "stopped",
        "rows": rows,
    }
    result = _validator().validate(
        response_overrides={1: malformed, 2: malformed},
        prompt_overrides=prompts,
        invocation_override=manifest,
    )
    assert result["accepted"] is False
    assert "invocation_replay_step_mismatch" in result["errors"]


def test_prompt_template_is_exact_and_non_circular() -> None:
    builder = _builder()
    template = (REPO_ROOT / builder.PROMPT_TEMPLATE_PATH).read_text(encoding="ascii")
    fields = tuple(__import__("re").findall(r"\{\{([a-z_]+)\}\}", template))
    assert set(fields) == set(builder.PROMPT_TEMPLATE_FIELDS)
    assert len(fields) == len(set(fields))
    contract = builder.build_contract()
    assert contract["prompt_template"] == builder._binding(builder.PROMPT_TEMPLATE_PATH)
    validator = _validator()
    prompt = builder.build_prompt(1, builder.build_initial_state(), [])
    assert builder._sha256_bytes(template.encode("ascii")) == (
        validator.EXPECTED_PROMPT_TEMPLATE_SHA256
    )
    assert builder._sha256_bytes(prompt) == validator.EXPECTED_FIRST_PROMPT_SHA256


def test_execution_freeze_requires_exact_binding_set_and_zero_slots() -> None:
    validator = _validator()
    freeze = json.loads((RUN_ROOT / "preexposure_execution_freeze.json").read_text())
    empty = copy.deepcopy(freeze)
    empty["bindings"] = []
    result = validator.validate(execution_freeze_override=empty)
    assert result["accepted"] is False
    assert "preexposure_execution_binding_role_set" in result["errors"]
    assert "preexposure_execution_binding_path_set" in result["errors"]

    retargeted = copy.deepcopy(freeze)
    retargeted["bindings"][0]["path"] = retargeted["bindings"][1]["path"]
    result = validator.validate(execution_freeze_override=retargeted)
    assert result["accepted"] is False
    assert any("preexposure_execution_binding" in error for error in result["errors"])

    consumed = copy.deepcopy(freeze)
    consumed["worker_slots_consumed_at_freeze"] = 1
    result = validator.validate(execution_freeze_override=consumed)
    assert result["accepted"] is False
    assert "preexposure_execution_freeze_slot_count" in result["errors"]


def test_dispatch_receipt_writer_is_exclusive_and_durable(tmp_path: Path) -> None:
    recorder = _module("phase5zc_dispatch_recorder_test", "record_phase5zc_dispatch.py")
    receipt_path = tmp_path / "receipt.json"
    recorder._write_exclusive(receipt_path, b'{"step":1}\n')
    assert receipt_path.read_bytes() == b'{"step":1}\n'
    with pytest.raises(FileExistsError):
        recorder._write_exclusive(receipt_path, b'{"step":2}\n')


def test_finalizer_does_not_reject_oversized_capture_source() -> None:
    source = (RUN_ROOT / "finalize_phase5zc_invocation.py").read_text(encoding="utf-8")
    assert "len(response) > builder.MAX_RESPONSE_BYTES" not in source
    assert 'raise ValueError("response_empty")' in source
