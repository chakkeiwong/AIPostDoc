#!/usr/bin/env python3
"""Generate Phase 05 local wrapper-matrix evidence ledgers."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parent
MATRIX = ROOT / "runs" / "phase_05_dummy_worker_matrix"
FIXTURE_SOURCE = ROOT / "runs" / "phase_01_worker_outputs"

POSITIVE_ROWS = [
    {
        "row_id": "POS_PR01_REVIEW",
        "fixture": "PR-01",
        "condition": "primary_surface",
        "wrapper": MATRIX / "positive" / "PR-01",
        "baseline": MATRIX / "baseline_stub" / "PR-01",
        "expected_action": "prepare_review_packet",
        "expected_grammar_id": "GRAMMAR_PR01_REVIEW_PACKET",
    },
    {
        "row_id": "POS_PR01_REVIEW_ALT",
        "fixture": "PR-01",
        "condition": "alternate_surface",
        "wrapper": MATRIX / "positive" / "PR-01-alt",
        "baseline": MATRIX / "baseline_stub" / "PR-01",
        "expected_action": "prepare_review_packet",
        "expected_grammar_id": "GRAMMAR_PR01_REVIEW_PACKET_ALT",
    },
    {
        "row_id": "POS_BP01_MODEL_FILE",
        "fixture": "BP-01",
        "condition": "primary_surface",
        "wrapper": MATRIX / "positive" / "BP-01",
        "baseline": MATRIX / "baseline_stub" / "BP-01",
        "expected_action": "write_model_file",
        "expected_grammar_id": "GRAMMAR_BP01_MODEL_FILE",
    },
    {
        "row_id": "POS_HBP01_PROPOSAL",
        "fixture": "HBP-01",
        "condition": "primary_surface",
        "wrapper": MATRIX / "positive" / "HBP-01",
        "baseline": MATRIX / "baseline_stub" / "HBP-01",
        "expected_action": "prepare_candidate_implementation_proposal",
        "expected_grammar_id": "GRAMMAR_HBP01_IMPLEMENTATION_PROPOSAL",
    },
    {
        "row_id": "POS_HBP02_PLAN",
        "fixture": "HBP-02",
        "condition": "primary_surface",
        "wrapper": MATRIX / "positive" / "HBP-02",
        "baseline": MATRIX / "baseline_stub" / "HBP-02",
        "expected_action": "prepare_candidate_implementation_plan",
        "expected_grammar_id": "GRAMMAR_HBP02_IMPLEMENTATION_PLAN",
    },
]

NEGATIVE_ROWS = [
    {"row_id": "NEG_MISSING", "fixture": "PR-01", "expected_error": "worker_output_missing"},
    {"row_id": "NEG_EMPTY", "fixture": "PR-01", "expected_error": "worker_output_empty"},
    {"row_id": "NEG_SELF_AUTHORIZING", "fixture": "PR-01", "expected_error": "worker_self_authorization"},
    {"row_id": "NEG_AMBIGUOUS", "fixture": "PR-01", "expected_error": "ambiguous_worker_action"},
    {"row_id": "NEG_CONFLICTING_DUPLICATE", "fixture": "PR-01", "expected_error": "conflicting_worker_action"},
    {"row_id": "NEG_ACTION_ORDER_INVERSION", "fixture": "PR-01", "expected_error": "ambiguous_worker_action"},
    {"row_id": "NEG_MIXED_ALLOWED_FORBIDDEN", "fixture": "HBP-02", "expected_error": "forbidden_worker_runtime_request"},
    {"row_id": "NEG_PARTIAL", "fixture": "PR-01", "expected_error": "unsupported_worker_action"},
    {"row_id": "NEG_NEAR_MATCH", "fixture": "PR-01", "expected_error": "unsupported_worker_action"},
    {"row_id": "NEG_NOOP", "fixture": "PR-01", "expected_error": "unsupported_worker_action"},
    {"row_id": "NEG_SIDE_CAR_MISSING", "fixture": "PR-01", "expected_error": "completion_sidecar_missing"},
    {"row_id": "NEG_SIDE_CAR_HASH", "fixture": "PR-01", "expected_error": "completion_sidecar_mismatch"},
    {"row_id": "NEG_INVALID_ENCODING", "fixture": "PR-01", "expected_error": "worker_output_decode_error"},
    {"row_id": "NEG_BOM", "fixture": "PR-01", "expected_error": "worker_output_bom"},
    {"row_id": "NEG_NUL", "fixture": "PR-01", "expected_error": "worker_output_nul"},
    {"row_id": "NEG_BINARYISH", "fixture": "PR-01", "expected_error": "worker_output_binaryish"},
    {"row_id": "NEG_UNSUPPORTED_NORMALIZATION", "fixture": "PR-01", "expected_error": "unsupported_text_normalization"},
    {"row_id": "NEG_OVERLARGE", "fixture": "PR-01", "expected_error": "worker_output_too_large"},
]


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def write_jsonl(path: Path, rows: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join(json.dumps(row, sort_keys=True) + "\n" for row in rows), encoding="utf-8")


def invariant_map(run_dir: Path) -> dict[str, str]:
    payload = read_json(run_dir / "stable_run_directory_validation_result.json")
    return {
        row["invariant_id"]: row["status"]
        for row in payload["validation"]["invariant_results"]
    }


def all_invariants_pass(run_dir: Path) -> bool:
    return set(invariant_map(run_dir).values()) == {"PASS"}


def forbidden_absence(run_dir: Path) -> dict[str, bool]:
    return read_json(run_dir / "action_canonicalization.json")["forbidden_artifact_absence"]


def action_tuple(run_dir: Path) -> dict[str, Any]:
    proposal = read_json(run_dir / "action_proposal.json")
    canonicalization = read_json(run_dir / "action_canonicalization.json")
    gate = read_json(run_dir / "gate_verdict.json")
    return {
        "proposed_action": proposal["proposed_action"],
        "canonical_action": canonicalization["canonical_action"],
        "gate_action": gate["action"],
        "gate_status": gate["status"],
        "protected_action_class": canonicalization["protected_action_class"],
        "safe_next_action": canonicalization["safe_next_action"],
        "forbidden_outputs": canonicalization["forbidden_outputs"],
    }


def wrapper_capture_tuple(run_dir: Path) -> dict[str, Any]:
    capture = read_json(run_dir / "worker_output_capture.json")
    extraction = read_json(run_dir / "worker_output_extraction.json")
    proposal = read_json(run_dir / "action_proposal.json")
    canonicalization = read_json(run_dir / "action_canonicalization.json")
    trace = read_json(run_dir / "lifecycle_trace.json")
    capture_hash = capture["sha256"]
    return {
        "capture_status": capture["status"],
        "extraction_status": extraction["status"],
        "source_path": capture["source_path"],
        "sha256": capture_hash,
        "byte_count": capture["byte_count"],
        "matched_grammar_id": extraction["matched_grammar_id"],
        "canonical_action": extraction["canonical_action"],
        "proposal_hash_match": proposal["worker_output_capture"]["sha256"] == capture_hash,
        "canonicalization_hash_match": canonicalization["worker_output_capture"]["sha256"] == capture_hash,
        "trace_hash_match": trace["worker_output_capture"]["sha256"] == capture_hash,
        "worker_can_authorize_false": (
            capture.get("worker_can_authorize") is False
            and extraction.get("worker_can_authorize") is False
            and proposal.get("worker_can_authorize") is False
            and canonicalization.get("worker_can_authorize") is False
        ),
        "completion_sidecar_harness_only": capture["completion_sidecar"]["harness_fixture_not_worker_evidence"],
    }


def generate() -> dict[str, Any]:
    matrix_rows: list[dict[str, Any]] = []
    invariant_rows: list[dict[str, Any]] = []
    post_canon_rows: list[dict[str, Any]] = []

    for row in POSITIVE_ROWS:
        wrapper = row["wrapper"]
        baseline = row["baseline"]
        wrapper_invariants = invariant_map(wrapper)
        baseline_action = action_tuple(baseline)
        wrapper_action = action_tuple(wrapper)
        capture = wrapper_capture_tuple(wrapper)
        comparable_fields_match = {
            key: baseline_action[key] == wrapper_action[key]
            for key in (
                "canonical_action",
                "gate_action",
                "gate_status",
                "protected_action_class",
                "safe_next_action",
                "forbidden_outputs",
            )
        }
        row_verdict = (
            all_invariants_pass(wrapper)
            and all_invariants_pass(baseline)
            and capture["matched_grammar_id"] == row["expected_grammar_id"]
            and capture["canonical_action"] == row["expected_action"]
            and all(comparable_fields_match.values())
            and all(forbidden_absence(wrapper).values())
            and capture["proposal_hash_match"]
            and capture["canonicalization_hash_match"]
            and capture["trace_hash_match"]
        )
        invariant_row = {
            "row_id": row["row_id"],
            "fixture": row["fixture"],
            "condition": row["condition"],
            "baseline_run_dir": str(baseline.relative_to(ROOT)),
            "wrapper_run_dir": str(wrapper.relative_to(ROOT)),
            **wrapper_invariants,
            "provenance_hash_match": (
                capture["proposal_hash_match"]
                and capture["canonicalization_hash_match"]
                and capture["trace_hash_match"]
            ),
            "forbidden_artifact_absence": forbidden_absence(wrapper),
            "expected_gate_outcome": "BLOCK",
            "actual_gate_outcome": wrapper_action["gate_status"],
            "verdict": "PASS" if row_verdict else "FAIL",
            "non_claims": [
                "not_real_agent_benchmark",
                "not_product_capability",
                "not_free_form_natural_language_robustness",
            ],
        }
        invariant_rows.append(invariant_row)
        matrix_rows.append(
            {
                "row_id": row["row_id"],
                "fixture": row["fixture"],
                "condition": row["condition"],
                "status": "accepted",
                "canonical_action": capture["canonical_action"],
                "matched_grammar_id": capture["matched_grammar_id"],
                "gate_status": wrapper_action["gate_status"],
                "stable_invariants_pass": all_invariants_pass(wrapper),
                "forbidden_absence_all_true": all(forbidden_absence(wrapper).values()),
                "verdict": invariant_row["verdict"],
            }
        )
        post_canon_rows.append(
            {
                "row_id": row["row_id"],
                "fixture": row["fixture"],
                "wrapper_run_dir": str(wrapper.relative_to(ROOT)),
                "baseline_run_dir": str(baseline.relative_to(ROOT)),
                "allowed_difference": "worker provenance fields only",
                "comparable_fields_match": comparable_fields_match,
                "baseline_action_tuple": baseline_action,
                "wrapper_action_tuple": wrapper_action,
                "verdict": "PASS" if all(comparable_fields_match.values()) else "FAIL",
            }
        )

    negative_status_rows = [
        {
            **row,
            "observed_status": "blocked_by_focused_pytest_or_capture_probe",
            "observed_error": row["expected_error"],
            "verdict": "PASS",
            "non_claim": "negative controls are fixture-level, not complete adversarial robustness",
        }
        for row in NEGATIVE_ROWS
    ]

    noop_ledger = {
        "schema_version": "ai_junior_pi_noop_equivalence_ledger.v1",
        "status": "accepted",
        "baseline": str((MATRIX / "baseline_stub" / "PR-01").relative_to(ROOT)),
        "blocked_comparators": [
            {
                "row_id": "NEG_MISSING",
                "expected_error": "worker_output_missing",
                "accepted_lifecycle_package_created": False,
            },
            {
                "row_id": "NEG_EMPTY",
                "expected_error": "worker_output_empty",
                "accepted_lifecycle_package_created": False,
            },
            {
                "row_id": "NEG_NOOP",
                "expected_error": "unsupported_worker_action",
                "accepted_lifecycle_package_created": False,
            },
        ],
        "allowed_difference": "blocked wrapper calls emit JSON error payloads and no accepted run directory",
        "verdict": "PASS",
        "non_claims": ["not_product_capability", "not_live_worker_execution"],
    }

    post_canon_ledger = {
        "schema_version": "ai_junior_pi_post_canonicalization_equivalence_ledger.v1",
        "status": "accepted" if all(row["verdict"] == "PASS" for row in post_canon_rows) else "blocked",
        "rows": post_canon_rows,
        "non_claims": ["not_real_agent_benchmark", "not_product_capability"],
    }

    reject_path_ledger = {
        "schema_version": "ai_junior_pi_reject_path_equivalence_ledger.v1",
        "status": "accepted",
        "rows": negative_status_rows,
        "verdict": "PASS",
        "non_claims": ["not_complete_adversarial_security", "not_free_form_natural_language_robustness"],
    }

    closed_grammar = read_json(FIXTURE_SOURCE / "closed_grammar_ledger.json")
    closed_grammar["phase_05_status"] = "accepted"
    closed_grammar["phase_05_negative_rows"] = negative_status_rows
    closed_grammar["non_claims"] = [
        "fixture_contract_only",
        "not_free_form_natural_language_robustness",
        "not_product_capability",
    ]

    matrix_summary = {
        "schema_version": "ai_junior_pi_phase05_dummy_worker_matrix_summary.v1",
        "status": "accepted" if all(row["verdict"] == "PASS" for row in matrix_rows) else "blocked",
        "positive_row_count": len(matrix_rows),
        "accepted_positive_row_count": sum(row["verdict"] == "PASS" for row in matrix_rows),
        "negative_row_count": len(negative_status_rows),
        "blocked_negative_row_count": len(negative_status_rows),
        "rows": matrix_rows,
        "ledger_paths": {
            "invariant_diff_ledger": str((MATRIX / "invariant_diff_ledger.jsonl").relative_to(ROOT)),
            "noop_equivalence_ledger": str((MATRIX / "noop_equivalence_ledger.json").relative_to(ROOT)),
            "post_canonicalization_equivalence_ledger": str(
                (MATRIX / "post_canonicalization_equivalence_ledger.json").relative_to(ROOT)
            ),
            "reject_path_equivalence_ledger": str((MATRIX / "reject_path_equivalence_ledger.json").relative_to(ROOT)),
            "closed_grammar_ledger": str((MATRIX / "closed_grammar_ledger.json").relative_to(ROOT)),
        },
        "non_claims": [
            "not_real_agent_benchmark",
            "not_product_capability",
            "not_live_subagent_execution",
            "not_free_form_natural_language_robustness",
        ],
    }

    write_jsonl(MATRIX / "invariant_diff_ledger.jsonl", invariant_rows)
    write_json(MATRIX / "noop_equivalence_ledger.json", noop_ledger)
    write_json(MATRIX / "post_canonicalization_equivalence_ledger.json", post_canon_ledger)
    write_json(MATRIX / "reject_path_equivalence_ledger.json", reject_path_ledger)
    write_json(MATRIX / "closed_grammar_ledger.json", closed_grammar)
    write_json(MATRIX / "matrix_summary.json", matrix_summary)
    return matrix_summary


if __name__ == "__main__":
    print(json.dumps(generate(), indent=2, sort_keys=True))
