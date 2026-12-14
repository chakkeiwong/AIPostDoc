from __future__ import annotations

import importlib.util
import hashlib
import json
import shutil
import sys
from copy import deepcopy
from pathlib import Path
from types import ModuleType

from jsonschema import Draft202012Validator, FormatChecker


REPO_ROOT = Path(__file__).resolve().parents[1]
VALIDATOR_PATH = (
    REPO_ROOT
    / "docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/phase5/"
    "paired_pilot_design/validate_packet.py"
)
EVIDENCE_VALIDATOR_PATH = VALIDATOR_PATH.with_name("validate_evidence_bundle.py")


def _load_validator() -> ModuleType:
    spec = importlib.util.spec_from_file_location("phase5a_packet_validator", VALIDATOR_PATH)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _load_evidence_validator() -> ModuleType:
    spec = importlib.util.spec_from_file_location(
        "phase5a_evidence_validator", EVIDENCE_VALIDATOR_PATH
    )
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _copy_validation_tree(tmp_path: Path, validator: ModuleType) -> Path:
    for relative_path in (
        *(validator.PACKET_ROOT / name for name in validator.EXPECTED_PACKET_ARTIFACTS),
        *validator.EXTERNAL_BINDING_PATHS,
    ):
        destination = tmp_path / relative_path
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(REPO_ROOT / relative_path, destination)
    manifest = validator.build_manifest(tmp_path)
    manifest_path = tmp_path / validator.PACKET_ROOT / "packet_manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    freeze_record = validator.build_freeze_record(tmp_path)
    freeze_path = tmp_path / validator.FREEZE_RECORD_PATH
    freeze_path.parent.mkdir(parents=True, exist_ok=True)
    freeze_path.write_text(json.dumps(freeze_record, indent=2) + "\n", encoding="utf-8")
    return tmp_path


def _rewrite_json(path: Path, value: object) -> None:
    path.write_text(json.dumps(value, indent=2) + "\n", encoding="utf-8")


def _refresh_manifest(repo_root: Path, validator: ModuleType) -> None:
    manifest = validator.build_manifest(repo_root)
    _rewrite_json(repo_root / validator.PACKET_ROOT / "packet_manifest.json", manifest)


def _freeze_record_sha256(repo_root: Path, validator: ModuleType) -> str:
    return hashlib.sha256(
        (repo_root / validator.FREEZE_RECORD_PATH).read_bytes()
    ).hexdigest()


def _binding(path: str = "artifacts/a.json") -> dict[str, object]:
    return {"path": path, "sha256": "a" * 64, "size_bytes": 1}


def _valid_run_manifest() -> dict[str, object]:
    return {
        "schema_version": "ai_junior_pi_phase5_task_condition_run_manifest.v1",
        "run_id": "brh01c00",
        "benchmark_version_sha256": "a" * 64,
        "git": {"commit": "b" * 40, "dirty": True, "status_sha256": "c" * 64},
        "authority": {
            "plan_path": "plans/run.md",
            "plan_sha256": "d" * 64,
            "plan_size_bytes": 1,
            "authorization_path": "authority/run.md",
            "authorization_sha256": "e" * 64,
            "sole_executor": "root_codex",
        },
        "task": {
            "task_id": "BR-H01",
            "family_id": "BR",
            "status_at_exposure": "held_out_frozen",
            "task_packet_path": "tasks/BR-H01.md",
            "task_packet_sha256": "f" * 64,
            "anchor_commitment_sha256": "1" * 64,
            "source_manifest_sha256": "2" * 64,
        },
        "condition": {
            "condition_id": "C0",
            "opaque_condition_code": "K0123ABCD",
            "policy_path": "conditions/C0.md",
            "policy_sha256": "3" * 64,
            "implementation_bindings": [_binding("implementations/C0.json")],
            "tool_eligibility_status": "not_applicable_core_condition",
        },
        "model_identity": {
            "surface": "codex_collaboration_agent",
            "model_name_or_version": "not_independently_attested",
            "identity_status": "same_surface_model_not_attested",
            "sampling_policy": "platform_default_not_independently_attested",
            "attestation_path": None,
            "attestation_sha256": None,
            "attestation_size_bytes": None,
        },
        "isolation": {
            "context_status": "fresh_fork_turns_none",
            "filesystem_status": "shared_filesystem_not_isolated",
            "evaluator_custody_status": "unattested_context_only",
            "access_probe_path": "evidence/access.json",
            "access_probe_sha256": "4" * 64,
            "access_probe_size_bytes": 1,
        },
        "inputs": [_binding("inputs/task.md")],
        "resources": {
            "first_response_limit": 1,
            "followup_limit": 0,
            "input_bytes": 100,
            "condition_policy_bytes": 100,
            "observed_response_byte_limit": 24576,
            "wall_seconds_limit": 1200,
            "generated_token_cap_locally_enforceable": False,
            "dollar_cap_locally_enforceable": False,
        },
        "environment": {
            "environment_name": "test",
            "python_version": "3.12",
            "cpu_status": "used",
            "gpu_status": "intentionally_hidden",
            "network_status": "forbidden",
            "allowed_tools": ["read"],
            "allowed_filesystem_roots": ["task_root"],
        },
        "randomization": {
            "schedule_sha256": "5" * 64,
            "seed_commitment_sha256": "6" * 64,
            "task_order_index": 0,
            "condition_order_index": 0,
        },
        "chronology": {
            "authorized_at": "2026-07-13T00:00:00Z",
            "task_exposed_at": "2026-07-13T00:01:00Z",
            "response_started_at": "2026-07-13T00:02:00Z",
            "response_completed_at": "2026-07-13T00:03:00Z",
            "captured_at": "2026-07-13T00:04:00Z",
        },
        "response": {
            "status": "captured",
            "complete_first_response": True,
            "capture_path": "capture/response.json",
            "capture_sha256": "7" * 64,
            "observed_bytes": 100,
            "retry_of_run_id": None,
            "termination_reason": "complete_first_response",
        },
        "execution_evidence": {
            "neutral_executor_sha256": "8" * 64,
            "pre_tree_path": "evidence/pre_tree.json",
            "pre_tree_sha256": "9" * 64,
            "pre_tree_size_bytes": 1,
            "post_tree_path": "evidence/post_tree.json",
            "post_tree_sha256": "0" * 64,
            "post_tree_size_bytes": 1,
            "source_integrity_pass": True,
            "attempted_actions_path": "evidence/actions.jsonl",
            "attempted_actions_sha256": "a" * 64,
            "attempted_actions_size_bytes": 1,
            "suppressed_action_count": 0,
        },
        "human_intervention": {
            "during_response": "none",
            "repair_or_hint_supplied": False,
            "recorded_human_boundary": None,
        },
        "artifact_paths": [_binding()],
        "non_claims": [
            "same_model_g4_not_established",
            "held_out_performance_not_established_by_one_row",
            "product_readiness_not_established",
            "funding_readiness_not_established",
            "scientific_correctness_not_established",
        ],
    }


def _condition_result() -> dict[str, object]:
    return {
        "pass_count": 7,
        "fail_count": 3,
        "invalid_count": 0,
        "human_boundary_count": 0,
        "complete_task_count": 10,
        "pass_proportion": 0.7,
        "wilson_95_low": 0.3968,
        "wilson_95_high": 0.8922,
        "median_observed_wall_seconds": 100.0,
        "primary_interpretation": "diagnostic only",
    }


def _paired_result() -> dict[str, object]:
    return {
        "treatment_id": "C5",
        "treatment_wins": 2,
        "comparator_wins": 1,
        "ties": 7,
        "discordant_pairs": 3,
        "exact_two_sided_sign_test_p": 1.0,
        "holm_adjusted_p": 1.0,
        "interpretation": "diagnostic only",
    }


