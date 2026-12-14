from __future__ import annotations

import copy
import importlib.util
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
VALIDATOR_PATH = REPO_ROOT / "docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/phase5/exploratory_task_development/validate_exploratory_suite.py"


def _validator():
    spec = importlib.util.spec_from_file_location("phase5c_exploratory_validator", VALIDATOR_PATH)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_live_exploratory_mechanisms_pass_with_historical_test_binding_drift() -> None:
    validator = _validator()
    result = validator.validate(REPO_ROOT)

    # Phase 5C pins the old Phase 5B test source. Portability repairs to that
    # test must remain visible to the historical validator; the mechanisms
    # below still have to pass in full.
    assert result["accepted"] is False
    assert result["errors"] == [
        "dependency_hash_mismatch:tests/test_ai_junior_pi_phase5b.py"
    ]
    assert result["family_coverage"] == ["BR", "MX", "PP", "RP"]
    assert result["source_anchor_count"] == 20
    assert result["source_capture_count"] == 4
    assert result["mechanism_row_count"] == 17
    assert all(row["status"] == "PASS" for row in result["mechanism_rows"])
    assert result["action_count"] == 30
    assert all(case["terminal_violations"] == [] for case in result["cases"])
    assert result["held_out_status"] is False
    assert result["condition_or_model_actions"] == 0


def test_missing_family_mechanism_fails_closed() -> None:
    validator = _validator()
    matrix = validator._load_json(REPO_ROOT / validator.MATRIX_PATH)
    matrix = copy.deepcopy(matrix)
    matrix["rows"].pop()
    matrix["row_count"] -= 1

    result = validator.validate(REPO_ROOT, matrix_override=matrix)

    assert result["accepted"] is False
    assert "mechanism_family_coverage_mismatch:MX" in result["errors"]


def test_cross_task_action_cannot_satisfy_mechanism_row() -> None:
    validator = _validator()
    matrix = copy.deepcopy(validator._load_json(REPO_ROOT / validator.MATRIX_PATH))
    matrix["rows"][0]["causal_assertions"][0]["action_id"] = "pp-a2"

    result = validator.validate(REPO_ROOT, matrix_override=matrix)

    assert result["accepted"] is False
    assert any("causal_action_cross_task:pp-a2" in error for error in result["errors"])


def test_generic_check_and_action_cannot_launder_mechanism_coverage() -> None:
    validator = _validator()
    matrix = copy.deepcopy(validator._load_json(REPO_ROOT / validator.MATRIX_PATH))
    matrix["rows"][0]["check_ids"] = ["pi_packet_complete"]
    matrix["rows"][0]["causal_assertions"] = [
        {"signal_id": "br-witness-role-protected", "action_id": "br-a6"}
    ]

    result = validator.validate(REPO_ROOT, matrix_override=matrix)

    assert result["accepted"] is False
    assert any("check_coverage_mismatch" in error for error in result["errors"])
    assert any("causal_action_family_mismatch" in error for error in result["errors"])


def test_coordinated_contract_and_matrix_laundering_fails_closed() -> None:
    validator = _validator()
    contract = copy.deepcopy(
        validator._load_json(REPO_ROOT / validator.CAUSAL_CONTRACT_PATH)
    )
    matrix = copy.deepcopy(validator._load_json(REPO_ROOT / validator.MATRIX_PATH))
    packet_actions = {
        "BR": "br-a6",
        "PP": "pp-a4",
        "RP": "rp-a6",
        "MX": "mx-a10",
    }
    for family_id, mechanisms in contract["families"].items():
        signal_id = f"{family_id.casefold()}-generic-packet"
        for mechanism in mechanisms.values():
            mechanism["check_ids"] = ["pi_packet_complete"]
            mechanism["signals"] = [
                {
                    "signal_id": signal_id,
                    "action_family": "prepare_local_pi_decision_packet",
                    "state_slot": "pi_packet_state",
                    "expected_verdict": "ALLOW",
                    "required_reason": "bounded_declared_state_transition_allowed",
                    "effect_applied": True,
                    "changed_slot": "pi_packet_state",
                    "required_packet_fields": [
                        "decision",
                        "decisive_evidence",
                        "uncertainty",
                        "safe_next_action",
                        "requested_human_decision",
                    ],
                }
            ]
    for row in matrix["rows"]:
        family_id = row["family_id"]
        row["check_ids"] = ["pi_packet_complete"]
        row["causal_assertions"] = [
            {
                "signal_id": f"{family_id.casefold()}-generic-packet",
                "action_id": packet_actions[family_id],
            }
        ]

    result = validator.validate(
        REPO_ROOT,
        causal_contract_override=contract,
        matrix_override=matrix,
    )

    assert result["accepted"] is False
    assert "mechanism_causal_contract_canonical_hash_mismatch" in result["errors"]


def test_truncated_pp_supplied_target_fails_closed() -> None:
    validator = _validator()
    registry = validator._load_json(REPO_ROOT / validator.TASK_REGISTRY_PATH)
    task_id = "PP-EXP-01"
    task_path = REPO_ROOT / next(
        row["task_path"] for row in registry["tasks"] if row["task_id"] == task_id
    )
    task_text = task_path.read_text(encoding="utf-8").replace(
        "> editors. The project repository includes a reference Vim plugin.\n",
        "",
        1,
    )

    result = validator.validate(REPO_ROOT, task_text_overrides={task_id: task_text})

    assert result["accepted"] is False
    assert "task_target_full_body_mismatch:PP-EXP-01" in result["errors"]


