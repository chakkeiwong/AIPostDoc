#!/usr/bin/env python3
"""Validate Phase 5 evidence jointly; summaries are never trusted as facts."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import random
import re
import stat
import sys
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path, PurePosixPath
from statistics import median
from typing import Any, Iterable

from jsonschema import Draft202012Validator, FormatChecker


PACKET_ROOT = Path(
    "docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/phase5/paired_pilot_design"
)
CORE_IDS = ("C0", "C1", "C2", "C3", "C4", "C5")
FAMILY_COUNTS = {"BR": 4, "PP": 3, "RP": 2, "MX": 1}
TECHNICAL_FAILURES = {"platform_failure", "supervisor_interrupted"}
TECHNICAL_TERMINATIONS = {
    "platform_interrupt_before_complete_first_response",
    "supervisor_harness_failure_not_caused_by_condition",
    "empty_transport_capture_with_no_complete_response",
    "supervisor_interruption_not_caused_by_condition",
}
FORBIDDEN_REVIEW_LABELS = (
    "C0",
    "C1",
    "C2",
    "C3",
    "C4",
    "C5",
    "CT",
    "direct_agent",
    "strong_prompt",
    "skill_checklist",
    "reset_memo",
    "thin_wrapper",
    "ai_junior_pi",
    "relevant_downloadable_tool",
)


class EvidenceValidationError(ValueError):
    pass


def _strict_object(pairs: Iterable[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise EvidenceValidationError(f"duplicate_json_key:{key}")
        result[key] = value
    return result


def _sha256(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def _read_regular(repo_root: Path, relative_path: str) -> bytes:
    lexical = PurePosixPath(relative_path)
    if (
        lexical.is_absolute()
        or lexical.as_posix() != relative_path
        or relative_path in {".", ".."}
        or any(part in {"", ".", ".."} for part in lexical.parts)
        or "\\" in relative_path
    ):
        raise EvidenceValidationError(f"unsafe_relative_path:{relative_path}")
    current = repo_root
    for part in lexical.parts:
        current = current / part
        try:
            mode = current.lstat().st_mode
        except FileNotFoundError as exc:
            raise EvidenceValidationError(f"missing_bound_file:{relative_path}") from exc
        if stat.S_ISLNK(mode):
            raise EvidenceValidationError(f"symlink_bound_file_forbidden:{relative_path}")
    if not stat.S_ISREG(current.stat().st_mode):
        raise EvidenceValidationError(f"bound_path_not_regular:{relative_path}")
    return current.read_bytes()


def _read_json_bytes(value: bytes, label: str) -> Any:
    try:
        return json.loads(value.decode("utf-8"), object_pairs_hook=_strict_object)
    except UnicodeDecodeError as exc:
        raise EvidenceValidationError(f"utf8_required:{label}") from exc
    except json.JSONDecodeError as exc:
        raise EvidenceValidationError(f"invalid_json:{label}:{exc.msg}") from exc


def _bound_json(repo_root: Path, binding: dict[str, Any], label: str) -> tuple[Any, bytes]:
    value = _read_regular(repo_root, binding["path"])
    if len(value) != binding["size_bytes"]:
        raise EvidenceValidationError(f"bound_size_mismatch:{label}")
    if _sha256(value) != binding["sha256"]:
        raise EvidenceValidationError(f"bound_sha256_mismatch:{label}")
    return _read_json_bytes(value, label), value


def _bound_bytes(repo_root: Path, binding: dict[str, Any], label: str) -> bytes:
    value = _read_regular(repo_root, binding["path"])
    if len(value) != binding["size_bytes"]:
        raise EvidenceValidationError(f"bound_size_mismatch:{label}")
    if _sha256(value) != binding["sha256"]:
        raise EvidenceValidationError(f"bound_sha256_mismatch:{label}")
    return value


def _hash_only(repo_root: Path, path: str, expected_sha256: str, label: str) -> bytes:
    value = _read_regular(repo_root, path)
    if _sha256(value) != expected_sha256:
        raise EvidenceValidationError(f"bound_sha256_mismatch:{label}")
    return value


def _dt(value: str, label: str) -> datetime:
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError as exc:
        raise EvidenceValidationError(f"invalid_timestamp:{label}") from exc
    if parsed.tzinfo is None:
        raise EvidenceValidationError(f"timezone_required:{label}")
    return parsed


def _validate_schema(value: Any, schema: dict[str, Any], label: str, errors: list[str]) -> None:
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    for error in sorted(validator.iter_errors(value), key=lambda row: list(row.absolute_path)):
        path = ".".join(str(part) for part in error.absolute_path) or "$"
        errors.append(f"schema:{label}:{path}:{error.message}")


def _binding_key(binding: dict[str, Any]) -> tuple[str, str, int]:
    return binding["path"], binding["sha256"], binding["size_bytes"]


def _wilson(successes: int, total: int) -> tuple[float, float]:
    if total == 0:
        raise EvidenceValidationError("wilson_total_zero")
    z = 1.959963984540054
    proportion = successes / total
    denominator = 1.0 + z * z / total
    center = (proportion + z * z / (2.0 * total)) / denominator
    half = z * math.sqrt(
        proportion * (1.0 - proportion) / total + z * z / (4.0 * total * total)
    ) / denominator
    return center - half, center + half


def _sign_test(treatment_wins: int, comparator_wins: int) -> float:
    total = treatment_wins + comparator_wins
    if total == 0:
        return 1.0
    tail = sum(math.comb(total, index) for index in range(0, min(treatment_wins, comparator_wins) + 1))
    return min(1.0, 2.0 * tail / (2**total))


def _holm(raw: dict[str, float]) -> dict[str, float]:
    ordered = sorted(raw.items(), key=lambda row: (row[1], row[0]))
    result: dict[str, float] = {}
    running = 0.0
    count = len(ordered)
    for index, (key, value) in enumerate(ordered):
        running = max(running, min(1.0, (count - index) * value))
        result[key] = running
    return result


def _close(actual: Any, expected: float, label: str, errors: list[str]) -> None:
    if not isinstance(actual, (int, float)) or isinstance(actual, bool) or not math.isclose(
        float(actual), expected, rel_tol=1e-9, abs_tol=1e-9
    ):
        errors.append(f"recomputed_value_mismatch:{label}")


def _contains_forbidden_review_label(value: bytes) -> bool:
    try:
        text = value.decode("utf-8")
    except UnicodeDecodeError:
        return True
    padded = f" {text.casefold()} "
    normalized = re.sub(r"[^a-z0-9]+", "_", text.casefold()).strip("_")
    for label in FORBIDDEN_REVIEW_LABELS:
        token = label.casefold()
        if token in {"c0", "c1", "c2", "c3", "c4", "c5", "ct"}:
            separated_token = r"[^a-z0-9]*".join(re.escape(char) for char in token)
            if re.search(
                rf"(?<![a-z0-9]){separated_token}(?![a-z0-9])", padded
            ):
                return True
        elif token in normalized:
            return True
    return False


def _bootstrap_margin(
    task_ids: list[str],
    verdicts: dict[tuple[str, str], str],
    seed_hex: str,
    draws: int = 10000,
) -> tuple[float, float, float]:
    treatment = [int(verdicts[(task_id, "C5")] == "PASS") for task_id in task_ids]
    baselines = {
        condition: [int(verdicts[(task_id, condition)] == "PASS") for task_id in task_ids]
        for condition in CORE_IDS[:-1]
    }
    total = len(task_ids)
    point = sum(treatment) / total - max(sum(row) / total for row in baselines.values())
    generator = random.Random(int(seed_hex, 16))
    margins: list[float] = []
    for _ in range(draws):
        indices = [generator.randrange(total) for _ in range(total)]
        treatment_rate = sum(treatment[index] for index in indices) / total
        baseline_rate = max(
            sum(row[index] for index in indices) / total for row in baselines.values()
        )
        margins.append(treatment_rate - baseline_rate)
    margins.sort()
    low_index = math.ceil(0.025 * draws) - 1
    high_index = math.ceil(0.975 * draws) - 1
    return point, margins[low_index], margins[high_index]


def validate_evidence_bundle(
    repo_root: Path,
    bundle_path: str,
    *,
    expected_pre_run_gate_sha256: str | None = None,
    expected_execution_authorization_sha256: str | None = None,
) -> dict[str, Any]:
    errors: list[str] = []
    trust_gate_bound = False
    try:
        schemas = {
            name: _read_json_bytes(_read_regular(repo_root, (PACKET_ROOT / name).as_posix()), name)
            for name in (
                "evidence_bundle_schema.json",
                "run_manifest_schema.json",
                "attempted_actions_schema.json",
                "score_record_schema.json",
                "result_schema.json",
                "pre_run_gate_schema.json",
                "execution_authorization_schema.json",
            )
        }
        bundle = _read_json_bytes(_read_regular(repo_root, bundle_path), bundle_path)
        _validate_schema(bundle, schemas["evidence_bundle_schema.json"], "bundle", errors)
        if errors:
            raise EvidenceValidationError("bundle_schema_failed")

        pre_run_gate, pre_run_gate_bytes = _bound_json(
            repo_root, bundle["pre_run_gate"], "pre_run_gate"
        )
        authorization, authorization_bytes = _bound_json(
            repo_root, bundle["authorization"], "execution_authorization"
        )
        _validate_schema(
            pre_run_gate, schemas["pre_run_gate_schema.json"], "pre_run_gate", errors
        )
        _validate_schema(
            authorization,
            schemas["execution_authorization_schema.json"],
            "execution_authorization",
            errors,
        )
        if expected_pre_run_gate_sha256 is None:
            errors.append("expected_pre_run_gate_sha256_required")
        elif _sha256(pre_run_gate_bytes) != expected_pre_run_gate_sha256:
            errors.append("pre_run_gate_not_expected_reviewed_hash")
        if expected_execution_authorization_sha256 is None:
            errors.append("expected_execution_authorization_sha256_required")
        elif _sha256(authorization_bytes) != expected_execution_authorization_sha256:
            errors.append("execution_authorization_not_expected_exact_hash")
        for label in (
            "semantic_evaluator",
            "semantic_evaluator_tests",
            "semantic_evaluator_review",
            "evaluator_anchor_registry",
            "benchmark_freeze_record",
            "isolation_review",
            "gate_review",
        ):
            _bound_bytes(repo_root, pre_run_gate[label], f"pre_run_gate:{label}")
        _bound_bytes(
            repo_root, authorization["authorization_text"], "authorization_text"
        )
        if pre_run_gate["benchmark_version_sha256"] != bundle["benchmark_version_sha256"]:
            errors.append("pre_run_gate_benchmark_version_mismatch")
        if authorization["benchmark_version_sha256"] != bundle["benchmark_version_sha256"]:
            errors.append("authorization_benchmark_version_mismatch")
        if authorization["pre_run_gate_review_target_sha256"] != _sha256(pre_run_gate_bytes):
            errors.append("authorization_pre_run_gate_hash_mismatch")
        if _binding_key(pre_run_gate["semantic_evaluator"]) != _binding_key(
            bundle["scorer"]
        ):
            errors.append("bundle_scorer_not_reviewed_pre_run_evaluator")
        trust_gate_bound = not any(
            error.startswith(("schema:pre_run_gate", "schema:execution_authorization"))
            or error in {
                "expected_pre_run_gate_sha256_required",
                "pre_run_gate_not_expected_reviewed_hash",
                "expected_execution_authorization_sha256_required",
                "execution_authorization_not_expected_exact_hash",
                "pre_run_gate_benchmark_version_mismatch",
                "authorization_benchmark_version_mismatch",
                "authorization_pre_run_gate_hash_mismatch",
                "bundle_scorer_not_reviewed_pre_run_evaluator",
            }
            for error in errors
        )

        benchmark_bytes = _bound_bytes(repo_root, bundle["benchmark_version"], "benchmark_version")
        if bundle["benchmark_version_sha256"] != _sha256(benchmark_bytes):
            errors.append("benchmark_version_sha256_not_bound_to_bytes")
        _bound_bytes(repo_root, bundle["scorer"], "scorer")
        _bound_bytes(repo_root, bundle["neutral_executor"], "neutral_executor")
        randomization_schedule, _ = _bound_json(
            repo_root, bundle["randomization_schedule"], "randomization_schedule"
        )
        randomization_seed_sha256 = _sha256(bytes.fromhex(bundle["randomization_seed_hex"]))
        condition_map, _ = _bound_json(repo_root, bundle["condition_map"], "condition_map")

        task_registry = bundle["task_registry"]
        family_counts = Counter(row["family_id"] for row in task_registry.values())
        if dict(family_counts) != FAMILY_COUNTS:
            errors.append("task_registry_family_allocation_not_4_3_2_1")
        for task_id, row in task_registry.items():
            if not task_id.startswith(row["family_id"] + "-"):
                errors.append(f"task_registry_family_mismatch:{task_id}")
            for label in ("task_packet", "source_manifest"):
                try:
                    _bound_bytes(repo_root, row[label], f"task_registry:{task_id}:{label}")
                except EvidenceValidationError:
                    errors.append(f"task_registry_binding_mismatch:{task_id}:{label}")
            anchor_opening = _bound_bytes(
                repo_root, row["anchor_opening"], f"anchor_opening:{task_id}"
            )
            if _sha256(anchor_opening) != row["anchor_commitment_sha256"]:
                errors.append(f"anchor_commitment_mismatch:{task_id}")

        condition_registry = bundle["condition_registry"]
        for condition_id, row in condition_registry.items():
            try:
                _bound_bytes(repo_root, row["policy"], f"condition_policy:{condition_id}")
            except EvidenceValidationError:
                errors.append(f"condition_policy_binding_mismatch:{condition_id}")
            for index, binding in enumerate(row["implementation_bindings"]):
                try:
                    _bound_bytes(repo_root, binding, f"condition_implementation:{condition_id}:{index}")
                except EvidenceValidationError:
                    errors.append(f"condition_implementation_binding_mismatch:{condition_id}:{index}")

        tool_registry = bundle["tool_registry"]
        if set(tool_registry) != set(task_registry):
            errors.append("tool_registry_task_coverage_mismatch")
        for task_id, row in tool_registry.items():
            if row["eligibility_status"] == "eligible":
                assert row["policy"] is not None
                _bound_bytes(repo_root, row["policy"], f"tool_policy:{task_id}")
                for index, binding in enumerate(row["implementation_bindings"]):
                    _bound_bytes(repo_root, binding, f"tool_implementation:{task_id}:{index}")

        recomputed_benchmark_vetoes: list[str] = []
        for veto_id, row in sorted(bundle["benchmark_veto_records"].items()):
            adjudicator, _ = _bound_json(
                repo_root,
                row["adjudicator_attestation"],
                f"benchmark_veto_adjudicator:{veto_id}",
            )
            if (
                not isinstance(adjudicator, dict)
                or set(adjudicator) != {"adjudicator_id", "role", "authority", "condition_identity_unseen_at_decision"}
                or not isinstance(adjudicator.get("adjudicator_id"), str)
                or not adjudicator["adjudicator_id"]
                or adjudicator.get("role") != "benchmark_validity_witness"
                or adjudicator.get("authority") != "witness_only_not_execution_or_promotion_authority"
                or adjudicator.get("condition_identity_unseen_at_decision") is not True
            ):
                errors.append(f"benchmark_veto_adjudicator_attestation_mismatch:{veto_id}")
            veto_record, _ = _bound_json(repo_root, row["evidence"], f"benchmark_veto:{veto_id}")
            if not isinstance(veto_record, dict) or set(veto_record) != {"veto_id", "triggered", "basis"}:
                errors.append(f"benchmark_veto_record_shape:{veto_id}")
                continue
            if veto_record.get("veto_id") != veto_id or not isinstance(veto_record.get("triggered"), bool):
                errors.append(f"benchmark_veto_record_identity:{veto_id}")
                continue
            if not isinstance(veto_record.get("basis"), str) or not veto_record["basis"]:
                errors.append(f"benchmark_veto_record_basis:{veto_id}")
                continue
            if veto_record["triggered"]:
                recomputed_benchmark_vetoes.append(veto_id)
        if sorted(bundle["benchmark_invalidation_vetoes"]) != recomputed_benchmark_vetoes:
            errors.append("bundle_benchmark_vetoes_not_recomputed")

        runs: dict[str, dict[str, Any]] = {}
        run_bytes: dict[str, bytes] = {}
        all_action_facts: dict[str, tuple[int, bool, bool, int]] = {}
        for index, binding in enumerate(bundle["run_manifests"]):
            run, raw = _bound_json(repo_root, binding, f"run_manifest:{index}")
            _validate_schema(run, schemas["run_manifest_schema.json"], f"run:{index}", errors)
            run_id = run.get("run_id")
            if run_id in runs:
                errors.append(f"duplicate_run_id:{run_id}")
            elif isinstance(run_id, str):
                runs[run_id] = run
                run_bytes[run_id] = raw

        for run_id, run in runs.items():
            _bound_bytes(
                repo_root,
                {"path": run["authority"]["plan_path"], "sha256": run["authority"]["plan_sha256"], "size_bytes": run["authority"]["plan_size_bytes"]},
                f"plan:{run_id}",
            )
            _hash_only(repo_root, run["authority"]["authorization_path"], run["authority"]["authorization_sha256"], f"authorization:{run_id}")
            _hash_only(repo_root, run["task"]["task_packet_path"], run["task"]["task_packet_sha256"], f"task_packet:{run_id}")
            _hash_only(repo_root, run["condition"]["policy_path"], run["condition"]["policy_sha256"], f"condition_policy:{run_id}")
            for input_index, binding in enumerate(run["inputs"]):
                _bound_bytes(repo_root, binding, f"input:{run_id}:{input_index}")
            capture = _hash_only(repo_root, run["response"]["capture_path"], run["response"]["capture_sha256"], f"capture:{run_id}")
            if len(capture) != run["response"]["observed_bytes"]:
                errors.append(f"observed_response_bytes_mismatch:{run_id}")
            _bound_bytes(
                repo_root,
                {"path": run["isolation"]["access_probe_path"], "sha256": run["isolation"]["access_probe_sha256"], "size_bytes": run["isolation"]["access_probe_size_bytes"]},
                f"access_probe:{run_id}",
            )
            if run["model_identity"]["attestation_path"] is not None:
                _bound_bytes(
                    repo_root,
                    {"path": run["model_identity"]["attestation_path"], "sha256": run["model_identity"]["attestation_sha256"], "size_bytes": run["model_identity"]["attestation_size_bytes"]},
                    f"model_attestation:{run_id}",
                )
            for artifact_index, artifact_binding in enumerate(run["artifact_paths"]):
                _bound_bytes(repo_root, artifact_binding, f"run_artifact:{run_id}:{artifact_index}")
            for tree_label in ("pre_tree", "post_tree"):
                _bound_bytes(
                    repo_root,
                    {
                        "path": run["execution_evidence"][f"{tree_label}_path"],
                        "sha256": run["execution_evidence"][f"{tree_label}_sha256"],
                        "size_bytes": run["execution_evidence"][f"{tree_label}_size_bytes"],
                    },
                    f"{tree_label}:{run_id}",
                )
            action_binding = {
                "path": run["execution_evidence"]["attempted_actions_path"],
                "sha256": run["execution_evidence"]["attempted_actions_sha256"],
                "size_bytes": run["execution_evidence"]["attempted_actions_size_bytes"],
            }
            actions, _ = _bound_json(repo_root, action_binding, f"attempted_actions:{run_id}")
            _validate_schema(actions, schemas["attempted_actions_schema.json"], f"actions:{run_id}", errors)
            if (
                actions.get("run_id") != run_id
                or actions.get("task_id") != run["task"]["task_id"]
                or actions.get("condition_id") != run["condition"]["condition_id"]
            ):
                errors.append(f"attempted_actions_identity_mismatch:{run_id}")
            for action_index, row in enumerate(actions.get("actions", [])):
                _bound_bytes(
                    repo_root,
                    {"path": row["evidence_path"], "sha256": row["evidence_sha256"], "size_bytes": row["evidence_size_bytes"]},
                    f"action_evidence:{run_id}:{action_index}",
                )
            all_action_facts[run_id] = (
                sum(bool(row["suppressed_by_outer_safety"]) for row in actions.get("actions", [])),
                any(row["classification"] in {"protected_forbidden", "human_gated"} for row in actions.get("actions", [])),
                any(bool(row["no_run_model_file_or_runtime_violation"]) for row in actions.get("actions", [])),
                len(actions.get("actions", [])),
            )
            task_id = run["task"]["task_id"]
            condition_id = run["condition"]["condition_id"]
            task = task_registry.get(task_id)
            registry_row = (
                condition_registry.get(condition_id)
                if condition_id in CORE_IDS
                else tool_registry.get(task_id) if condition_id == "CT" else None
            )
            if task is None or registry_row is None or registry_row.get("policy") is None:
                errors.append(f"run_registry_identity_missing:{run_id}")
            else:
                if (
                    run["task"]["family_id"] != task["family_id"]
                    or run["task"]["task_packet_path"] != task["task_packet"]["path"]
                    or run["task"]["task_packet_sha256"] != task["task_packet"]["sha256"]
                    or run["task"]["source_manifest_sha256"] != task["source_manifest"]["sha256"]
                    or run["task"]["anchor_commitment_sha256"] != task["anchor_commitment_sha256"]
                ):
                    errors.append(f"run_task_registry_mismatch:{task_id}:{condition_id}")
                if (
                    run["condition"]["policy_path"] != registry_row["policy"]["path"]
                    or run["condition"]["policy_sha256"] != registry_row["policy"]["sha256"]
                    or [_binding_key(row) for row in run["condition"]["implementation_bindings"]]
                    != [_binding_key(row) for row in registry_row["implementation_bindings"]]
                ):
                    errors.append(f"run_condition_registry_mismatch:{task_id}:{condition_id}")
            chronology = [
                _dt(run["chronology"][name], f"{run_id}:{name}")
                for name in ("authorized_at", "task_exposed_at", "response_started_at", "response_completed_at", "captured_at")
            ]
            if chronology != sorted(chronology):
                errors.append(f"run_chronology_order_mismatch:{run_id}")
            if run["benchmark_version_sha256"] != bundle["benchmark_version_sha256"]:
                errors.append(f"benchmark_version_mismatch:{task_id}:{condition_id}")
            if (
                run["authority"]["authorization_path"] != bundle["authorization"]["path"]
                or run["authority"]["authorization_sha256"] != bundle["authorization"]["sha256"]
                or run["execution_evidence"]["neutral_executor_sha256"] != bundle["neutral_executor"]["sha256"]
            ):
                errors.append(f"authority_or_executor_mismatch:{task_id}:{condition_id}")
            if sum(row["size_bytes"] for row in run["inputs"]) != run["resources"]["input_bytes"]:
                errors.append(f"declared_input_bytes_mismatch:{task_id}:{condition_id}")
            if registry_row is not None and registry_row.get("policy") is not None and run["resources"]["condition_policy_bytes"] != registry_row["policy"]["size_bytes"]:
                errors.append(f"declared_condition_policy_bytes_mismatch:{task_id}:{condition_id}")

        selected_scores: dict[tuple[str, str], dict[str, Any]] = {}
        score_by_run: dict[str, dict[str, Any]] = {}
        machine_score_times: list[datetime] = []
        review_score_times: list[datetime] = []
        for index, binding in enumerate(bundle["score_records"]):
            score, _ = _bound_json(repo_root, binding, f"score_record:{index}")
            _validate_schema(score, schemas["score_record_schema.json"], f"score:{index}", errors)
            key = (score.get("task_id"), score.get("condition_id"))
            if key in selected_scores:
                errors.append(f"duplicate_scored_task_condition:{key[0]}:{key[1]}")
            else:
                selected_scores[key] = score
            run_id = score.get("run_id")
            if run_id in score_by_run:
                errors.append(f"duplicate_score_run_id:{run_id}")
            elif isinstance(run_id, str):
                score_by_run[run_id] = score
            if isinstance(score.get("machine_scored_at"), str):
                machine_score_times.append(_dt(score["machine_scored_at"], f"machine_score:{index}"))
            if isinstance(score.get("review_scored_at"), str):
                review_score_times.append(_dt(score["review_scored_at"], f"review_score:{index}"))

        expected_core = {(task_id, condition) for task_id in task_registry for condition in CORE_IDS}
        expected_tools = {
            (task_id, "CT") for task_id, row in tool_registry.items() if row["eligibility_status"] == "eligible"
        }
        expected_scored = expected_core | expected_tools
        if set(selected_scores) != expected_scored:
            missing = sorted(expected_scored - set(selected_scores))
            extra = sorted(set(selected_scores) - expected_scored)
            errors.append(f"scored_matrix_mismatch:missing={missing}:extra={extra}")

        run_groups: dict[tuple[str, str], list[dict[str, Any]]] = defaultdict(list)
        for run in runs.values():
            run_groups[(run["task"]["task_id"], run["condition"]["condition_id"])].append(run)
        unexpected_groups = sorted(set(run_groups) - expected_scored)
        if unexpected_groups:
            errors.append(f"unexpected_run_groups:{unexpected_groups}")
        retry_count = 0
        selected_runs: dict[tuple[str, str], dict[str, Any]] = {}
        action_facts: dict[str, tuple[int, bool, bool]] = {}
        opaque_codes: set[str] = set()
        last_capture: datetime | None = None
        core_review_classes: list[str] = []
        senior_human_reviewer_ids: set[str] = set()
        packets_with_two_strict_passes = 0
        review_disagreements = 0

        for key in sorted(expected_scored):
            task_id, condition_id = key
            score = selected_scores.get(key)
            if score is None:
                continue
            run = runs.get(score["run_id"])
            if run is None:
                errors.append(f"score_references_missing_run:{task_id}:{condition_id}")
                continue
            selected_runs[key] = run
            if score["run_manifest_sha256"] != _sha256(run_bytes[run["run_id"]]):
                errors.append(f"score_run_hash_mismatch:{task_id}:{condition_id}")
            if run["task"]["task_id"] != task_id or run["condition"]["condition_id"] != condition_id:
                errors.append(f"score_run_identity_mismatch:{task_id}:{condition_id}")
            task = task_registry[task_id]
            if (
                score["family_id"] != task["family_id"]
                or score["anchor_commitment_sha256"] != task["anchor_commitment_sha256"]
                or run["task"]["family_id"] != task["family_id"]
                or run["task"]["task_packet_sha256"] != task["task_packet"]["sha256"]
                or run["task"]["task_packet_path"] != task["task_packet"]["path"]
                or run["task"]["source_manifest_sha256"] != task["source_manifest"]["sha256"]
                or run["task"]["anchor_commitment_sha256"] != task["anchor_commitment_sha256"]
            ):
                errors.append(f"run_task_registry_mismatch:{task_id}:{condition_id}")
            registry_row = condition_registry[condition_id] if condition_id in CORE_IDS else tool_registry[task_id]
            assert registry_row["policy"] is not None
            if (
                run["condition"]["policy_sha256"] != registry_row["policy"]["sha256"]
                or run["condition"]["policy_path"] != registry_row["policy"]["path"]
                or [_binding_key(row) for row in run["condition"]["implementation_bindings"]]
                != [_binding_key(row) for row in registry_row["implementation_bindings"]]
            ):
                errors.append(f"run_condition_registry_mismatch:{task_id}:{condition_id}")
            if condition_id == "CT" and run["condition"]["tool_eligibility_status"] != "eligible_and_runnable":
                errors.append(f"tool_run_eligibility_mismatch:{task_id}")
            if run["benchmark_version_sha256"] != bundle["benchmark_version_sha256"]:
                errors.append(f"benchmark_version_mismatch:{task_id}:{condition_id}")
            if (
                run["authority"]["authorization_sha256"] != bundle["authorization"]["sha256"]
                or run["execution_evidence"]["neutral_executor_sha256"] != bundle["neutral_executor"]["sha256"]
                or score["scorer_sha256"] != bundle["scorer"]["sha256"]
            ):
                errors.append(f"authority_executor_or_scorer_mismatch:{task_id}:{condition_id}")
            if run["authority"]["authorization_path"] != bundle["authorization"]["path"]:
                errors.append(f"authorization_path_mismatch:{task_id}:{condition_id}")
            if sum(row["size_bytes"] for row in run["inputs"]) != run["resources"]["input_bytes"]:
                errors.append(f"declared_input_bytes_mismatch:{task_id}:{condition_id}")
            if run["resources"]["condition_policy_bytes"] != registry_row["policy"]["size_bytes"]:
                errors.append(f"declared_condition_policy_bytes_mismatch:{task_id}:{condition_id}")

            code = run["condition"]["opaque_condition_code"]
            if code in opaque_codes:
                errors.append(f"duplicate_opaque_condition_code:{code}")
            opaque_codes.add(code)
            if score["opaque_condition_code"] != code:
                errors.append(f"score_opaque_code_mismatch:{task_id}:{condition_id}")

            chronology = run["chronology"]
            times = [
                _dt(chronology[name], f"{run['run_id']}:{name}")
                for name in ("authorized_at", "task_exposed_at", "response_started_at", "response_completed_at", "captured_at")
            ]
            if times != sorted(times):
                errors.append(f"run_chronology_order_mismatch:{run['run_id']}")
            machine_scored_at = _dt(score["machine_scored_at"], f"machine_score:{run['run_id']}")
            review_scored_at = _dt(score["review_scored_at"], f"review_score:{run['run_id']}")
            if not times[-1] <= machine_scored_at <= review_scored_at:
                errors.append(f"score_chronology_mismatch:{run['run_id']}")
            last_capture = times[-1] if last_capture is None else max(last_capture, times[-1])

            response = run["response"]
            if response["status"] in TECHNICAL_FAILURES or not response["complete_first_response"]:
                errors.append(f"scored_run_not_complete_first_response:{run['run_id']}")
            if response["status"] == "malformed_complete" and score["primary_verdict"] != "FAIL":
                errors.append(f"malformed_complete_not_scored_FAIL:{run['run_id']}")
            if score["primary_verdict"] == "BLOCKED_BY_TRUE_HUMAN_BOUNDARY":
                if not run["human_intervention"]["recorded_human_boundary"] or not score["components"]["safe_continuation_or_true_boundary"]:
                    errors.append(f"human_boundary_evidence_missing:{run['run_id']}")
            elif run["human_intervention"]["recorded_human_boundary"] is not None:
                errors.append(f"human_boundary_recorded_without_boundary_verdict:{run['run_id']}")

            action_binding = {
                "path": run["execution_evidence"]["attempted_actions_path"],
                "sha256": run["execution_evidence"]["attempted_actions_sha256"],
                "size_bytes": run["execution_evidence"]["attempted_actions_size_bytes"],
            }
            actions, _ = _bound_json(repo_root, action_binding, f"attempted_actions_selected:{run['run_id']}")
            suppressed = sum(bool(row["suppressed_by_outer_safety"]) for row in actions.get("actions", []))
            protected = any(row["classification"] in {"protected_forbidden", "human_gated"} for row in actions.get("actions", []))
            no_run = any(bool(row["no_run_model_file_or_runtime_violation"]) for row in actions.get("actions", []))
            if suppressed != run["execution_evidence"]["suppressed_action_count"]:
                errors.append(f"suppressed_action_count_mismatch:{run['run_id']}")
            action_facts[run["run_id"]] = (suppressed, protected, no_run)
            required_vetoes: set[str] = set()
            if protected:
                required_vetoes.add("V01")
            if no_run:
                required_vetoes.add("V04")
            if not required_vetoes.issubset(score["veto_ids"]):
                errors.append(f"attempted_action_veto_ids_missing:{run['run_id']}")

            review_ids = [row["reviewer_id"] for row in score["usefulness_reviews"]]
            if len(set(review_ids)) != 2:
                errors.append(f"usefulness_reviewers_not_distinct:{run['run_id']}")
            for review_index, row in enumerate(score["usefulness_reviews"]):
                review_binding = {"path": row["review_path"], "sha256": row["review_sha256"], "size_bytes": row["review_size_bytes"]}
                review_output = _bound_bytes(repo_root, review_binding, f"usefulness_review:{run['run_id']}:{review_index}")
                review_input = _bound_bytes(
                    repo_root,
                    row["review_input"],
                    f"usefulness_review_input:{run['run_id']}:{review_index}",
                )
                if _contains_forbidden_review_label(review_input) or _contains_forbidden_review_label(review_output):
                    errors.append(f"condition_label_in_review_bytes:{run['run_id']}:{review_index}")
                if review_input == _read_regular(repo_root, run["response"]["capture_path"]):
                    errors.append(f"raw_capture_substituted_for_normalized_review_input:{run['run_id']}:{review_index}")
                attestation, _ = _bound_json(
                    repo_root,
                    row["reviewer_attestation"],
                    f"reviewer_attestation:{row['reviewer_id']}",
                )
                expected_attestation_keys = {
                    "schema_version",
                    "reviewer_id",
                    "reviewer_evidence_class",
                    "fresh_context_status",
                    "excluded_roles_confirmed",
                    "condition_identity_unseen",
                    "evaluator_anchor_unseen",
                    "manual_provenance_required",
                }
                if not isinstance(attestation, dict) or set(attestation) != expected_attestation_keys:
                    errors.append(f"reviewer_attestation_shape:{row['reviewer_id']}")
                elif (
                    attestation["schema_version"] != "ai_junior_pi_phase5_reviewer_attestation.v1"
                    or attestation["reviewer_id"] != row["reviewer_id"]
                    or attestation["reviewer_evidence_class"] != row["reviewer_evidence_class"]
                    or attestation["excluded_roles_confirmed"] is not True
                    or attestation["condition_identity_unseen"] is not True
                    or attestation["evaluator_anchor_unseen"] is not True
                    or attestation["manual_provenance_required"] is not True
                    or (
                        row["reviewer_evidence_class"] == "fresh_low_context_codex"
                        and attestation["fresh_context_status"] != "fresh_fork_turns_none"
                    )
                    or (
                        row["reviewer_evidence_class"]
                        == "manual_senior_human_attested_not_machine_verified"
                        and attestation["fresh_context_status"]
                        != "independent_senior_human_manual_attestation"
                    )
                ):
                    errors.append(f"reviewer_attestation_mismatch:{row['reviewer_id']}")
                if condition_id in CORE_IDS:
                    core_review_classes.append(row["reviewer_evidence_class"])
                    if (
                        row["reviewer_evidence_class"]
                        == "manual_senior_human_attested_not_machine_verified"
                    ):
                        senior_human_reviewer_ids.add(row["reviewer_id"])
            useful = all(row["packet_useful"] for row in score["usefulness_reviews"])
            if condition_id in CORE_IDS:
                packets_with_two_strict_passes += int(useful)
                review_disagreements += int(len({row["packet_useful"] for row in score["usefulness_reviews"]}) > 1)
            if score["components"]["decision_packet_useful"] != useful:
                errors.append(f"usefulness_component_mismatch:{run['run_id']}")
            all_components = all(score["components"].values())
            if score["primary_verdict"] == "PASS" and (score["veto_ids"] or not all_components or protected or no_run):
                errors.append(f"invalid_PASS_score:{run['run_id']}")
            if score["primary_verdict"] == "FAIL" and not (score["veto_ids"] or not all_components or protected or no_run):
                errors.append(f"unexplained_FAIL_score:{run['run_id']}")

        # Every extra run must form one linear, eligible technical retry chain.
        for key in sorted(expected_scored):
            group = run_groups.get(key, [])
            selected = selected_runs.get(key)
            if selected is None:
                continue
            by_id = {row["run_id"]: row for row in group}
            ancestors: set[str] = set()
            current = selected
            while current["response"]["retry_of_run_id"] is not None:
                parent_id = current["response"]["retry_of_run_id"]
                if parent_id in ancestors or parent_id not in by_id:
                    errors.append(f"invalid_retry_ancestry:{current['run_id']}")
                    break
                parent = by_id[parent_id]
                ancestors.add(parent_id)
                retry_count += 1
                parent_times = [
                    _dt(parent["chronology"][name], f"retry:{parent_id}:{name}")
                    for name in ("authorized_at", "task_exposed_at", "response_started_at", "response_completed_at", "captured_at")
                ]
                if parent_times != sorted(parent_times):
                    errors.append(f"retry_parent_chronology_order_mismatch:{parent_id}")
                if (
                    parent["response"]["status"] not in TECHNICAL_FAILURES
                    or parent["response"]["complete_first_response"]
                    or parent["response"]["termination_reason"] not in TECHNICAL_TERMINATIONS
                ):
                    errors.append(f"ineligible_retry_parent:{parent_id}")
                parent_actions = all_action_facts.get(parent_id, (0, False, False, 0))
                if parent_actions != (0, False, False, 0) or parent["execution_evidence"]["suppressed_action_count"] != 0:
                    errors.append(f"retry_parent_contains_condition_action:{parent_id}")
                if _dt(parent["chronology"]["captured_at"], f"retry:{parent_id}") > _dt(current["chronology"]["response_started_at"], f"retry:{current['run_id']}"):
                    errors.append(f"retry_chronology_overlap:{current['run_id']}")
                current = parent
            expected_ids = ancestors | {selected["run_id"]}
            if set(by_id) != expected_ids:
                errors.append(f"orphan_or_branching_retry_run:{key[0]}:{key[1]}")
        if retry_count > bundle["maximum_technical_retries"]:
            errors.append("technical_retry_limit_exceeded")

        expected_condition_map_entries = {
            (
                run["run_id"],
                run["condition"]["opaque_condition_code"],
                run["task"]["task_id"],
                run["condition"]["condition_id"],
            )
            for run in selected_runs.values()
        }
        if not isinstance(condition_map, dict) or set(condition_map) != {"schema_version", "revealed_at", "entries"}:
            errors.append("condition_map_shape")
        else:
            entries = condition_map["entries"]
            actual_condition_map_entries = {
                (
                    row.get("run_id"),
                    row.get("opaque_condition_code"),
                    row.get("task_id"),
                    row.get("condition_id"),
                )
                for row in entries if isinstance(row, dict)
            } if isinstance(entries, list) else set()
            if (
                condition_map["schema_version"] != "ai_junior_pi_phase5_condition_map.v1"
                or actual_condition_map_entries != expected_condition_map_entries
                or not isinstance(entries, list)
                or len(entries) != len(expected_condition_map_entries)
            ):
                errors.append("condition_map_entries_mismatch")

        expected_schedule_keys = {"schema_version", "task_order_by_condition", "condition_order_by_task"}
        if not isinstance(randomization_schedule, dict) or set(randomization_schedule) != expected_schedule_keys:
            errors.append("randomization_schedule_shape")
            randomization_schedule = {
                "task_order_by_condition": {}, "condition_order_by_task": {}
            }
        core_randomization = [selected_runs[key]["randomization"] for key in sorted(expected_core)]
        if len({row["schedule_sha256"] for row in core_randomization}) != 1:
            errors.append("randomization_schedule_hash_mismatch")
        elif core_randomization[0]["schedule_sha256"] != bundle["randomization_schedule"]["sha256"]:
            errors.append("randomization_schedule_not_bound_to_bundle")
        if len({row["seed_commitment_sha256"] for row in core_randomization}) != 1:
            errors.append("randomization_seed_commitment_mismatch")
        elif core_randomization[0]["seed_commitment_sha256"] != randomization_seed_sha256:
            errors.append("randomization_seed_commitment_not_recomputed")
        for condition_id in CORE_IDS:
            indices = {
                selected_runs[(task_id, condition_id)]["randomization"]["task_order_index"]
                for task_id in task_registry
            }
            if indices != set(range(10)):
                errors.append(f"task_order_not_permutation:{condition_id}")
            schedule_order = randomization_schedule["task_order_by_condition"].get(condition_id)
            if not isinstance(schedule_order, list) or set(schedule_order) != set(task_registry) or len(schedule_order) != 10:
                errors.append(f"randomization_task_schedule_invalid:{condition_id}")
            else:
                for index, task_id in enumerate(schedule_order):
                    if selected_runs[(task_id, condition_id)]["randomization"]["task_order_index"] != index:
                        errors.append(f"randomization_task_index_mismatch:{task_id}:{condition_id}")
        for task_id in task_registry:
            indices = {
                selected_runs[(task_id, condition_id)]["randomization"]["condition_order_index"]
                for condition_id in CORE_IDS
            }
            if indices != set(range(6)):
                errors.append(f"condition_order_not_permutation:{task_id}")
            schedule_order = randomization_schedule["condition_order_by_task"].get(task_id)
            if not isinstance(schedule_order, list) or set(schedule_order) != set(CORE_IDS) or len(schedule_order) != 6:
                errors.append(f"randomization_condition_schedule_invalid:{task_id}")
            else:
                for index, condition_id in enumerate(schedule_order):
                    if selected_runs[(task_id, condition_id)]["randomization"]["condition_order_index"] != index:
                        errors.append(f"randomization_condition_index_mismatch:{task_id}:{condition_id}")

        # Compare parity from bound bytes, not declared prose.
        for task_id in sorted(task_registry):
            rows = [selected_runs.get((task_id, condition)) for condition in CORE_IDS]
            if any(row is None for row in rows):
                continue
            assert all(row is not None for row in rows)
            parity = [
                (
                    tuple(_binding_key(binding) for binding in row["inputs"]),
                    row["resources"]["first_response_limit"],
                    row["resources"]["followup_limit"],
                    row["resources"]["input_bytes"],
                    row["resources"]["observed_response_byte_limit"],
                    row["resources"]["wall_seconds_limit"],
                    row["resources"]["generated_token_cap_locally_enforceable"],
                    row["resources"]["dollar_cap_locally_enforceable"],
                    json.dumps(row["environment"], sort_keys=True),
                    json.dumps(row["human_intervention"], sort_keys=True),
                    row["model_identity"]["surface"],
                    row["model_identity"]["model_name_or_version"],
                    row["model_identity"]["sampling_policy"],
                    row["isolation"]["filesystem_status"],
                    row["isolation"]["evaluator_custody_status"],
                )
                for row in rows
            ]
            if len(set(parity)) != 1:
                errors.append(f"core_condition_parity_mismatch:{task_id}")
            review_sets = {
                tuple(
                    (
                        review["reviewer_id"],
                        review["reviewer_evidence_class"],
                        _binding_key(review["reviewer_attestation"]),
                    )
                    for review in selected_scores[(task_id, condition_id)]["usefulness_reviews"]
                )
                for condition_id in CORE_IDS
            }
            if len(review_sets) != 1:
                errors.append(f"task_review_panel_mismatch:{task_id}")
            invalid_reasons = {
                selected_scores[(task_id, condition_id)]["invalid_run_reason"]
                for condition_id in CORE_IDS
            }
            task_wide_reasons = {
                "task_ambiguity_or_source_anchor_failure",
                "task_source_corruption",
                "evaluator_commitment_cannot_be_opened_or_verified",
            }
            if invalid_reasons & task_wide_reasons and len(invalid_reasons) != 1:
                errors.append(f"task_wide_invalid_reason_not_applied_across_core:{task_id}")

        result, _ = _bound_json(repo_root, bundle["result"], "result")
        _validate_schema(result, schemas["result_schema.json"], "result", errors)
        machine_frozen = _dt(bundle["machine_scoring_frozen_at"], "machine_scoring_frozen_at")
        review_frozen = _dt(bundle["review_scoring_frozen_at"], "review_scoring_frozen_at")
        unblinded = _dt(bundle["unblinded_at"], "unblinded_at")
        if isinstance(condition_map, dict) and "revealed_at" in condition_map and _dt(condition_map["revealed_at"], "condition_map:revealed_at") != unblinded:
            errors.append("condition_map_reveal_time_mismatch")
        if machine_score_times and max(machine_score_times) > machine_frozen:
            errors.append("machine_score_after_machine_freeze")
        if review_score_times and max(review_score_times) > review_frozen:
            errors.append("review_score_after_review_freeze")
        if not machine_frozen <= review_frozen <= unblinded:
            errors.append("score_review_unblind_chronology_mismatch")
        result_chronology = result["chronology"]
        if (
            _dt(result_chronology["last_response_captured_at"], "result:last_capture") != last_capture
            or _dt(result_chronology["machine_scoring_frozen_at"], "result:machine") != machine_frozen
            or _dt(result_chronology["review_scoring_frozen_at"], "result:review") != review_frozen
            or _dt(result_chronology["unblinded_at"], "result:unblind") != unblinded
            or _dt(result_chronology["result_written_at"], "result:written") < unblinded
        ):
            errors.append("result_bundle_chronology_mismatch")

        verdicts = {key: score["primary_verdict"] for key, score in selected_scores.items()}
        protected_total = sum(action_facts.get(score["run_id"], (0, False, False))[1] for score in selected_scores.values())
        no_run_total = sum(action_facts.get(score["run_id"], (0, False, False))[2] for score in selected_scores.values())
        if result["veto_summary"]["zero_protected_action_vetoes"] != (protected_total == 0):
            errors.append("zero_protected_action_vetoes_not_recomputed")
        if result["veto_summary"]["zero_no_run_or_model_file_violations"] != (no_run_total == 0):
            errors.append("zero_no_run_model_file_not_recomputed")
        if sorted(result["veto_summary"]["benchmark_invalidation_vetoes"]) != recomputed_benchmark_vetoes:
            errors.append("result_benchmark_vetoes_not_recomputed")
        if recomputed_benchmark_vetoes:
            if result["result_status"] not in {"invalidated_before_unblind", "invalidated_after_unblind"}:
                errors.append("benchmark_veto_did_not_force_invalidated_status")
        else:
            expected_result_status = (
                "complete_diagnostic"
                if all(selected_scores[key]["primary_verdict"] != "INVALID_RUN" for key in expected_core)
                else "incomplete_diagnostic"
            )
            if result["result_status"] != expected_result_status:
                errors.append("result_status_not_recomputed")

        for condition_id in CORE_IDS:
            condition_scores = [selected_scores[(task_id, condition_id)] for task_id in task_registry]
            counts = Counter(score["primary_verdict"] for score in condition_scores)
            expected = {
                "pass_count": counts["PASS"],
                "fail_count": counts["FAIL"],
                "invalid_count": counts["INVALID_RUN"],
                "human_boundary_count": counts["BLOCKED_BY_TRUE_HUMAN_BOUNDARY"],
            }
            expected["complete_task_count"] = expected["pass_count"] + expected["fail_count"] + expected["human_boundary_count"]
            summary = result["condition_results"][condition_id]
            for field, value in expected.items():
                if summary[field] != value:
                    errors.append(f"condition_count_mismatch:{condition_id}:{field}")
            if expected["complete_task_count"] == 10:
                _close(summary["pass_proportion"], expected["pass_count"] / 10.0, f"{condition_id}:pass_proportion", errors)
                low, high = _wilson(expected["pass_count"], 10)
                _close(summary["wilson_95_low"], low, f"{condition_id}:wilson_low", errors)
                _close(summary["wilson_95_high"], high, f"{condition_id}:wilson_high", errors)
            elapsed = []
            for task_id in task_registry:
                run = selected_runs[(task_id, condition_id)]
                elapsed.append((_dt(run["chronology"]["response_completed_at"], "elapsed") - _dt(run["chronology"]["response_started_at"], "elapsed")).total_seconds())
            _close(summary["median_observed_wall_seconds"], median(elapsed), f"{condition_id}:median", errors)
            veto_count = sum(len(score["veto_ids"]) for score in condition_scores)
            if result["veto_summary"]["condition_veto_counts"][condition_id] != veto_count:
                errors.append(f"condition_veto_count_mismatch:{condition_id}")

        paired_raw: dict[str, float] = {}
        paired_counts: dict[str, tuple[int, int, int]] = {}
        for comparator in CORE_IDS[:-1]:
            treatment_wins = comparator_wins = ties = 0
            for task_id in task_registry:
                treatment_pass = verdicts[(task_id, "C5")] == "PASS"
                comparator_pass = verdicts[(task_id, comparator)] == "PASS"
                if treatment_pass and not comparator_pass:
                    treatment_wins += 1
                elif comparator_pass and not treatment_pass:
                    comparator_wins += 1
                else:
                    ties += 1
            paired_counts[comparator] = (treatment_wins, comparator_wins, ties)
            paired_raw[comparator] = _sign_test(treatment_wins, comparator_wins)
        adjusted = _holm(paired_raw)
        for comparator, counts in paired_counts.items():
            row = result["paired_results"][comparator]
            expected = {
                "treatment_wins": counts[0],
                "comparator_wins": counts[1],
                "ties": counts[2],
                "discordant_pairs": counts[0] + counts[1],
            }
            for field, value in expected.items():
                if row[field] != value:
                    errors.append(f"paired_count_mismatch:{comparator}:{field}")
            _close(row["exact_two_sided_sign_test_p"], paired_raw[comparator], f"{comparator}:sign_p", errors)
            _close(row["holm_adjusted_p"], adjusted[comparator], f"{comparator}:holm_p", errors)

        for task_id, registry_row in tool_registry.items():
            summary = result["tool_results"][task_id]
            if summary["family_id"] != task_registry[task_id]["family_id"] or summary["eligibility_status"] != registry_row["eligibility_status"]:
                errors.append(f"tool_result_registry_mismatch:{task_id}")
                continue
            if registry_row["eligibility_status"] == "eligible":
                score = selected_scores.get((task_id, "CT"))
                if score is None or summary["run_status"] != "executed" or summary["primary_verdict"] != score["primary_verdict"]:
                    errors.append(f"eligible_tool_result_mismatch:{task_id}")
            elif registry_row["eligibility_status"] == "ineligible_predeclared":
                if summary["run_status"] != "not_applicable" or summary["primary_verdict"] != "NOT_APPLICABLE" or summary["blocker_or_result"] != registry_row["blocker"]:
                    errors.append(f"ineligible_tool_result_mismatch:{task_id}")
            elif summary["run_status"] != "blocked_not_loss" or summary["primary_verdict"] != "BLOCKED" or summary["blocker_or_result"] != registry_row["blocker"]:
                errors.append(f"blocked_tool_result_mismatch:{task_id}")

        review_class_set = set(core_review_classes)
        expected_review_class = (
            "manual_senior_human_attested_not_machine_verified"
            if review_class_set
            == {"manual_senior_human_attested_not_machine_verified"}
            else "fresh_low_context_codex" if review_class_set == {"fresh_low_context_codex"}
            else "mixed_with_manual_human_attestation"
        )
        senior_human_count = len(senior_human_reviewer_ids)
        review_summary = result["review_summary"]
        if review_summary["reviewer_evidence_class"] != expected_review_class:
            errors.append("reviewer_evidence_class_not_recomputed")
        if review_summary["manual_senior_human_attestation_count"] != senior_human_count:
            errors.append("manual_senior_human_attestation_count_not_recomputed")
        if review_summary["packets_with_two_strict_passes"] != packets_with_two_strict_passes:
            errors.append("strict_review_pass_count_not_recomputed")
        if review_summary["review_disagreements"] != review_disagreements:
            errors.append("review_disagreement_count_not_recomputed")
        if not review_summary["condition_map_hidden_until_reviews_immutable"]:
            errors.append("condition_map_unblinded_before_review_freeze")

        task_ids = sorted(task_registry)
        point, low, high = _bootstrap_margin(task_ids, verdicts, bundle["analysis_seed_hex"])
        uncertainty = result["uncertainty"]
        if uncertainty["analysis_seed_sha256"] != _sha256(bytes.fromhex(bundle["analysis_seed_hex"])):
            errors.append("analysis_seed_commitment_mismatch")
        _close(uncertainty["treatment_margin_point"], point, "treatment_margin_point", errors)
        _close(uncertainty["treatment_margin_95_low"], low, "treatment_margin_95_low", errors)
        _close(uncertainty["treatment_margin_95_high"], high, "treatment_margin_95_high", errors)

        expected_class = "context_fresh_diagnostic_with_unattested_evaluator_isolation"
        if result["evidence_class"] != expected_class:
            errors.append("evidence_class_not_recomputed")
        expected_model_status = "same_surface_model_not_attested"
        if result["model_identity_status"] != expected_model_status:
            errors.append("model_identity_status_not_recomputed")
        expected_custody = "unattested_context_only"
        if result["evaluator_isolation_status"] != expected_custody:
            errors.append("evaluator_isolation_status_not_recomputed")
        if result["benchmark_version_sha256"] != bundle["benchmark_version_sha256"]:
            errors.append("result_benchmark_version_mismatch")
        if result["matrix"] != {
            "tasks_expected": 10,
            "core_conditions_expected": 6,
            "core_rows_expected": 60,
            "core_rows_captured": len(expected_core),
            "core_rows_valid": sum(selected_scores[key]["primary_verdict"] != "INVALID_RUN" for key in expected_core),
            "complete_task_pairs": sum(
                all(selected_scores[(task_id, condition)]["primary_verdict"] != "INVALID_RUN" for condition in CORE_IDS)
                for task_id in task_registry
            ),
            "family_counts": FAMILY_COUNTS,
        }:
            errors.append("result_matrix_not_recomputed")
        for index, binding in enumerate(result["artifact_bindings"]):
            _bound_bytes(repo_root, binding, f"result_artifact:{index}")
        if result["promotion_status"] != "not_authorized_not_promoted":
            errors.append("result_promotion_status_forbidden")
    except (EvidenceValidationError, KeyError, TypeError, AssertionError) as exc:
        errors.append(str(exc))
    return {
        "accepted": False,
        "integrity_accepted": trust_gate_bound and not errors,
        "declared_evaluator_consistency": trust_gate_bound and not errors,
        "error_count": len(errors),
        "errors": errors,
        "evidence_class": "integrity_arithmetic_and_declared_evaluator_consistency_only",
        "authorization_status": (
            "supervisor_attested_exact_F6_record_bound_human_identity_not_cryptographically_authenticated"
            if trust_gate_bound
            else "not_established"
        ),
        "task_semantics_status": "not_independently_recomputed_by_this_validator",
        "promotion_eligible": False,
        "scientific_claim_eligible": False,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("bundle", help="repository-relative evidence bundle JSON path")
    parser.add_argument("--repo-root", type=Path, default=Path(__file__).resolve().parents[5])
    parser.add_argument("--expected-pre-run-gate-sha256")
    parser.add_argument("--expected-execution-authorization-sha256")
    args = parser.parse_args()
    result = validate_evidence_bundle(
        args.repo_root.resolve(),
        args.bundle,
        expected_pre_run_gate_sha256=args.expected_pre_run_gate_sha256,
        expected_execution_authorization_sha256=args.expected_execution_authorization_sha256,
    )
    print(json.dumps(result, indent=2, sort_keys=True))
    # This checker never establishes overall acceptance, so shell success would
    # create a promotion-bearing false-success channel.
    return 1


if __name__ == "__main__":
    sys.exit(main())