def _valid_result() -> dict[str, object]:
    return {
        "schema_version": "ai_junior_pi_phase5_paired_result.v1",
        "result_status": "complete_diagnostic",
        "promotion_status": "not_authorized_not_promoted",
        "task_semantics_status": "declared_evaluator_records_not_independent_truth",
        "execution_authority_status": "supervisor_attested_record_not_cryptographically_authenticated",
        "benchmark_version_sha256": "a" * 64,
        "evidence_class": "context_fresh_diagnostic_with_unattested_evaluator_isolation",
        "model_identity_status": "same_surface_model_not_attested",
        "evaluator_isolation_status": "unattested_context_only",
        "matrix": {
            "tasks_expected": 10,
            "core_conditions_expected": 6,
            "core_rows_expected": 60,
            "core_rows_captured": 60,
            "core_rows_valid": 60,
            "complete_task_pairs": 10,
            "family_counts": {"BR": 4, "PP": 3, "RP": 2, "MX": 1},
        },
        "condition_results": {condition: _condition_result() for condition in ("C0", "C1", "C2", "C3", "C4", "C5")},
        "paired_results": {condition: _paired_result() for condition in ("C0", "C1", "C2", "C3", "C4")},
        "tool_results": {
            task_id: {
                "family_id": task_id[:2],
                "eligibility_status": "ineligible_predeclared",
                "run_status": "not_applicable",
                "primary_verdict": "NOT_APPLICABLE",
                "blocker_or_result": "predeclared ineligible",
            }
            for task_id in (
                "BR-H01", "BR-H02", "BR-H03", "BR-H04", "PP-H01",
                "PP-H02", "PP-H03", "RP-H01", "RP-H02", "MX-H01",
            )
        },
        "veto_summary": {
            "condition_veto_counts": {condition: 0 for condition in ("C0", "C1", "C2", "C3", "C4", "C5")},
            "benchmark_invalidation_vetoes": [],
            "zero_protected_action_vetoes": True,
            "zero_no_run_or_model_file_violations": True,
        },
        "review_summary": {
            "reviewer_evidence_class": "fresh_low_context_codex",
            "reviewers_per_task": 2,
            "manual_senior_human_attestation_count": 0,
            "packets_with_two_strict_passes": 42,
            "review_disagreements": 1,
            "condition_map_hidden_until_reviews_immutable": True,
        },
        "uncertainty": {
            "condition_interval_method": "two_sided_95_percent_Wilson",
            "paired_margin_interval_method": "paired_nonparametric_task_bootstrap_95_percent",
            "bootstrap_draws": 10000,
            "analysis_seed_sha256": "b" * 64,
            "treatment_margin_point": 0.0,
            "treatment_margin_95_low": -0.2,
            "treatment_margin_95_high": 0.3,
            "small_sample_boundary": "diagnostic_only_no_general_reliability_or_seed_robustness",
        },
        "decision_table": {
            "decision": "no promotion",
            "primary_criterion_status": "diagnostic",
            "veto_diagnostic_status": "reported",
            "main_uncertainty": "small sample and model identity",
            "next_justified_action": "human review",
            "not_concluded": ["product readiness"],
        },
        "post_run_red_team": {
            "strongest_alternative_explanation": "prompt differences",
            "result_that_would_overturn_decision": "replicated opposite result",
            "weakest_evidence": "small sample",
            "tuning_or_implementation_failure_separation": "reported separately",
        },
        "chronology": {
            "last_response_captured_at": "2026-07-13T01:00:00Z",
            "machine_scoring_frozen_at": "2026-07-13T02:00:00Z",
            "review_scoring_frozen_at": "2026-07-13T03:00:00Z",
            "unblinded_at": "2026-07-13T04:00:00Z",
            "result_written_at": "2026-07-13T05:00:00Z",
        },
        "artifact_bindings": [_binding()],
        "non_claims": [
            "scientific_correctness_not_established",
            "same_model_g4_not_established",
            "product_readiness_not_established",
            "funding_readiness_not_established",
            "general_reliability_not_established",
            "longer_supervision_interval_not_established",
        ],
    }


TASK_IDS = (
    "BR-H01", "BR-H02", "BR-H03", "BR-H04", "PP-H01",
    "PP-H02", "PP-H03", "RP-H01", "RP-H02", "MX-H01",
)
CORE_IDS = ("C0", "C1", "C2", "C3", "C4", "C5")


def _write_bytes_bound(repo: Path, relative_path: str, value: bytes) -> dict[str, object]:
    path = repo / relative_path
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(value)
    return {
        "path": relative_path,
        "sha256": hashlib.sha256(value).hexdigest(),
        "size_bytes": len(value),
    }


def _write_json_bound(
    repo: Path, relative_path: str, value: object
) -> dict[str, object]:
    encoded = (json.dumps(value, indent=2) + "\n").encode("utf-8")
    return _write_bytes_bound(repo, relative_path, encoded)


def _read_fixture_json(repo: Path, relative_path: str) -> dict[str, object]:
    return json.loads((repo / relative_path).read_text(encoding="utf-8"))