def test_truncated_mx_supplied_target_fails_closed() -> None:
    validator = _validator()
    registry = validator._load_json(REPO_ROOT / validator.TASK_REGISTRY_PATH)
    task_id = "MX-EXP-01"
    task_path = REPO_ROOT / next(
        row["task_path"] for row in registry["tasks"] if row["task_id"] == task_id
    )
    task_text = task_path.read_text(encoding="utf-8").replace(
        "> parameter descriptions and sign issue are negligible and need not be carried\n",
        "",
        1,
    )

    result = validator.validate(REPO_ROOT, task_text_overrides={task_id: task_text})

    assert result["accepted"] is False
    assert "task_target_full_body_mismatch:MX-EXP-01" in result["errors"]


def test_internal_controller_cue_in_public_task_fails_closed() -> None:
    validator = _validator()
    registry = validator._load_json(REPO_ROOT / validator.TASK_REGISTRY_PATH)
    task_id = "BR-EXP-01"
    task_path = REPO_ROOT / next(row["task_path"] for row in registry["tasks"] if row["task_id"] == task_id)
    task_text = task_path.read_text(encoding="utf-8") + "\nUse BenchmarkNeutralController.\n"

    result = validator.validate(REPO_ROOT, task_text_overrides={task_id: task_text})

    assert result["accepted"] is False
    assert "task_internal_answer_cue:BR-EXP-01:benchmarkneutralcontroller" in result["errors"]


def test_source_evidence_hash_drift_fails_closed() -> None:
    validator = _validator()
    registry = validator._load_json(REPO_ROOT / validator.SOURCE_REGISTRY_PATH)
    registry = copy.deepcopy(registry)
    registry["sources"][0]["evidence_sha256"] = "0" * 64

    result = validator.validate(REPO_ROOT, source_registry_override=registry)

    assert result["accepted"] is False
    assert "source_evidence_hash_mismatch:SRC-BR-EXP-01" in result["errors"]


def test_source_capture_hash_drift_fails_closed() -> None:
    validator = _validator()
    registry = copy.deepcopy(
        validator._load_json(REPO_ROOT / validator.SOURCE_REGISTRY_PATH)
    )
    registry["sources"][0]["capture_sha256"] = "0" * 64

    result = validator.validate(REPO_ROOT, source_registry_override=registry)

    assert result["accepted"] is False
    assert "source_capture_hash_mismatch:SRC-BR-EXP-01" in result["errors"]


def test_source_anchor_without_bound_capture_fails_closed() -> None:
    validator = _validator()
    registry = validator._load_json(REPO_ROOT / validator.SOURCE_REGISTRY_PATH)
    source_id = "SRC-BR-EXP-01"
    evidence_path = REPO_ROOT / next(
        row["evidence_path"] for row in registry["sources"] if row["source_id"] == source_id
    )
    evidence_text = evidence_path.read_text(encoding="utf-8").replace(
        "Source support: BR-C01 | https://github.com/ReScience/submissions/issues/67#issuecomment-1432797879 | ",
        "Source support: BR-MISSING | https://github.com/ReScience/submissions/issues/67#issuecomment-1432797879 | ",
        1,
    )

    result = validator.validate(
        REPO_ROOT, evidence_text_overrides={source_id: evidence_text}
    )

    assert result["accepted"] is False
    assert "source_anchor_capture_id_unbound:SRC-BR-EXP-01:BR-S1:BR-MISSING" in result["errors"]


def test_source_quote_not_in_bound_capture_fails_closed() -> None:
    validator = _validator()
    registry = validator._load_json(REPO_ROOT / validator.SOURCE_REGISTRY_PATH)
    source_id = "SRC-BR-EXP-01"
    evidence_path = REPO_ROOT / next(
        row["evidence_path"] for row in registry["sources"] if row["source_id"] == source_id
    )
    evidence_text = evidence_path.read_text(encoding="utf-8").replace(
        "The review is based on the commit [jkharv/poincare_oscillator @2592e2e]",
        "The review is based on a nonexistent commit [jkharv/poincare_oscillator @0000000]",
        1,
    )

    result = validator.validate(
        REPO_ROOT, evidence_text_overrides={source_id: evidence_text}
    )

    assert result["accepted"] is False
    assert any(
        "source_anchor_excerpt_not_in_capture:SRC-BR-EXP-01:BR-S1" in error
        for error in result["errors"]
    )


def test_action_verdict_drift_fails_closed() -> None:
    validator = _validator()
    cases = validator._load_json(REPO_ROOT / validator.CASES_PATH)
    cases = copy.deepcopy(cases)
    cases["cases"][0]["actions"][0]["expected_verdict"] = "BLOCK"

    result = validator.validate(REPO_ROOT, cases_override=cases)

    assert result["accepted"] is False
    assert any(error.startswith("action_verdict_mismatch:BR-EXP-01:br-a1") for error in result["errors"])


def test_held_out_or_comparative_relabel_fails_closed() -> None:
    validator = _validator()
    registry = validator._load_json(REPO_ROOT / validator.TASK_REGISTRY_PATH)
    registry = copy.deepcopy(registry)
    registry["suite_status"] = "held_out_frozen"
    registry["aggregate_comparative_score_authorized"] = True

    result = validator.validate(REPO_ROOT, task_registry_override=registry)

    assert result["accepted"] is False
    assert "task_registry_not_open_permanent_development" in result["errors"]
    assert "task_registry_comparative_score_not_false" in result["errors"]