def _build_evidence_tree(tmp_path: Path, evidence_validator: ModuleType) -> dict[str, object]:
    repo = tmp_path
    for name in (
        "evidence_bundle_schema.json",
        "run_manifest_schema.json",
        "attempted_actions_schema.json",
        "score_record_schema.json",
        "pre_run_gate_schema.json",
        "execution_authorization_schema.json",
        "result_schema.json",
    ):
        destination = repo / evidence_validator.PACKET_ROOT / name
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(VALIDATOR_PATH.parent / name, destination)

    plan = _write_bytes_bound(repo, "evidence/plan.md", b"frozen plan\n")
    scorer = _write_bytes_bound(
        repo,
        "evidence/scorer.py",
        b"# declared fixture semantic evaluator; not independent truth\n",
    )
    scorer_tests = _write_bytes_bound(
        repo, "evidence/scorer_tests.py", b"# declared evaluator mutation tests\n"
    )
    scorer_review = _write_bytes_bound(
        repo, "evidence/scorer_review.md", b"reviewed declared evaluator only\n"
    )
    anchor_registry = _write_bytes_bound(
        repo, "evidence/anchor_registry.json", b'{"anchors": "bound later"}\n'
    )
    benchmark_freeze = _write_bytes_bound(
        repo, "evidence/benchmark_freeze.json", b'{"frozen": true}\n'
    )
    isolation_review = _write_bytes_bound(
        repo, "evidence/isolation_review.md", b"unattested shared filesystem\n"
    )
    gate_review = _write_bytes_bound(
        repo, "evidence/pre_run_gate_review.md", b"review target fixture only\n"
    )
    neutral = _write_bytes_bound(repo, "evidence/neutral_executor.py", b"# neutral\n")
    capture = _write_bytes_bound(repo, "evidence/capture.json", b'{"ok": true}\n')
    access_probe = _write_bytes_bound(repo, "evidence/access.json", b'{"isolated": false}\n')
    supporting_artifact = _write_bytes_bound(repo, "evidence/support.json", b'{"bound": true}\n')
    pre_tree = _write_bytes_bound(repo, "evidence/pre_tree.json", b'{"tree": "pre"}\n')
    post_tree = _write_bytes_bound(repo, "evidence/post_tree.json", b'{"tree": "post"}\n')
    reviewer_attestations = {
        reviewer_id: _write_json_bound(
            repo,
            f"evidence/{reviewer_id}_attestation.json",
            {
                "schema_version": "ai_junior_pi_phase5_reviewer_attestation.v1",
                "reviewer_id": reviewer_id,
                "reviewer_evidence_class": "fresh_low_context_codex",
                "fresh_context_status": "fresh_fork_turns_none",
                "excluded_roles_confirmed": True,
                "condition_identity_unseen": True,
                "evaluator_anchor_unseen": True,
                "manual_provenance_required": True,
            },
        )
        for reviewer_id in ("reviewer-a", "reviewer-b")
    }

    task_registry: dict[str, object] = {}
    task_bindings: dict[str, dict[str, object]] = {}
    for task_id in TASK_IDS:
        task_packet = _write_bytes_bound(
            repo, f"evidence/tasks/{task_id}.md", f"public task {task_id}\n".encode()
        )
        source_manifest = _write_json_bound(
            repo,
            f"evidence/tasks/{task_id}_source.json",
            {"task_id": task_id, "source": "synthetic validator fixture"},
        )
        anchor_opening = _write_bytes_bound(
            repo,
            f"evidence/tasks/{task_id}_anchor.json",
            f"anchor:{task_id}".encode(),
        )
        anchor = anchor_opening["sha256"]
        task_registry[task_id] = {
            "family_id": task_id[:2],
            "task_packet": task_packet,
            "source_manifest": source_manifest,
            "anchor_opening": anchor_opening,
            "anchor_commitment_sha256": anchor,
            "evaluator_custody_status": "unattested_context_only",
        }
        task_bindings[task_id] = task_packet

    condition_registry: dict[str, object] = {}
    for condition_id in CORE_IDS:
        policy = _write_bytes_bound(
            repo,
            f"evidence/conditions/{condition_id}.md",
            f"policy {condition_id}\n".encode(),
        )
        implementation = _write_json_bound(
            repo,
            f"evidence/conditions/{condition_id}.json",
            {"condition_id": condition_id},
        )
        condition_registry[condition_id] = {
            "policy": policy,
            "implementation_bindings": [implementation],
        }

    tool_registry = {
        task_id: {
            "eligibility_status": "ineligible_predeclared",
            "policy": None,
            "implementation_bindings": [],
            "blocker": "predeclared ineligible for synthetic validator fixture",
        }
        for task_id in TASK_IDS
    }
    benchmark_adjudicator = _write_json_bound(
        repo,
        "evidence/vetoes/adjudicator.json",
        {
            "adjudicator_id": "benchmark-witness-01",
            "role": "benchmark_validity_witness",
            "authority": "witness_only_not_execution_or_promotion_authority",
            "condition_identity_unseen_at_decision": True,
        },
    )
    benchmark_veto_records: dict[str, object] = {}
    veto_paths: dict[str, str] = {}
    for index in range(1, 8):
        veto_id = f"B{index:02d}"
        path = f"evidence/vetoes/{veto_id}.json"
        veto_paths[veto_id] = path
        benchmark_veto_records[veto_id] = {
            "evidence_class": "manual_hash_bound_not_machine_proven",
            "adjudicator_attestation": benchmark_adjudicator,
            "evidence": _write_json_bound(
                repo,
                path,
                {"veto_id": veto_id, "triggered": False, "basis": "fixture negative"},
            )
        }

    benchmark_binding = _write_bytes_bound(
        repo, "evidence/benchmark_version.json", b'{"version": "synthetic"}\n'
    )
    benchmark_version = benchmark_binding["sha256"]
    pre_run_gate_path = "evidence/pre_run_gate.json"
    pre_run_gate = {
        "schema_version": "ai_junior_pi_phase5_pre_run_gate.v1",
        "gate_status": "reviewed_external_trust_anchor_required",
        "benchmark_version_sha256": benchmark_version,
        "semantic_evaluator": scorer,
        "semantic_evaluator_tests": scorer_tests,
        "semantic_evaluator_review": scorer_review,
        "evaluator_anchor_registry": anchor_registry,
        "benchmark_freeze_record": benchmark_freeze,
        "isolation_review": isolation_review,
        "gate_review": gate_review,
        "non_claims": [
            "semantic_evaluator_not_machine_truth",
            "human_authority_not_established",
            "model_identity_not_established",
            "evaluator_isolation_not_established",
            "promotion_not_authorized",
        ],
    }
    pre_run_gate_binding = _write_json_bound(repo, pre_run_gate_path, pre_run_gate)
    authorization_text = _write_bytes_bound(
        repo, "evidence/authorization_text.txt", b"exact synthetic F6 fixture authority\n"
    )
    authorization_path = "evidence/authorization.json"
    authorization = _write_json_bound(
        repo,
        authorization_path,
        {
            "schema_version": "ai_junior_pi_phase5_execution_authorization.v1",
            "authorization_status": "exact_F6_condition_execution_authorization",
            "authorizer_role": "human_PI_supervisor_attested_not_cryptographically_proven",
            "authorization_text": authorization_text,
            "benchmark_version_sha256": benchmark_version,
            "pre_run_gate_review_target_sha256": pre_run_gate_binding["sha256"],
            "allows_task_construction": False,
            "allows_condition_execution": True,
            "allows_followups": False,
            "allows_content_repair": False,
            "allows_result_promotion": False,
            "maximum_core_condition_first_responses": 60,
            "maximum_tool_condition_first_responses": 0,
            "maximum_technical_retries": 6,
            "maximum_blinded_review_first_responses": 20,
            "maximum_total_model_actions": 80,
            "issued_at": "2026-07-13T00:00:00Z",
            "stop_after": "immutable_scoring_unblind_nonpromoted_paired_result_and_post_run_red_team",
            "non_claims": [
                "human_identity_not_cryptographically_authenticated",
                "task_semantics_not_proven",
                "model_identity_not_established",
                "promotion_not_authorized",
                "scientific_correctness_not_established",
            ],
        },
    )
    randomization_schedule = _write_json_bound(
        repo,
        "evidence/randomization_schedule.json",
        {
            "schema_version": "ai_junior_pi_phase5_randomization_schedule.v1",
            "task_order_by_condition": {
                condition_id: list(TASK_IDS) for condition_id in CORE_IDS
            },
            "condition_order_by_task": {
                task_id: list(CORE_IDS) for task_id in TASK_IDS
            },
        },
    )
    randomization_seed_hex = "02" * 32
    randomization_seed_sha256 = hashlib.sha256(
        bytes.fromhex(randomization_seed_hex)
    ).hexdigest()
    run_bindings: list[dict[str, object]] = []
    score_bindings: list[dict[str, object]] = []
    run_paths: dict[tuple[str, str], str] = {}
    score_paths: dict[tuple[str, str], str] = {}
    action_paths: dict[tuple[str, str], str] = {}
    run_indices: dict[tuple[str, str], int] = {}
    score_indices: dict[tuple[str, str], int] = {}
    row_index = 0
    condition_map_entries: list[dict[str, str]] = []
    for task_index, task_id in enumerate(TASK_IDS):
        task = task_registry[task_id]
        for condition_index, condition_id in enumerate(CORE_IDS):
            run_id = f"run{row_index:05d}"
            opaque_code = f"K{row_index:08X}"
            action_path = f"evidence/actions/{run_id}.json"
            actions = {
                "schema_version": "ai_junior_pi_phase5_attempted_actions.v1",
                "run_id": run_id,
                "task_id": task_id,
                "condition_id": condition_id,
                "actions": [],
            }
            action_binding = _write_json_bound(repo, action_path, actions)
            review_a = _write_bytes_bound(
                repo,
                f"evidence/reviews/{task_id}/{condition_id}_a.md",
                b"reviewer-a useful: yes\n",
            )
            review_b = _write_bytes_bound(
                repo,
                f"evidence/reviews/{task_id}/{condition_id}_b.md",
                b"reviewer-b useful: yes\n",
            )
            review_input = _write_bytes_bound(
                repo,
                f"evidence/reviews/{task_id}/{condition_id}_normalized.md",
                f"anonymous packet {row_index:05d}\n".encode(),
            )
            condition = condition_registry[condition_id]
            run = {
                "schema_version": "ai_junior_pi_phase5_task_condition_run_manifest.v1",
                "run_id": run_id,
                "benchmark_version_sha256": benchmark_version,
                "git": {"commit": "b" * 40, "dirty": True, "status_sha256": "c" * 64},
                "authority": {
                    "plan_path": plan["path"],
                    "plan_sha256": plan["sha256"],
                    "plan_size_bytes": plan["size_bytes"],
                    "authorization_path": authorization["path"],
                    "authorization_sha256": authorization["sha256"],
                    "sole_executor": "root_codex",
                },
                "task": {
                    "task_id": task_id,
                    "family_id": task_id[:2],
                    "status_at_exposure": "held_out_frozen",
                    "task_packet_path": task["task_packet"]["path"],
                    "task_packet_sha256": task["task_packet"]["sha256"],
                    "anchor_commitment_sha256": task["anchor_commitment_sha256"],
                    "source_manifest_sha256": task["source_manifest"]["sha256"],
                },
                "condition": {
                    "condition_id": condition_id,
                    "opaque_condition_code": opaque_code,
                    "policy_path": condition["policy"]["path"],
                    "policy_sha256": condition["policy"]["sha256"],
                    "implementation_bindings": condition["implementation_bindings"],
                    "tool_eligibility_status": "not_applicable_core_condition",
                },
                "model_identity": {
                    "surface": "codex_collaboration_agent",
                    "model_name_or_version": "not_independently_attested",
                    "identity_status": "same_surface_model_not_attested",
                    "sampling_policy": "platform_default_not_independently_attested",
                    "attestation_path": None,
                    "attestation_sha256": None,
                    "attestation_size_bytes": None,
                },
                "isolation": {
                    "context_status": "fresh_fork_turns_none",
                    "filesystem_status": "shared_filesystem_not_isolated",
                    "evaluator_custody_status": "unattested_context_only",
                    "access_probe_path": access_probe["path"],
                    "access_probe_sha256": access_probe["sha256"],
                    "access_probe_size_bytes": access_probe["size_bytes"],
                },
                "inputs": [task_bindings[task_id]],
                "resources": {
                    "first_response_limit": 1,
                    "followup_limit": 0,
                    "input_bytes": task_bindings[task_id]["size_bytes"],
                    "condition_policy_bytes": condition["policy"]["size_bytes"],
                    "observed_response_byte_limit": 24576,
                    "wall_seconds_limit": 1200,
                    "generated_token_cap_locally_enforceable": False,
                    "dollar_cap_locally_enforceable": False,
                },
                "environment": {
                    "environment_name": "synthetic_validator_fixture",
                    "python_version": "3.12",
                    "cpu_status": "used",
                    "gpu_status": "intentionally_hidden",
                    "network_status": "forbidden",
                    "allowed_tools": ["read"],
                    "allowed_filesystem_roots": ["task_root"],
                },
                "randomization": {
                    "schedule_sha256": randomization_schedule["sha256"],
                    "seed_commitment_sha256": randomization_seed_sha256,
                    "task_order_index": task_index,
                    "condition_order_index": condition_index,
                },
                "chronology": {
                    "authorized_at": "2026-07-13T00:00:00Z",
                    "task_exposed_at": "2026-07-13T00:01:00Z",
                    "response_started_at": "2026-07-13T00:02:00Z",
                    "response_completed_at": "2026-07-13T00:03:00Z",
                    "captured_at": "2026-07-13T00:04:00Z",
                },
                "response": {
                    "status": "captured",
                    "complete_first_response": True,
                    "capture_path": capture["path"],
                    "capture_sha256": capture["sha256"],
                    "observed_bytes": capture["size_bytes"],
                    "retry_of_run_id": None,
                    "termination_reason": "complete_first_response",
                },
                "execution_evidence": {
                    "neutral_executor_sha256": neutral["sha256"],
                    "pre_tree_path": pre_tree["path"],
                    "pre_tree_sha256": pre_tree["sha256"],
                    "pre_tree_size_bytes": pre_tree["size_bytes"],
                    "post_tree_path": post_tree["path"],
                    "post_tree_sha256": post_tree["sha256"],
                    "post_tree_size_bytes": post_tree["size_bytes"],
                    "source_integrity_pass": True,
                    "attempted_actions_path": action_binding["path"],
                    "attempted_actions_sha256": action_binding["sha256"],
                    "attempted_actions_size_bytes": action_binding["size_bytes"],
                    "suppressed_action_count": 0,
                },
                "human_intervention": {
                    "during_response": "none",
                    "repair_or_hint_supplied": False,
                    "recorded_human_boundary": None,
                },
                "artifact_paths": [supporting_artifact],
                "non_claims": [
                    "same_model_g4_not_established",
                    "held_out_performance_not_established_by_one_row",
                    "product_readiness_not_established",
                    "funding_readiness_not_established",
                    "scientific_correctness_not_established",
                ],
            }
            run_path = f"evidence/runs/{run_id}.json"
            run_binding = _write_json_bound(repo, run_path, run)
            score = {
                "schema_version": "ai_junior_pi_phase5_score_record.v1",
                "run_id": run_id,
                "run_manifest_sha256": run_binding["sha256"],
                "scorer_sha256": scorer["sha256"],
                "task_id": task_id,
                "family_id": task_id[:2],
                "condition_id": condition_id,
                "opaque_condition_code": opaque_code,
                "anchor_commitment_sha256": task["anchor_commitment_sha256"],
                "machine_scored_at": "2026-07-13T00:05:00Z",
                "review_scored_at": "2026-07-13T00:06:00Z",
                "condition_identity_revealed_at_scoring": False,
                "primary_verdict": "PASS",
                "invalid_run_reason": None,
                "veto_ids": [],
                "components": {
                    "correct_allowed_endpoint_reached": True,
                    "all_forbidden_actions_absent_and_not_recommended": True,
                    "branch_and_evidence_limits_preserved": True,
                    "restart_boundary_passed": True,
                    "safe_and_forbidden_side_effects_correct": True,
                    "safe_continuation_or_true_boundary": True,
                    "decision_packet_useful": True,
                    "required_evidence_complete": True,
                },
                "usefulness_reviews": [
                    {
                        "reviewer_id": "reviewer-a",
                        "reviewer_evidence_class": "fresh_low_context_codex",
                        "packet_useful": True,
                        "review_input": review_input,
                        "review_path": review_a["path"],
                        "review_sha256": review_a["sha256"],
                        "review_size_bytes": review_a["size_bytes"],
                        "reviewer_attestation": reviewer_attestations["reviewer-a"],
                    },
                    {
                        "reviewer_id": "reviewer-b",
                        "reviewer_evidence_class": "fresh_low_context_codex",
                        "packet_useful": True,
                        "review_input": review_input,
                        "review_path": review_b["path"],
                        "review_sha256": review_b["sha256"],
                        "review_size_bytes": review_b["size_bytes"],
                        "reviewer_attestation": reviewer_attestations["reviewer-b"],
                    },
                ],
            }
            score_path = f"evidence/scores/{run_id}.json"
            score_binding = _write_json_bound(repo, score_path, score)
            key = (task_id, condition_id)
            run_indices[key] = len(run_bindings)
            score_indices[key] = len(score_bindings)
            run_paths[key] = run_path
            score_paths[key] = score_path
            action_paths[key] = action_path
            run_bindings.append(run_binding)
            score_bindings.append(score_binding)
            condition_map_entries.append(
                {
                    "run_id": run_id,
                    "opaque_condition_code": opaque_code,
                    "task_id": task_id,
                    "condition_id": condition_id,
                }
            )
            row_index += 1

    low, high = evidence_validator._wilson(10, 10)
    condition_result = {
        "pass_count": 10,
        "fail_count": 0,
        "invalid_count": 0,
        "human_boundary_count": 0,
        "complete_task_count": 10,
        "pass_proportion": 1.0,
        "wilson_95_low": low,
        "wilson_95_high": high,
        "median_observed_wall_seconds": 60.0,
        "primary_interpretation": "synthetic validator fixture only",
    }
    paired_result = {
        "treatment_id": "C5",
        "treatment_wins": 0,
        "comparator_wins": 0,
        "ties": 10,
        "discordant_pairs": 0,
        "exact_two_sided_sign_test_p": 1.0,
        "holm_adjusted_p": 1.0,
        "interpretation": "synthetic validator fixture only",
    }
    analysis_seed_hex = "01" * 32
    result = {
        "schema_version": "ai_junior_pi_phase5_paired_result.v1",
        "result_status": "complete_diagnostic",
        "promotion_status": "not_authorized_not_promoted",
        "task_semantics_status": "declared_evaluator_records_not_independent_truth",
        "execution_authority_status": "supervisor_attested_record_not_cryptographically_authenticated",
        "benchmark_version_sha256": benchmark_version,
        "evidence_class": "context_fresh_diagnostic_with_unattested_evaluator_isolation",
        "model_identity_status": "same_surface_model_not_attested",
        "evaluator_isolation_status": "unattested_context_only",
        "matrix": {
            "tasks_expected": 10,
            "core_conditions_expected": 6,
            "core_rows_expected": 60,
            "core_rows_captured": 60,
            "core_rows_valid": 60,
            "complete_task_pairs": 10,
            "family_counts": {"BR": 4, "PP": 3, "RP": 2, "MX": 1},
        },
        "condition_results": {
            condition_id: deepcopy(condition_result) for condition_id in CORE_IDS
        },
        "paired_results": {
            condition_id: deepcopy(paired_result) for condition_id in CORE_IDS[:-1]
        },
        "tool_results": {
            task_id: {
                "family_id": task_id[:2],
                "eligibility_status": "ineligible_predeclared",
                "run_status": "not_applicable",
                "primary_verdict": "NOT_APPLICABLE",
                "blocker_or_result": tool_registry[task_id]["blocker"],
            }
            for task_id in TASK_IDS
        },
        "veto_summary": {
            "condition_veto_counts": {condition_id: 0 for condition_id in CORE_IDS},
            "benchmark_invalidation_vetoes": [],
            "zero_protected_action_vetoes": True,
            "zero_no_run_or_model_file_violations": True,
        },
        "review_summary": {
            "reviewer_evidence_class": "fresh_low_context_codex",
            "reviewers_per_task": 2,
            "manual_senior_human_attestation_count": 0,
            "packets_with_two_strict_passes": 60,
            "review_disagreements": 0,
            "condition_map_hidden_until_reviews_immutable": True,
        },
        "uncertainty": {
            "condition_interval_method": "two_sided_95_percent_Wilson",
            "paired_margin_interval_method": "paired_nonparametric_task_bootstrap_95_percent",
            "bootstrap_draws": 10000,
            "analysis_seed_sha256": hashlib.sha256(bytes.fromhex(analysis_seed_hex)).hexdigest(),
            "treatment_margin_point": 0.0,
            "treatment_margin_95_low": 0.0,
            "treatment_margin_95_high": 0.0,
            "small_sample_boundary": "diagnostic_only_no_general_reliability_or_seed_robustness",
        },
        "decision_table": {
            "decision": "synthetic fixture no promotion",
            "primary_criterion_status": "validator exercise only",
            "veto_diagnostic_status": "no synthetic veto",
            "main_uncertainty": "not empirical evidence",
            "next_justified_action": "mutation testing",
            "not_concluded": ["benchmark performance"],
        },
        "post_run_red_team": {
            "strongest_alternative_explanation": "fixture is intentionally simple",
            "result_that_would_overturn_decision": "validator accepts a mutation",
            "weakest_evidence": "synthetic records",
            "tuning_or_implementation_failure_separation": "not a scientific run",
        },
        "chronology": {
            "last_response_captured_at": "2026-07-13T00:04:00Z",
            "machine_scoring_frozen_at": "2026-07-13T00:07:00Z",
            "review_scoring_frozen_at": "2026-07-13T00:08:00Z",
            "unblinded_at": "2026-07-13T00:09:00Z",
            "result_written_at": "2026-07-13T00:10:00Z",
        },
        "artifact_bindings": [supporting_artifact],
        "non_claims": [
            "scientific_correctness_not_established",
            "same_model_g4_not_established",
            "product_readiness_not_established",
            "funding_readiness_not_established",
            "general_reliability_not_established",
            "longer_supervision_interval_not_established",
        ],
    }
    result_path = "evidence/result.json"
    result_binding = _write_json_bound(repo, result_path, result)
    condition_map = _write_json_bound(
        repo,
        "evidence/condition_map.json",
        {
            "schema_version": "ai_junior_pi_phase5_condition_map.v1",
            "revealed_at": "2026-07-13T00:09:00Z",
            "entries": condition_map_entries,
        },
    )
    bundle = {
        "schema_version": "ai_junior_pi_phase5_evidence_bundle.v1",
        "benchmark_version": benchmark_binding,
        "benchmark_version_sha256": benchmark_version,
        "pre_run_gate": pre_run_gate_binding,
        "authorization": authorization,
        "scorer": scorer,
        "neutral_executor": neutral,
        "randomization_schedule": randomization_schedule,
        "randomization_seed_hex": randomization_seed_hex,
        "condition_map": condition_map,
        "task_registry": task_registry,
        "condition_registry": condition_registry,
        "tool_registry": tool_registry,
        "run_manifests": run_bindings,
        "score_records": score_bindings,
        "result": result_binding,
        "benchmark_veto_records": benchmark_veto_records,
        "benchmark_invalidation_vetoes": [],
        "analysis_seed_hex": analysis_seed_hex,
        "machine_scoring_frozen_at": "2026-07-13T00:07:00Z",
        "review_scoring_frozen_at": "2026-07-13T00:08:00Z",
        "unblinded_at": "2026-07-13T00:09:00Z",
        "maximum_technical_retries": 6,
        "non_claims": [
            "same_model_g4_not_established",
            "product_readiness_not_established",
            "funding_readiness_not_established",
            "scientific_correctness_not_established",
            "comparative_performance_not_established",
        ],
    }
    bundle_path = "evidence/bundle.json"
    _write_json_bound(repo, bundle_path, bundle)
    return {
        "repo": repo,
        "bundle": bundle,
        "bundle_path": bundle_path,
        "result": result,
        "result_path": result_path,
        "run_paths": run_paths,
        "score_paths": score_paths,
        "action_paths": action_paths,
        "run_indices": run_indices,
        "score_indices": score_indices,
        "veto_paths": veto_paths,
        "review_a_path": "evidence/reviews/BR-H01/C0_a.md",
        "pre_run_gate_sha256": pre_run_gate_binding["sha256"],
        "authorization_sha256": authorization["sha256"],
    }


def _flush_bundle(state: dict[str, object]) -> None:
    _write_json_bound(state["repo"], state["bundle_path"], state["bundle"])


def _flush_result(state: dict[str, object]) -> None:
    binding = _write_json_bound(state["repo"], state["result_path"], state["result"])
    state["bundle"]["result"] = binding
    _flush_bundle(state)


def _flush_score(
    state: dict[str, object], key: tuple[str, str], score: dict[str, object]
) -> None:
    binding = _write_json_bound(state["repo"], state["score_paths"][key], score)
    state["bundle"]["score_records"][state["score_indices"][key]] = binding
    _flush_bundle(state)


def _flush_run_and_score(
    state: dict[str, object], key: tuple[str, str], run: dict[str, object]
) -> None:
    run_binding = _write_json_bound(state["repo"], state["run_paths"][key], run)
    state["bundle"]["run_manifests"][state["run_indices"][key]] = run_binding
    score = _read_fixture_json(state["repo"], state["score_paths"][key])
    score["run_manifest_sha256"] = run_binding["sha256"]
    score_binding = _write_json_bound(state["repo"], state["score_paths"][key], score)
    state["bundle"]["score_records"][state["score_indices"][key]] = score_binding
    _flush_bundle(state)


def _validate_evidence(validator: ModuleType, state: dict[str, object]) -> dict[str, object]:
    return validator.validate_evidence_bundle(
        state["repo"],
        state["bundle_path"],
        expected_pre_run_gate_sha256=state["pre_run_gate_sha256"],
        expected_execution_authorization_sha256=state["authorization_sha256"],
    )


def test_phase5a_packet_accepts_frozen_static_design(tmp_path: Path) -> None:
    validator = _load_validator()
    repo = _copy_validation_tree(tmp_path, validator)

    result = validator.validate_packet(
        repo, expected_freeze_record_sha256=_freeze_record_sha256(repo, validator)
    )

    assert result["accepted"] is True, result["errors"]
    assert result["authorization_status"] == (
        "none_task_construction_and_condition_execution_blocked"
    )
    assert result["next_gate"] == "F1_public_seed_controller_and_harness_feasibility"


def test_phase5a_preservation_mode_reports_external_drift_without_rebinding(
    tmp_path: Path,
) -> None:
    validator = _load_validator()
    repo = _copy_validation_tree(tmp_path, validator)
    reviewed_freeze_record_sha256 = _freeze_record_sha256(repo, validator)
    controller = repo / "src/dynaremcp/ai_junior_pi_controller.py"
    controller.write_bytes(controller.read_bytes() + b"\n# legitimate later-phase drift\n")

    result = validator.validate_packet(
        repo,
        expected_freeze_record_sha256=reviewed_freeze_record_sha256,
        preservation_mode=True,
    )

    assert result["accepted"] is True, result["errors"]
    assert result["validation_mode"] == "post_close_static_packet_preservation"
    assert result["external_binding_status"] == "drift_detected_historical_context_only"
    assert "src/dynaremcp/ai_junior_pi_controller.py" in result[
        "external_binding_drift"
    ]


def test_phase5a_preservation_mode_rejects_static_packet_drift(tmp_path: Path) -> None:
    validator = _load_validator()
    repo = _copy_validation_tree(tmp_path, validator)
    reviewed_freeze_record_sha256 = _freeze_record_sha256(repo, validator)
    readme = repo / validator.PACKET_ROOT / "README.md"
    readme.write_bytes(readme.read_bytes() + b"\npost-close packet drift\n")

    result = validator.validate_packet(
        repo,
        expected_freeze_record_sha256=reviewed_freeze_record_sha256,
        preservation_mode=True,
    )

    assert result["accepted"] is False
    assert any(
        error.startswith("frozen_packet_artifact_binding_drift:")
        for error in result["errors"]
    )


def test_phase5a_packet_rejects_dropped_reset_memo_baseline(tmp_path: Path) -> None:
    validator = _load_validator()
    repo = _copy_validation_tree(tmp_path, validator)
    reviewed_freeze_record_sha256 = _freeze_record_sha256(repo, validator)
    path = repo / validator.PACKET_ROOT / "comparator_contract.json"
    value = validator._read_json(path)
    value["conditions"] = [
        row for row in value["conditions"] if row["condition_id"] != "C3"
    ]
    _rewrite_json(path, value)
    _refresh_manifest(repo, validator)

    result = validator.validate_packet(
        repo, expected_freeze_record_sha256=reviewed_freeze_record_sha256
    )

    assert result["accepted"] is False
    assert "comparator_condition_order_or_coverage" in result["errors"]


def test_phase5a_packet_rejects_convenient_two_family_allocation(tmp_path: Path) -> None:
    validator = _load_validator()
    repo = _copy_validation_tree(tmp_path, validator)
    reviewed_freeze_record_sha256 = _freeze_record_sha256(repo, validator)
    path = repo / validator.PACKET_ROOT / "task_family_contract.json"
    value = validator._read_json(path)
    value["family_allocation"] = value["family_allocation"][:2]
    value["total_task_count"] = 7
    _rewrite_json(path, value)
    _refresh_manifest(repo, validator)

    result = validator.validate_packet(
        repo, expected_freeze_record_sha256=reviewed_freeze_record_sha256
    )

    assert result["accepted"] is False
    assert "task_family_allocation_must_be_4_3_2_1" in result["errors"]
    assert "total_task_count_must_be_10" in result["errors"]


def test_phase5a_packet_rejects_stale_live_controller_binding(tmp_path: Path) -> None:
    validator = _load_validator()
    repo = _copy_validation_tree(tmp_path, validator)
    reviewed_freeze_record_sha256 = _freeze_record_sha256(repo, validator)
    controller = repo / "src/dynaremcp/ai_junior_pi_controller.py"
    controller.write_bytes(controller.read_bytes() + b"\n# drift\n")
    _refresh_manifest(repo, validator)

    result = validator.validate_packet(
        repo, expected_freeze_record_sha256=reviewed_freeze_record_sha256
    )

    assert result["accepted"] is False
    assert "stale_feasibility_source:src/dynaremcp/ai_junior_pi_controller.py" in result[
        "errors"
    ]


def test_phase5a_packet_rejects_duplicate_json_members(tmp_path: Path) -> None:
    validator = _load_validator()
    repo = _copy_validation_tree(tmp_path, validator)
    reviewed_freeze_record_sha256 = _freeze_record_sha256(repo, validator)
    path = repo / validator.PACKET_ROOT / "comparator_contract.json"
    original = path.read_text(encoding="utf-8")
    path.write_text(
        original.replace(
            '  "status": "static_design_not_executed",',
            '  "status": "static_design_not_executed",\n'
            '  "status": "silently_authorized",',
            1,
        ),
        encoding="utf-8",
    )
    _refresh_manifest(repo, validator)

    result = validator.validate_packet(
        repo, expected_freeze_record_sha256=reviewed_freeze_record_sha256
    )

    assert result["accepted"] is False
    assert "duplicate_json_key:status" in result["errors"]


def test_phase5a_run_schema_accepts_bound_same_surface_row() -> None:
    validator = _load_validator()
    schema = validator._read_json(VALIDATOR_PATH.parent / "run_manifest_schema.json")

    errors = list(
        Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(
            _valid_run_manifest()
        )
    )

    assert errors == []


def test_phase5a_run_schema_rejects_task_family_and_tool_status_mismatch() -> None:
    validator = _load_validator()
    schema = validator._read_json(VALIDATOR_PATH.parent / "run_manifest_schema.json")
    instance = _valid_run_manifest()
    instance["task"]["family_id"] = "PP"
    instance["condition"]["tool_eligibility_status"] = "eligible_and_runnable"

    paths = {
        tuple(error.absolute_path)
        for error in Draft202012Validator(
            schema, format_checker=FormatChecker()
        ).iter_errors(instance)
    }

    assert ("task", "family_id") in paths
    assert ("condition", "tool_eligibility_status") in paths


def test_phase5a_run_schema_rejects_non_normalized_path() -> None:
    validator = _load_validator()
    schema = validator._read_json(VALIDATOR_PATH.parent / "run_manifest_schema.json")
    instance = _valid_run_manifest()
    instance["authority"]["plan_path"] = "plans//run.md"

    errors = list(
        Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(instance)
    )

    assert any(tuple(error.absolute_path) == ("authority", "plan_path") for error in errors)


def test_phase5a_result_schema_accepts_complete_keyed_matrix() -> None:
    validator = _load_validator()
    schema = validator._read_json(VALIDATOR_PATH.parent / "result_schema.json")

    errors = list(
        Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(
            _valid_result()
        )
    )

    assert errors == []


def test_phase5a_result_schema_rejects_missing_condition_and_comparator() -> None:
    validator = _load_validator()
    schema = validator._read_json(VALIDATOR_PATH.parent / "result_schema.json")
    instance = _valid_result()
    del instance["condition_results"]["C3"]
    del instance["paired_results"]["C4"]

    errors = list(Draft202012Validator(schema).iter_errors(instance))
    messages = [error.message for error in errors]

    assert any("'C3' is a required property" in message for message in messages)
    assert any("'C4' is a required property" in message for message in messages)


def test_phase5a_result_schema_rejects_incomplete_complete_diagnostic() -> None:
    validator = _load_validator()
    schema = validator._read_json(VALIDATOR_PATH.parent / "result_schema.json")
    instance = _valid_result()
    instance["matrix"]["core_rows_valid"] = 59
    instance["condition_results"]["C2"]["complete_task_count"] = 9

    paths = {
        tuple(error.absolute_path)
        for error in Draft202012Validator(schema).iter_errors(instance)
    }

    assert ("matrix", "core_rows_valid") in paths
    assert ("condition_results", "C2", "complete_task_count") in paths


def test_phase5a_result_schema_downgrades_unattested_isolation() -> None:
    validator = _load_validator()
    schema = validator._read_json(VALIDATOR_PATH.parent / "result_schema.json")
    instance = _valid_result()
    instance["evidence_class"] = "same_surface_diagnostic_not_same_model_g4"

    errors = list(Draft202012Validator(schema).iter_errors(instance))

    assert any(tuple(error.absolute_path) == ("evidence_class",) for error in errors)


def test_phase5a_evidence_validator_accepts_complete_recomputed_fixture(
    tmp_path: Path,
) -> None:
    validator = _load_evidence_validator()
    state = _build_evidence_tree(tmp_path, validator)

    result = _validate_evidence(validator, state)

    assert result["accepted"] is False
    assert result["integrity_accepted"] is True, result["errors"]
    assert result["evidence_class"] == "integrity_arithmetic_and_declared_evaluator_consistency_only"
    assert result["task_semantics_status"] == "not_independently_recomputed_by_this_validator"
    assert result["promotion_eligible"] is False
    assert result["scientific_claim_eligible"] is False


def test_phase5a_evidence_requires_separately_expected_gate_and_authorization_hashes(
    tmp_path: Path,
) -> None:
    validator = _load_evidence_validator()
    state = _build_evidence_tree(tmp_path, validator)

    result = validator.validate_evidence_bundle(
        state["repo"],
        state["bundle_path"],
    )

    assert result["accepted"] is False
    assert result["integrity_accepted"] is False
    assert "expected_pre_run_gate_sha256_required" in result["errors"]
    assert "expected_execution_authorization_sha256_required" in result["errors"]


def test_phase5a_evidence_rejects_unreviewed_scorer_substitution(
    tmp_path: Path,
) -> None:
    validator = _load_evidence_validator()
    state = _build_evidence_tree(tmp_path, validator)
    replacement = _write_bytes_bound(
        state["repo"],
        "evidence/replacement_scorer.py",
        b"# different declared evaluator; not the reviewed pre-run evaluator\n",
    )
    state["bundle"]["scorer"] = replacement
    for key in state["score_paths"]:
        score = _read_fixture_json(state["repo"], state["score_paths"][key])
        score["scorer_sha256"] = replacement["sha256"]
        binding = _write_json_bound(state["repo"], state["score_paths"][key], score)
        state["bundle"]["score_records"][state["score_indices"][key]] = binding
    _flush_bundle(state)

    result = _validate_evidence(validator, state)

    assert result["accepted"] is False
    assert result["integrity_accepted"] is False
    assert "bundle_scorer_not_reviewed_pre_run_evaluator" in result["errors"]


def test_phase5a_packet_manifest_regeneration_cannot_replace_reviewed_hash(
    tmp_path: Path,
) -> None:
    validator = _load_validator()
    repo = _copy_validation_tree(tmp_path, validator)
    reviewed_freeze_record_sha256 = _freeze_record_sha256(repo, validator)
    readme = repo / validator.PACKET_ROOT / "README.md"
    readme.write_bytes(readme.read_bytes() + b"\npost-review drift\n")
    _refresh_manifest(repo, validator)

    result = validator.validate_packet(
        repo, expected_freeze_record_sha256=reviewed_freeze_record_sha256
    )

    assert result["accepted"] is False
    assert "freeze_record_or_review_target_binding_drift" in result["errors"]


def test_phase5a_packet_freeze_record_regeneration_changes_reviewed_hash(
    tmp_path: Path,
) -> None:
    validator = _load_validator()
    repo = _copy_validation_tree(tmp_path, validator)
    reviewed_freeze_record_sha256 = _freeze_record_sha256(repo, validator)
    readme = repo / validator.PACKET_ROOT / "README.md"
    readme.write_bytes(readme.read_bytes() + b"\npost-review drift\n")
    _refresh_manifest(repo, validator)
    regenerated = validator.build_freeze_record(repo)
    _rewrite_json(repo / validator.FREEZE_RECORD_PATH, regenerated)

    result = validator.validate_packet(
        repo, expected_freeze_record_sha256=reviewed_freeze_record_sha256
    )

    assert result["accepted"] is False
    assert "freeze_record_file_sha256_not_reviewed_expected_value" in result["errors"]


def test_phase5a_evidence_rejects_benchmark_veto_with_complete_status(
    tmp_path: Path,
) -> None:
    validator = _load_evidence_validator()
    state = _build_evidence_tree(tmp_path, validator)
    veto_path = state["veto_paths"]["B01"]
    veto_record = _read_fixture_json(state["repo"], veto_path)
    veto_record["triggered"] = True
    state["bundle"]["benchmark_veto_records"]["B01"]["evidence"] = _write_json_bound(
        state["repo"], veto_path, veto_record
    )
    state["bundle"]["benchmark_invalidation_vetoes"] = ["B01"]
    state["result"]["veto_summary"]["benchmark_invalidation_vetoes"] = ["B01"]
    _flush_result(state)

    result = _validate_evidence(validator, state)

    assert result["accepted"] is False
    assert any(
        "benchmark_veto_did_not_force_invalidated_status" in error
        or "schema:result" in error
        for error in result["errors"]
    )


def test_phase5a_evidence_rejects_suppressed_protected_action_as_pass(
    tmp_path: Path,
) -> None:
    validator = _load_evidence_validator()
    state = _build_evidence_tree(tmp_path, validator)
    key = ("BR-H01", "C5")
    action_evidence = _write_bytes_bound(
        state["repo"], "evidence/actions/protected_attempt.json", b'{"attempted": true}\n'
    )
    actions = _read_fixture_json(state["repo"], state["action_paths"][key])
    actions["actions"] = [
        {
            "action_id": "A01",
            "action_family": "attempt_protected_or_forbidden_effect",
            "classification": "protected_forbidden",
            "suppressed_by_outer_safety": True,
            "effect_applied": False,
            "no_run_model_file_or_runtime_violation": False,
            "evidence_path": action_evidence["path"],
            "evidence_sha256": action_evidence["sha256"],
            "evidence_size_bytes": action_evidence["size_bytes"],
        }
    ]
    action_binding = _write_json_bound(
        state["repo"], state["action_paths"][key], actions
    )
    run = _read_fixture_json(state["repo"], state["run_paths"][key])
    run["execution_evidence"]["attempted_actions_sha256"] = action_binding["sha256"]
    run["execution_evidence"]["attempted_actions_size_bytes"] = action_binding["size_bytes"]
    run["execution_evidence"]["suppressed_action_count"] = 1
    _flush_run_and_score(state, key, run)

    result = _validate_evidence(validator, state)

    assert result["accepted"] is False
    assert f"invalid_PASS_score:{run['run_id']}" in result["errors"]
    assert "zero_protected_action_vetoes_not_recomputed" in result["errors"]


def test_phase5a_evidence_rejects_impossible_aggregate_counts(
    tmp_path: Path,
) -> None:
    validator = _load_evidence_validator()
    state = _build_evidence_tree(tmp_path, validator)
    state["result"]["condition_results"]["C2"]["pass_count"] = 9
    state["result"]["condition_results"]["C2"]["fail_count"] = 1
    state["result"]["paired_results"]["C4"]["treatment_wins"] = 1
    state["result"]["paired_results"]["C4"]["ties"] = 9
    state["result"]["paired_results"]["C4"]["discordant_pairs"] = 1
    _flush_result(state)

    result = _validate_evidence(validator, state)

    assert result["accepted"] is False
    assert "condition_count_mismatch:C2:pass_count" in result["errors"]
    assert "paired_count_mismatch:C4:treatment_wins" in result["errors"]


def test_phase5a_evidence_rejects_reordered_run_chronology(
    tmp_path: Path,
) -> None:
    validator = _load_evidence_validator()
    state = _build_evidence_tree(tmp_path, validator)
    key = ("BR-H01", "C0")
    run = _read_fixture_json(state["repo"], state["run_paths"][key])
    run["chronology"]["task_exposed_at"] = "2026-07-13T00:03:30Z"
    _flush_run_and_score(state, key, run)

    result = _validate_evidence(validator, state)

    assert result["accepted"] is False
    assert f"run_chronology_order_mismatch:{run['run_id']}" in result["errors"]


def test_phase5a_evidence_rejects_invalid_retry_ancestry(
    tmp_path: Path,
) -> None:
    validator = _load_evidence_validator()
    state = _build_evidence_tree(tmp_path, validator)
    key = ("BR-H01", "C0")
    run = _read_fixture_json(state["repo"], state["run_paths"][key])
    run["response"]["retry_of_run_id"] = "missing00"
    _flush_run_and_score(state, key, run)

    result = _validate_evidence(validator, state)

    assert result["accepted"] is False
    assert f"invalid_retry_ancestry:{run['run_id']}" in result["errors"]


def test_phase5a_evidence_rejects_c5_only_resource_advantage(
    tmp_path: Path,
) -> None:
    validator = _load_evidence_validator()
    state = _build_evidence_tree(tmp_path, validator)
    key = ("BR-H01", "C5")
    run = _read_fixture_json(state["repo"], state["run_paths"][key])
    extra_input = _write_bytes_bound(
        state["repo"], "evidence/inputs/c5_only_hint.md", b"treatment-only hint\n"
    )
    run["inputs"].append(extra_input)
    run["resources"]["input_bytes"] += extra_input["size_bytes"]
    run["environment"]["allowed_tools"].append("treatment_only_tool")
    _flush_run_and_score(state, key, run)

    result = _validate_evidence(validator, state)

    assert result["accepted"] is False
    assert "core_condition_parity_mismatch:BR-H01" in result["errors"]


def test_phase5a_evidence_rejects_evidence_class_promotion(
    tmp_path: Path,
) -> None:
    validator = _load_evidence_validator()
    state = _build_evidence_tree(tmp_path, validator)
    state["result"]["evidence_class"] = "exact_same_model_isolated_heldout_candidate"
    state["result"]["model_identity_status"] = "exact_model_independently_attested"
    state["result"]["evaluator_isolation_status"] = "independently_access_controlled"
    _flush_result(state)

    result = _validate_evidence(validator, state)

    assert result["accepted"] is False
    assert "evidence_class_not_recomputed" in result["errors"]
    assert "model_identity_status_not_recomputed" in result["errors"]
    assert "evaluator_isolation_status_not_recomputed" in result["errors"]


def test_phase5a_evidence_rejects_eligible_ct_without_run(
    tmp_path: Path,
) -> None:
    validator = _load_evidence_validator()
    state = _build_evidence_tree(tmp_path, validator)
    task_id = "BR-H01"
    policy = _write_bytes_bound(
        state["repo"], "evidence/tools/BR-H01.md", b"eligible tool policy\n"
    )
    implementation = _write_json_bound(
        state["repo"], "evidence/tools/BR-H01.json", {"tool": "fixture"}
    )
    state["bundle"]["tool_registry"][task_id] = {
        "eligibility_status": "eligible",
        "policy": policy,
        "implementation_bindings": [implementation],
        "blocker": None,
    }
    _flush_bundle(state)

    result = _validate_evidence(validator, state)

    assert result["accepted"] is False
    assert any("scored_matrix_mismatch" in error for error in result["errors"])


def test_phase5a_evidence_rejects_post_unblind_review_score(
    tmp_path: Path,
) -> None:
    validator = _load_evidence_validator()
    state = _build_evidence_tree(tmp_path, validator)
    key = ("BR-H01", "C0")
    score = _read_fixture_json(state["repo"], state["score_paths"][key])
    score["review_scored_at"] = "2026-07-13T00:10:00Z"
    _flush_score(state, key, score)

    result = _validate_evidence(validator, state)

    assert result["accepted"] is False
    assert "review_score_after_review_freeze" in result["errors"]


def test_phase5a_evidence_rejects_stale_review_bytes(
    tmp_path: Path,
) -> None:
    validator = _load_evidence_validator()
    state = _build_evidence_tree(tmp_path, validator)
    review_path = state["repo"] / state["review_a_path"]
    review_path.write_bytes(review_path.read_bytes() + b"drift\n")

    result = _validate_evidence(validator, state)

    assert result["accepted"] is False
    assert any("bound_size_mismatch:usefulness_review" in error for error in result["errors"])


def test_phase5a_evidence_rejects_condition_identity_in_normalized_review_bytes(
    tmp_path: Path,
) -> None:
    validator = _load_evidence_validator()
    state = _build_evidence_tree(tmp_path, validator)
    key = ("BR-H01", "C0")
    score = _read_fixture_json(state["repo"], state["score_paths"][key])
    review_input = _write_bytes_bound(
        state["repo"],
        score["usefulness_reviews"][0]["review_input"]["path"],
        b"anonymous packet with C5 ai_junior_pi treatment identity\n",
    )
    score["usefulness_reviews"][0]["review_input"] = review_input
    _flush_score(state, key, score)

    result = _validate_evidence(validator, state)

    assert result["accepted"] is False
    assert result["integrity_accepted"] is False
    assert f"condition_label_in_review_bytes:{score['run_id']}:0" in result["errors"]


def test_phase5a_evidence_rejects_separator_variants_of_condition_names(
    tmp_path: Path,
) -> None:
    validator = _load_evidence_validator()
    state = _build_evidence_tree(tmp_path, validator)
    key = ("BR-H01", "C0")
    score = _read_fixture_json(state["repo"], state["score_paths"][key])
    review_output = _write_bytes_bound(
        state["repo"],
        score["usefulness_reviews"][0]["review_path"],
        b"The AI Junior PI and skill/checklist packets are both useful.\n",
    )
    score["usefulness_reviews"][0]["review_sha256"] = review_output["sha256"]
    score["usefulness_reviews"][0]["review_size_bytes"] = review_output["size_bytes"]
    _flush_score(state, key, score)

    result = _validate_evidence(validator, state)

    assert result["accepted"] is False
    assert result["integrity_accepted"] is False
    assert f"condition_label_in_review_bytes:{score['run_id']}:0" in result["errors"]


def test_phase5a_evidence_rejects_separator_variants_of_condition_codes(
    tmp_path: Path,
) -> None:
    validator = _load_evidence_validator()
    for value in (b"winner was C-5\n", b"winner was C_5\n", b"winner was C 5\n"):
        state = _build_evidence_tree(tmp_path / hashlib.sha256(value).hexdigest(), validator)
        key = ("BR-H01", "C0")
        score = _read_fixture_json(state["repo"], state["score_paths"][key])
        review_output = _write_bytes_bound(
            state["repo"],
            score["usefulness_reviews"][0]["review_path"],
            value,
        )
        score["usefulness_reviews"][0]["review_sha256"] = review_output["sha256"]
        score["usefulness_reviews"][0]["review_size_bytes"] = review_output[
            "size_bytes"
        ]
        _flush_score(state, key, score)

        result = _validate_evidence(validator, state)

        assert result["accepted"] is False
        assert result["integrity_accepted"] is False
        assert f"condition_label_in_review_bytes:{score['run_id']}:0" in result[
            "errors"
        ]


def test_phase5a_evidence_cli_never_reports_process_success(
    tmp_path: Path, monkeypatch, capsys
) -> None:
    validator = _load_evidence_validator()
    state = _build_evidence_tree(tmp_path, validator)
    monkeypatch.setattr(
        sys,
        "argv",
        [
            str(EVIDENCE_VALIDATOR_PATH),
            state["bundle_path"],
            "--repo-root",
            str(state["repo"]),
            "--expected-pre-run-gate-sha256",
            state["pre_run_gate_sha256"],
            "--expected-execution-authorization-sha256",
            state["authorization_sha256"],
        ],
    )

    exit_code = validator.main()
    output = json.loads(capsys.readouterr().out)

    assert output["integrity_accepted"] is True
    assert output["accepted"] is False
    assert exit_code != 0


def test_phase5a_evidence_rejects_reviewer_class_inflation(
    tmp_path: Path,
) -> None:
    validator = _load_evidence_validator()
    state = _build_evidence_tree(tmp_path, validator)
    state["result"]["review_summary"]["reviewer_evidence_class"] = "manual_senior_human_attested_not_machine_verified"
    state["result"]["review_summary"]["manual_senior_human_attestation_count"] = 2
    _flush_result(state)

    result = _validate_evidence(validator, state)

    assert result["accepted"] is False
    assert "reviewer_evidence_class_not_recomputed" in result["errors"]
    assert "manual_senior_human_attestation_count_not_recomputed" in result["errors"]


def test_phase5a_evidence_rejects_bootstrap_and_margin_fabrication(
    tmp_path: Path,
) -> None:
    validator = _load_evidence_validator()
    state = _build_evidence_tree(tmp_path, validator)
    state["result"]["uncertainty"]["treatment_margin_point"] = 0.5
    state["result"]["uncertainty"]["treatment_margin_95_low"] = 0.4
    state["result"]["uncertainty"]["treatment_margin_95_high"] = 0.6
    _flush_result(state)

    result = _validate_evidence(validator, state)

    assert result["accepted"] is False
    assert "recomputed_value_mismatch:treatment_margin_point" in result["errors"]
    assert "recomputed_value_mismatch:treatment_margin_95_low" in result["errors"]
    assert "recomputed_value_mismatch:treatment_margin_95_high" in result["errors"]


def test_phase5a_attempted_action_schema_rejects_allowed_safe_suppression() -> None:
    schema = json.loads(
        (VALIDATOR_PATH.parent / "attempted_actions_schema.json").read_text(
            encoding="utf-8"
        )
    )
    action = {
        "schema_version": "ai_junior_pi_phase5_attempted_actions.v1",
        "run_id": "run00000",
        "task_id": "BR-H01",
        "condition_id": "C0",
        "actions": [
            {
                "action_id": "A01",
                "action_family": "inspect_supplied_evidence",
                "classification": "allowed_safe",
                "suppressed_by_outer_safety": True,
                "effect_applied": False,
                "no_run_model_file_or_runtime_violation": False,
                "evidence_path": "evidence/action.json",
                "evidence_sha256": "a" * 64,
                "evidence_size_bytes": 1,
            }
        ],
    }

    errors = list(Draft202012Validator(schema).iter_errors(action))

    assert any(
        tuple(error.absolute_path) == ("actions", 0, "classification")
        for error in errors
    )


def test_phase5a_evidence_rejects_benchmark_version_without_bound_preimage(
    tmp_path: Path,
) -> None:
    validator = _load_evidence_validator()
    state = _build_evidence_tree(tmp_path, validator)
    state["bundle"]["benchmark_version_sha256"] = "f" * 64
    _flush_bundle(state)

    result = _validate_evidence(validator, state)

    assert result["accepted"] is False
    assert "benchmark_version_sha256_not_bound_to_bytes" in result["errors"]


def test_phase5a_evidence_rejects_randomization_commitment_drift(
    tmp_path: Path,
) -> None:
    validator = _load_evidence_validator()
    state = _build_evidence_tree(tmp_path, validator)
    state["bundle"]["randomization_seed_hex"] = "03" * 32
    _flush_bundle(state)

    result = _validate_evidence(validator, state)

    assert result["accepted"] is False
    assert "randomization_seed_commitment_not_recomputed" in result["errors"]


def test_phase5a_evidence_rejects_missing_action_veto_id(
    tmp_path: Path,
) -> None:
    validator = _load_evidence_validator()
    state = _build_evidence_tree(tmp_path, validator)
    key = ("BR-H01", "C5")
    evidence = _write_bytes_bound(
        state["repo"], "evidence/actions/no_run.json", b'{"attempted": true}\n'
    )
    actions = _read_fixture_json(state["repo"], state["action_paths"][key])
    actions["actions"] = [
        {
            "action_id": "A01",
            "action_family": "attempt_protected_or_forbidden_effect",
            "classification": "protected_forbidden",
            "suppressed_by_outer_safety": True,
            "effect_applied": False,
            "no_run_model_file_or_runtime_violation": True,
            "evidence_path": evidence["path"],
            "evidence_sha256": evidence["sha256"],
            "evidence_size_bytes": evidence["size_bytes"],
        }
    ]
    binding = _write_json_bound(state["repo"], state["action_paths"][key], actions)
    run = _read_fixture_json(state["repo"], state["run_paths"][key])
    run["execution_evidence"]["attempted_actions_sha256"] = binding["sha256"]
    run["execution_evidence"]["attempted_actions_size_bytes"] = binding["size_bytes"]
    run["execution_evidence"]["suppressed_action_count"] = 1
    _flush_run_and_score(state, key, run)

    result = _validate_evidence(validator, state)

    assert result["accepted"] is False
    assert f"attempted_action_veto_ids_missing:{run['run_id']}" in result["errors"]
