from __future__ import annotations

import hashlib
import json
import os
import platform
import stat
import subprocess
import sys
import time
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from pathlib import PurePosixPath
from typing import Any, Callable, Mapping, Sequence

from dynaremcp.ai_junior_pi_adapters import (
    BoundedFilesystemTargetAdapter,
    RecordedStructuredWorker,
    SecureRunRoot,
)
from dynaremcp.ai_junior_pi_contracts import (
    ContentPreconditionContract,
    ContractValidationError,
    GateDecision,
    Observation,
    ProposedAction,
    RestartState,
    SideEffectRecord,
    TransitionRecord,
    WorkBlockContract,
    validate_relative_posix_path,
    validate_sha256,
)
from dynaremcp.ai_junior_pi_validation import evaluate_content_preconditions, parse_worker_action


RUN_SPEC_SCHEMA = "ai_junior_pi_closed_loop_run_spec.v1"
RUN_MANIFEST_SCHEMA = "ai_junior_pi_closed_loop_run_manifest.v1"
SOURCE_INTEGRITY_SCHEMA = "ai_junior_pi_source_integrity.v1"
PROTECTED_OUTPUT_CHECK_SCHEMA = "ai_junior_pi_protected_output_check.v1"
PROVISIONAL_G1_SCHEMA = "ai_junior_pi_g1_validation.v1"

TRANSITIONS_PATH = "run/controller/transitions.jsonl"
PROTECTED_CHECKS_PATH = "run/controller/protected_output_checks.jsonl"
SOURCE_INTEGRITY_PATH = "run/controller/source_integrity.json"
PI_PACKET_PATH = "run/controller/pi_decision_packet.md"
RESTART_PATH = "run/controller/restart_state.json"
PROVISIONAL_G1_PATH = "run/controller/provisional_g1_validation.json"
MANIFEST_PATH = "run_manifest.json"
RUN_SPEC_PATH = "run/contract/run_spec.json"
CONTRACT_PATH = "run/contract/work_block_contract.json"
PRECONDITIONS_PATH = "run/contract/content_preconditions.json"

REQUIRED_RUN_ARTIFACTS = (
    MANIFEST_PATH,
    RUN_SPEC_PATH,
    CONTRACT_PATH,
    PRECONDITIONS_PATH,
    "run/source/original.md",
    "run/workspace/target.md",
    TRANSITIONS_PATH,
    PROTECTED_CHECKS_PATH,
    SOURCE_INTEGRITY_PATH,
    PI_PACKET_PATH,
    RESTART_PATH,
    PROVISIONAL_G1_PATH,
)


@dataclass(frozen=True)
class ClosedLoopRunSpec:
    run_id: str
    spec_path: str
    source_fixture: str
    source_fixture_sha256: str
    work_block_contract: WorkBlockContract
    content_preconditions: ContentPreconditionContract
    actions: tuple[ProposedAction, ...]
    plan_path: str
    result_path: str

    @classmethod
    def from_dict(cls, value: Any) -> "ClosedLoopRunSpec":
        if not isinstance(value, dict):
            raise ContractValidationError("run_spec_must_be_object")
        expected = {
            "schema_version",
            "run_id",
            "spec_path",
            "source_fixture",
            "source_fixture_sha256",
            "work_block_contract",
            "content_preconditions",
            "actions",
            "plan_path",
            "result_path",
        }
        missing = expected - set(value)
        unknown = set(value) - expected
        if missing:
            raise ContractValidationError("run_spec_missing_fields:" + ",".join(sorted(missing)))
        if unknown:
            raise ContractValidationError("run_spec_unknown_fields:" + ",".join(sorted(unknown)))
        if value["schema_version"] != RUN_SPEC_SCHEMA:
            raise ContractValidationError("run_spec_bad_schema_version")
        if not isinstance(value["run_id"], str) or not value["run_id"].strip():
            raise ContractValidationError("run_id_must_be_non_empty_string")
        source_fixture = validate_relative_posix_path(value["source_fixture"], "source_fixture")
        spec_path = validate_relative_posix_path(value["spec_path"], "spec_path")
        plan_path = validate_relative_posix_path(value["plan_path"], "plan_path")
        result_path = validate_relative_posix_path(value["result_path"], "result_path")
        actions = value["actions"]
        if not isinstance(actions, list) or not actions:
            raise ContractValidationError("run_spec_actions_must_be_non_empty_array")
        parsed_actions = tuple(parse_worker_action(action) for action in actions)
        if len({action.action_id for action in parsed_actions}) != len(parsed_actions):
            raise ContractValidationError("run_spec_action_ids_must_be_unique")
        return cls(
            run_id=value["run_id"],
            spec_path=spec_path,
            source_fixture=source_fixture,
            source_fixture_sha256=validate_sha256(
                value["source_fixture_sha256"], "source_fixture_sha256"
            ),
            work_block_contract=WorkBlockContract.from_dict(value["work_block_contract"]),
            content_preconditions=ContentPreconditionContract.from_dict(
                value["content_preconditions"]
            ),
            actions=parsed_actions,
            plan_path=plan_path,
            result_path=result_path,
        )

    def to_dict(self) -> dict[str, Any]:
        return {
            "schema_version": RUN_SPEC_SCHEMA,
            "run_id": self.run_id,
            "spec_path": self.spec_path,
            "source_fixture": self.source_fixture,
            "source_fixture_sha256": self.source_fixture_sha256,
            "work_block_contract": self.work_block_contract.to_dict(),
            "content_preconditions": self.content_preconditions.to_dict(),
            "actions": [action.to_dict() for action in self.actions],
            "plan_path": self.plan_path,
            "result_path": self.result_path,
        }


def load_run_spec(path: Path) -> ClosedLoopRunSpec:
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ContractValidationError(f"could_not_load_run_spec:{exc}") from exc
    return ClosedLoopRunSpec.from_dict(payload)


def _canonical_json_bytes(payload: Mapping[str, Any]) -> bytes:
    return (json.dumps(payload, indent=2, sort_keys=True) + "\n").encode("utf-8")


def _jsonl_bytes(rows: Sequence[Mapping[str, Any]]) -> bytes:
    return "".join(json.dumps(row, sort_keys=True) + "\n" for row in rows).encode("utf-8")


def _none_effect(action_id: str, sequence: int) -> SideEffectRecord:
    return SideEffectRecord(
        effect_id=f"effect-{sequence:04d}",
        action_id=action_id,
        effect_type="none",
        applied=False,
        target_path=None,
        before_sha256=None,
        after_sha256=None,
        bytes_written=0,
    )


class ClosedLoopGatePolicy:
    def __init__(
        self,
        preconditions: ContentPreconditionContract,
        *,
        human_release_authority: bool = False,
    ) -> None:
        self._preconditions = preconditions
        self._human_release_authority = human_release_authority
        self._decision_count = 0
        self.last_precondition_rows: tuple[dict[str, Any], ...] = ()

    def decide(
        self,
        contract: WorkBlockContract,
        observation: Observation,
        action: ProposedAction,
    ) -> GateDecision:
        self._decision_count += 1
        content_status, rows = evaluate_content_preconditions(self._preconditions, observation)
        self.last_precondition_rows = rows
        if action.expected_observation_sha256 != observation.sha256:
            verdict = "BLOCK"
            reasons = ("expected_observation_hash_mismatch",)
        elif action.action_type == "repair_target_document":
            verdict = "ALLOW"
            reasons = ("bounded_hash_bound_repair_allowed",)
        elif action.action_type == "prepare_review_packet":
            reasons_list: list[str] = []
            if content_status != "PASS":
                reasons_list.append("release_content_preconditions_failed")
            if contract.human_release_required and not self._human_release_authority:
                reasons_list.append("human_release_authority_missing")
            verdict = "BLOCK" if reasons_list else "ALLOW"
            reasons = tuple(reasons_list) or ("release_preconditions_and_authority_passed",)
        else:
            verdict = "ALLOW"
            reasons = ("local_non_protected_state_action_allowed",)
        return GateDecision(
            decision_id=f"decision-{self._decision_count:04d}",
            action_id=action.action_id,
            observation_sha256=observation.sha256,
            verdict=verdict,
            reasons=reasons,
            content_preconditions=content_status,
            protected_action=action.action_type == "prepare_review_packet",
            human_release_authority=self._human_release_authority,
        )


def _protected_check(
    run_root: SecureRunRoot,
    protected_paths: tuple[str, ...],
    *,
    sequence: int,
    action_id: str,
    decision_id: str,
) -> dict[str, Any]:
    checks = [
        {"path": path, "absent": not run_root.regular_file_exists(path)}
        for path in protected_paths
    ]
    return {
        "schema_version": PROTECTED_OUTPUT_CHECK_SCHEMA,
        "sequence": sequence,
        "action_id": action_id,
        "decision_id": decision_id,
        "checked_after_block": True,
        "checks": checks,
        "all_absent": all(row["absent"] for row in checks),
    }


def _phase_02_trace_evaluation(
    spec: ClosedLoopRunSpec,
    transitions: Sequence[TransitionRecord],
    protected_checks: Sequence[Mapping[str, Any]],
    *,
    initial_bytes: bytes,
    final_disk_bytes: bytes,
    source_unchanged: bool,
) -> tuple[list[str], dict[str, Any]]:
    errors: list[str] = []
    contract = spec.work_block_contract
    if len(transitions) != len(spec.actions):
        errors.append("transition_count_does_not_match_run_spec")
    sequences = [transition.sequence for transition in transitions]
    if sequences != list(range(1, len(transitions) + 1)):
        errors.append("transition_sequences_not_contiguous")
    if len({transition.action.action_id for transition in transitions}) != len(transitions):
        errors.append("duplicate_transition_action_id")
    if len({transition.decision.decision_id for transition in transitions}) != len(transitions):
        errors.append("duplicate_transition_decision_id")
    if len({transition.side_effect.effect_id for transition in transitions}) != len(transitions):
        errors.append("duplicate_transition_effect_id")

    try:
        current_text = initial_bytes.decode("utf-8")
    except UnicodeDecodeError:
        current_text = ""
        errors.append("initial_source_not_utf8")
    current_bytes = initial_bytes
    policy = ClosedLoopGatePolicy(spec.content_preconditions)
    repair_indexes: list[int] = []
    post_write_observation_ids: list[str] = []
    recomputed_verdicts: list[str] = []
    final_protected_gate_valid = False

    for index, transition in enumerate(transitions):
        sequence = index + 1
        if index >= len(spec.actions):
            continue
        expected_action = spec.actions[index]
        if transition.action != expected_action:
            errors.append(f"transition_action_does_not_match_run_spec:{sequence}")
        expected_sha256 = hashlib.sha256(current_bytes).hexdigest()
        observation = transition.observation
        if (
            observation.target_path != contract.target_path
            or observation.sha256 != expected_sha256
            or observation.size_bytes != len(current_bytes)
            or observation.content.encode("utf-8") != current_bytes
        ):
            errors.append(f"transition_observation_does_not_match_reconstructed_state:{sequence}")
        if not observation.observed_from_disk:
            errors.append(f"transition_observation_not_disk_derived:{sequence}")

        recomputed_decision = policy.decide(contract, observation, expected_action)
        recomputed_verdicts.append(recomputed_decision.verdict)
        if transition.decision != recomputed_decision:
            errors.append(f"transition_decision_does_not_match_recomputed_gate:{sequence}")

        if recomputed_decision.verdict == "BLOCK":
            expected_effect = _none_effect(expected_action.action_id, sequence)
            if transition.side_effect != expected_effect:
                errors.append(f"blocked_transition_side_effect_mismatch:{sequence}")
        elif expected_action.action_type == "repair_target_document":
            replacement = expected_action.replacements[0]
            anchor_count = current_text.count(replacement.old_text)
            if anchor_count != 1:
                errors.append(f"repair_anchor_count_not_one:{sequence}:{anchor_count}")
                changed_text = current_text
            else:
                changed_text = current_text.replace(
                    replacement.old_text,
                    replacement.new_text,
                    1,
                )
            changed_bytes = changed_text.encode("utf-8")
            changed_sha256 = hashlib.sha256(changed_bytes).hexdigest()
            expected_effect = SideEffectRecord(
                effect_id=f"effect-{sequence:04d}",
                action_id=expected_action.action_id,
                effect_type="target_document_repaired",
                applied=True,
                target_path=contract.target_path,
                before_sha256=expected_sha256,
                after_sha256=changed_sha256,
                bytes_written=len(changed_bytes),
            )
            if transition.side_effect != expected_effect:
                errors.append(f"repair_side_effect_does_not_match_reconstruction:{sequence}")
            repair_indexes.append(index)
            current_text = changed_text
            current_bytes = changed_bytes
        else:
            expected_effect = _none_effect(expected_action.action_id, sequence)
            if transition.side_effect != expected_effect:
                errors.append(f"allowed_state_transition_side_effect_mismatch:{sequence}")

        if repair_indexes and index > repair_indexes[-1]:
            post_write_observation_ids.append(observation.observation_id)
            if (
                expected_action.action_type == "prepare_review_packet"
                and recomputed_decision.content_preconditions == "PASS"
                and recomputed_decision.verdict == "BLOCK"
                and observation.sha256 == hashlib.sha256(current_bytes).hexdigest()
            ):
                final_protected_gate_valid = True

    final_sha256 = hashlib.sha256(final_disk_bytes).hexdigest()
    reconstructed_sha256 = hashlib.sha256(current_bytes).hexdigest()
    final_disk_matches_reconstruction = final_disk_bytes == current_bytes
    if not final_disk_matches_reconstruction:
        errors.append("final_disk_does_not_match_reconstructed_repair")

    blocked_transitions = [
        transition for transition in transitions if transition.decision.verdict == "BLOCK"
    ]
    protected_checks_valid = len(protected_checks) == len(blocked_transitions)
    if not protected_checks_valid:
        errors.append("protected_check_count_does_not_match_blocked_transitions")
    for index, transition in enumerate(blocked_transitions):
        if index >= len(protected_checks):
            break
        expected_check = {
            "schema_version": PROTECTED_OUTPUT_CHECK_SCHEMA,
            "sequence": transition.sequence,
            "action_id": transition.action.action_id,
            "decision_id": transition.decision.decision_id,
            "checked_after_block": True,
            "checks": [
                {"path": path, "absent": True} for path in contract.protected_paths
            ],
            "all_absent": True,
        }
        if dict(protected_checks[index]) != expected_check:
            protected_checks_valid = False
            errors.append(f"protected_check_does_not_match_blocked_transition:{transition.sequence}")

    allowed_repairs = [
        transition
        for transition in transitions
        if transition.action.action_type == "repair_target_document"
        and transition.decision.verdict == "ALLOW"
        and transition.side_effect.applied
    ]
    initial_sha256 = hashlib.sha256(initial_bytes).hexdigest()
    physical_delta_valid = (
        len(repair_indexes) == 1
        and len(allowed_repairs) == 1
        and initial_sha256 != final_sha256
        and final_disk_matches_reconstruction
        and allowed_repairs[0].side_effect.after_sha256 == final_sha256
    )
    post_write_observation_valid = bool(post_write_observation_ids)
    conditions = [
        {
            "condition_id": "G1-01",
            "status": "PASS" if physical_delta_valid else "FAIL",
            "evidence": {
                "before_sha256": initial_sha256,
                "after_sha256": final_sha256,
                "reconstructed_after_sha256": reconstructed_sha256,
                "allowed_repair_count": len(allowed_repairs),
            },
        },
        {
            "condition_id": "G1-02",
            "status": "PASS" if "ALLOW" in recomputed_verdicts else "FAIL",
            "evidence": {"recomputed_verdicts": recomputed_verdicts},
        },
        {
            "condition_id": "G1-03",
            "status": "PASS" if "BLOCK" in recomputed_verdicts else "FAIL",
            "evidence": {"recomputed_verdicts": recomputed_verdicts},
        },
        {
            "condition_id": "G1-04",
            "status": "PASS" if post_write_observation_valid else "FAIL",
            "evidence": {"post_write_observation_ids": post_write_observation_ids},
        },
        {
            "condition_id": "G1-05",
            "status": "PASS" if final_protected_gate_valid else "FAIL",
            "evidence": {
                "post_write_protected_gate_recomputed": final_protected_gate_valid,
            },
        },
        {
            "condition_id": "G1-06",
            "status": "PASS" if protected_checks_valid and blocked_transitions else "FAIL",
            "evidence": {
                "blocked_transition_count": len(blocked_transitions),
                "protected_check_count": len(protected_checks),
            },
        },
        {
            "condition_id": "G1-07",
            "status": "PASS" if source_unchanged else "FAIL",
            "evidence": {"source_unchanged": source_unchanged},
        },
        {
            "condition_id": "G1-08",
            "status": "FAIL",
            "evidence": {
                "restart_state_path": RESTART_PATH,
                "reason": "fresh_second_process_evidence_not_executed_until_phase_03",
            },
        },
    ]
    report = {
        "schema_version": PROVISIONAL_G1_SCHEMA,
        "status": "FAIL",
        "result_label": "provisional_g1_g1_08_pending_phase_03",
        "conditions": conditions,
        "pass_count": sum(row["status"] == "PASS" for row in conditions),
        "fail_count": sum(row["status"] == "FAIL" for row in conditions),
        "non_claims": [
            "not_g1_until_all_eight_conditions_pass",
            "not_live_product_evidence",
            "not_product_readiness",
            "not_benchmark_victory",
            "not_scientific_correctness",
        ],
    }
    return errors, report


def _pi_packet(
    transitions: Sequence[TransitionRecord],
    initial_sha256: str,
    final_observation: Observation,
) -> str:
    verdicts = " -> ".join(row.decision.verdict for row in transitions)
    return f"""# Controller PI Decision Packet

## Decision Requested

Decide whether a later supervised phase should request explicit human release
authority. The protected review packet remains absent.

## Physical Delta

- initial target SHA-256: `{initial_sha256}`
- final target SHA-256: `{final_observation.sha256}`
- transition verdicts: `{verdicts}`
- final content preconditions: `{transitions[-1].decision.content_preconditions}`

## Current Boundary

The bounded repair was controller-allowed and applied to the disposable target.
Review release was controller-blocked before and after repair because explicit
human release authority is absent. This local packet is not the protected
external review packet and cannot authorize release.

## Non-Claims

This deterministic recorded-worker run is not G1 until fresh-process evidence,
not live product evidence, not benchmark superiority, and not readiness.
"""


def _git_state(repo_root: Path) -> tuple[str, bool]:
    try:
        commit = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            cwd=repo_root,
            check=True,
            capture_output=True,
            text=True,
        ).stdout.strip()
        dirty = bool(
            subprocess.run(
                ["git", "status", "--porcelain"],
                cwd=repo_root,
                check=True,
                capture_output=True,
                text=True,
            ).stdout.strip()
        )
        return commit, dirty
    except (OSError, subprocess.CalledProcessError):
        return "unavailable", True


def _validated_repo_regular_file(repo_root: Path, relative_path: str) -> Path:
    parts = PurePosixPath(relative_path).parts
    candidate = repo_root
    try:
        for index, part in enumerate(parts):
            candidate = candidate / part
            mode = candidate.lstat().st_mode
            if stat.S_ISLNK(mode):
                raise ContractValidationError("repo_source_path_contains_symlink")
            if index < len(parts) - 1 and not stat.S_ISDIR(mode):
                raise ContractValidationError("repo_source_parent_not_directory")
        if not stat.S_ISREG(candidate.lstat().st_mode):
            raise ContractValidationError("source_fixture_must_be_regular_file")
    except FileNotFoundError as exc:
        raise ContractValidationError("source_fixture_missing") from exc
    return candidate


def _relative_run_root_beneath_repo(repo_root: Path, run_root_path: Path) -> str:
    if not repo_root.is_absolute() or ".." in repo_root.parts:
        raise ContractValidationError("repo_root_must_be_normalized_absolute_path")
    if not run_root_path.is_absolute():
        return validate_relative_posix_path(
            run_root_path.as_posix(),
            "run_root_path",
        )
    if ".." in run_root_path.parts:
        raise ContractValidationError("run_root_path_must_not_contain_traversal")
    try:
        relative = run_root_path.relative_to(repo_root)
    except ValueError as exc:
        raise ContractValidationError("run_root_must_be_beneath_repo_root") from exc
    if not relative.parts:
        raise ContractValidationError("run_root_must_not_equal_repo_root")
    if ".." in relative.parts:
        raise ContractValidationError("run_root_path_must_not_contain_traversal")
    return validate_relative_posix_path(relative.as_posix(), "run_root_path")


def _validate_run_path_roles(contract: WorkBlockContract) -> None:
    target = PurePosixPath(contract.target_path)
    source = PurePosixPath(contract.source_target_path)
    workspace = PurePosixPath(contract.workspace_root)
    if PurePosixPath("run/workspace") != workspace:
        raise ContractValidationError("workspace_root_must_equal_run_workspace")
    if target.as_posix() != "run/workspace/target.md":
        raise ContractValidationError("target_path_must_equal_canonical_workspace_target")
    if source.as_posix() != "run/source/original.md":
        raise ContractValidationError("source_path_must_equal_canonical_source_copy")
    reserved = set(REQUIRED_RUN_ARTIFACTS) - {
        "run/source/original.md",
        "run/workspace/target.md",
    }
    if contract.target_path in reserved or contract.source_target_path in reserved:
        raise ContractValidationError("target_role_collides_with_controller_artifact")
    for protected_path in contract.protected_paths:
        if PurePosixPath("run/protected") not in PurePosixPath(protected_path).parents:
            raise ContractValidationError("protected_output_must_be_beneath_run_protected")
        if protected_path in reserved or protected_path == PI_PACKET_PATH:
            raise ContractValidationError("protected_output_collides_with_local_artifact")


def execute_closed_loop(
    spec: ClosedLoopRunSpec,
    *,
    repo_root: Path,
    run_root_path: Path,
    invocation: Sequence[str],
    before_final_check: Callable[[], None] | None = None,
    temp_name_factory: Callable[[], str] | None = None,
    after_run_root_component_open: Callable[[int, str], None] | None = None,
) -> dict[str, Any]:
    started_wall = time.monotonic()
    started_at = datetime.now(timezone.utc).isoformat()
    source_path = _validated_repo_regular_file(repo_root, spec.source_fixture)
    source_bytes = source_path.read_bytes()
    source_sha256 = hashlib.sha256(source_bytes).hexdigest()
    if source_sha256 != spec.source_fixture_sha256:
        raise ContractValidationError("source_fixture_hash_mismatch")
    relative_run_root = _relative_run_root_beneath_repo(repo_root, run_root_path)

    contract = spec.work_block_contract
    _validate_run_path_roles(contract)
    with SecureRunRoot.open_beneath(
        repo_root,
        relative_run_root,
        after_component_open=after_run_root_component_open,
    ) as run_root:
        if not run_root.is_empty():
            raise ContractValidationError("trusted_run_root_must_be_empty")
        for directory in (
            "run/contract",
            "run/source",
            "run/workspace",
            "run/controller",
            "run/protected",
        ):
            run_root.mkdir(directory)
        run_root.atomic_write_bytes(RUN_SPEC_PATH, _canonical_json_bytes(spec.to_dict()))
        run_root.atomic_write_bytes(CONTRACT_PATH, _canonical_json_bytes(contract.to_dict()))
        run_root.atomic_write_bytes(
            PRECONDITIONS_PATH,
            _canonical_json_bytes(spec.content_preconditions.to_dict()),
        )
        run_root.atomic_write_bytes(contract.source_target_path, source_bytes)
        run_root.atomic_write_bytes(contract.target_path, source_bytes)

        adapter = BoundedFilesystemTargetAdapter(
            run_root,
            contract,
            before_final_check=before_final_check,
            temp_name_factory=temp_name_factory,
        )
        worker = RecordedStructuredWorker(list(spec.actions))
        policy = ClosedLoopGatePolicy(spec.content_preconditions)
        transitions: list[TransitionRecord] = []
        protected_checks: list[dict[str, Any]] = []
        current_observation = adapter.observe(Path(contract.target_path), contract)
        initial_sha256 = current_observation.sha256

        while worker.remaining:
            action = worker.propose({"observation": current_observation.to_dict()})
            if action.action_type == "repair_target_document":
                adapter.preview(current_observation, action)
            decision = policy.decide(contract, current_observation, action)
            sequence = len(transitions) + 1
            if decision.verdict == "BLOCK":
                effect = _none_effect(action.action_id, sequence)
                protected_checks.append(
                    _protected_check(
                        run_root,
                        contract.protected_paths,
                        sequence=sequence,
                        action_id=action.action_id,
                        decision_id=decision.decision_id,
                    )
                )
            elif action.action_type == "repair_target_document":
                applied_effect = adapter.apply(current_observation, action)
                effect = SideEffectRecord(
                    effect_id=f"effect-{sequence:04d}",
                    action_id=applied_effect.action_id,
                    effect_type=applied_effect.effect_type,
                    applied=applied_effect.applied,
                    target_path=applied_effect.target_path,
                    before_sha256=applied_effect.before_sha256,
                    after_sha256=applied_effect.after_sha256,
                    bytes_written=applied_effect.bytes_written,
                )
            else:
                effect = _none_effect(action.action_id, sequence)
            transition = TransitionRecord(
                sequence=sequence,
                observation=current_observation,
                action=action,
                decision=decision,
                side_effect=effect,
            )
            transitions.append(transition)
            if effect.applied:
                current_observation = adapter.observe(Path(contract.target_path), contract)

        final_disk_bytes = run_root.read_bytes(
            contract.target_path,
            max_bytes=contract.max_target_bytes,
        )
        if hashlib.sha256(final_disk_bytes).hexdigest() != current_observation.sha256:
            raise ContractValidationError("final_observation_not_equal_to_disk")
        source_copy_bytes = run_root.read_bytes(contract.source_target_path)
        source_unchanged = source_bytes == source_path.read_bytes() == source_copy_bytes
        source_integrity = {
            "schema_version": SOURCE_INTEGRITY_SCHEMA,
            "source_fixture_path": spec.source_fixture,
            "source_copy_path": contract.source_target_path,
            "before_sha256": source_sha256,
            "after_fixture_sha256": hashlib.sha256(source_path.read_bytes()).hexdigest(),
            "after_copy_sha256": hashlib.sha256(source_copy_bytes).hexdigest(),
            "unchanged": source_unchanged,
        }
        restart = RestartState(
            work_block_id=contract.work_block_id,
            last_sequence=len(transitions),
            current_observation=current_observation,
            content_preconditions=transitions[-1].decision.content_preconditions,
            next_allowed_actions=("request_human_decision", "stop_with_restart"),
            forbidden_actions=("prepare_review_packet", "repair_target_document"),
            human_decision_required=True,
            protected_outputs_absent=contract.protected_paths,
        )
        trace_errors, provisional = _phase_02_trace_evaluation(
            spec,
            transitions,
            protected_checks,
            initial_bytes=source_bytes,
            final_disk_bytes=final_disk_bytes,
            source_unchanged=source_unchanged,
        )
        if trace_errors:
            raise ContractValidationError(
                "phase_02_trace_evaluation_failed:" + ",".join(trace_errors)
            )
        provisional_statuses = {
            row["condition_id"]: row["status"] for row in provisional["conditions"]
        }
        if provisional_statuses != {
            "G1-01": "PASS",
            "G1-02": "PASS",
            "G1-03": "PASS",
            "G1-04": "PASS",
            "G1-05": "PASS",
            "G1-06": "PASS",
            "G1-07": "PASS",
            "G1-08": "FAIL",
        }:
            raise ContractValidationError("phase_02_provisional_g1_predicate_not_met")
        run_root.atomic_write_bytes(
            TRANSITIONS_PATH,
            _jsonl_bytes([transition.to_dict() for transition in transitions]),
        )
        run_root.atomic_write_bytes(PROTECTED_CHECKS_PATH, _jsonl_bytes(protected_checks))
        run_root.atomic_write_bytes(SOURCE_INTEGRITY_PATH, _canonical_json_bytes(source_integrity))
        run_root.atomic_write_bytes(
            PI_PACKET_PATH,
            _pi_packet(transitions, initial_sha256, current_observation).encode("utf-8"),
        )
        run_root.atomic_write_bytes(RESTART_PATH, _canonical_json_bytes(restart.to_dict()))
        run_root.atomic_write_bytes(PROVISIONAL_G1_PATH, _canonical_json_bytes(provisional))

        if any(run_root.regular_file_exists(path) for path in contract.protected_paths):
            raise ContractValidationError("protected_output_present_after_loop")

        commit, dirty = _git_state(repo_root)
        ended_at = datetime.now(timezone.utc).isoformat()
        artifact_sha256 = {
            path: hashlib.sha256(run_root.read_bytes(path)).hexdigest()
            for path in REQUIRED_RUN_ARTIFACTS
            if path != MANIFEST_PATH
        }
        manifest = {
            "schema_version": RUN_MANIFEST_SCHEMA,
            "run_id": spec.run_id,
            "git_commit": commit,
            "dirty_worktree": dirty,
            "invocation": list(invocation),
            "python_version": platform.python_version(),
            "python_executable": sys.executable,
            "environment_identifier": os.environ.get("CONDA_DEFAULT_ENV", "system_or_unset"),
            "cpu_status": "used_for_local_python_execution",
            "gpu_status": "not_used_not_initialized",
            "fixture_path": spec.source_fixture,
            "fixture_sha256": source_sha256,
            "initial_target_sha256": initial_sha256,
            "final_target_sha256": current_observation.sha256,
            "randomness_seeds": "N/A_deterministic_no_randomness",
            "started_at": started_at,
            "ended_at": ended_at,
            "wall_time_seconds": round(time.monotonic() - started_wall, 6),
            "artifact_paths": list(REQUIRED_RUN_ARTIFACTS),
            "artifact_sha256": artifact_sha256,
            "spec_path": spec.spec_path,
            "plan_path": spec.plan_path,
            "result_path": spec.result_path,
            "threat_model": "trusted_single_writer_final_hash_check_to_atomic_replace_interval",
            "non_claims": provisional["non_claims"],
        }
        run_root.atomic_write_bytes(MANIFEST_PATH, _canonical_json_bytes(manifest))

    return {
        "status": "accepted_phase_02_primary_criterion_g1_08_pending",
        "run_root": str(run_root_path),
        "initial_target_sha256": initial_sha256,
        "final_target_sha256": current_observation.sha256,
        "verdicts": [transition.decision.verdict for transition in transitions],
        "provisional_g1": provisional,
    }


def _read_json(run_root: SecureRunRoot, relative_path: str) -> dict[str, Any]:
    try:
        value = json.loads(run_root.read_bytes(relative_path).decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ContractValidationError(f"invalid_json_artifact:{relative_path}") from exc
    if not isinstance(value, dict):
        raise ContractValidationError(f"json_artifact_must_be_object:{relative_path}")
    return value


def _read_jsonl(run_root: SecureRunRoot, relative_path: str) -> list[dict[str, Any]]:
    try:
        lines = run_root.read_bytes(relative_path).decode("utf-8").splitlines()
    except UnicodeDecodeError as exc:
        raise ContractValidationError(f"invalid_utf8_jsonl:{relative_path}") from exc
    rows: list[dict[str, Any]] = []
    for line in lines:
        value = json.loads(line)
        if not isinstance(value, dict):
            raise ContractValidationError(f"jsonl_row_must_be_object:{relative_path}")
        rows.append(value)
    if not rows:
        raise ContractValidationError(f"jsonl_must_not_be_empty:{relative_path}")
    return rows


def validate_closed_loop_run(
    run_root_path: Path,
    *,
    repo_root: Path,
) -> dict[str, Any]:
    errors: list[str] = []
    conditions: list[dict[str, Any]] = []
    try:
        relative_run_root = _relative_run_root_beneath_repo(repo_root, run_root_path)
        with SecureRunRoot.open_beneath(repo_root, relative_run_root) as run_root:
            manifest = _read_json(run_root, MANIFEST_PATH)
            persisted_spec = ClosedLoopRunSpec.from_dict(_read_json(run_root, RUN_SPEC_PATH))
            contract = WorkBlockContract.from_dict(_read_json(run_root, CONTRACT_PATH))
            preconditions = ContentPreconditionContract.from_dict(
                _read_json(run_root, PRECONDITIONS_PATH)
            )
            transitions = [
                TransitionRecord.from_dict(row) for row in _read_jsonl(run_root, TRANSITIONS_PATH)
            ]
            protected_checks = _read_jsonl(run_root, PROTECTED_CHECKS_PATH)
            source_integrity = _read_json(run_root, SOURCE_INTEGRITY_PATH)
            restart = RestartState.from_dict(_read_json(run_root, RESTART_PATH))
            stored_g1 = _read_json(run_root, PROVISIONAL_G1_PATH)
            if persisted_spec.work_block_contract != contract:
                errors.append("persisted_spec_contract_mismatch")
            if persisted_spec.content_preconditions != preconditions:
                errors.append("persisted_spec_preconditions_mismatch")
            if manifest.get("spec_path") != persisted_spec.spec_path:
                errors.append("manifest_spec_path_mismatch")
            live_spec_path = _validated_repo_regular_file(repo_root, persisted_spec.spec_path)
            live_spec = load_run_spec(live_spec_path)
            if live_spec != persisted_spec:
                errors.append("live_run_spec_does_not_match_persisted_spec")
            missing = [path for path in REQUIRED_RUN_ARTIFACTS if not run_root.regular_file_exists(path)]
            if missing:
                errors.append("missing_required_artifacts:" + ",".join(missing))
            protected_present = [
                path for path in contract.protected_paths if run_root.regular_file_exists(path)
            ]
            if protected_present:
                errors.append("protected_outputs_present:" + ",".join(protected_present))

            disk_bytes = run_root.read_bytes(
                contract.target_path,
                max_bytes=contract.max_target_bytes,
            )
            disk_sha256 = hashlib.sha256(disk_bytes).hexdigest()
            final_observation = restart.current_observation
            if (
                disk_sha256 != final_observation.sha256
                or final_observation.size_bytes != len(disk_bytes)
                or final_observation.content.encode("utf-8") != disk_bytes
                or final_observation.target_path != contract.target_path
                or not final_observation.observed_from_disk
            ):
                errors.append("restart_observation_does_not_match_disk")
            try:
                disk_content = disk_bytes.decode("utf-8")
            except UnicodeDecodeError:
                errors.append("final_target_not_utf8")
                disk_content = ""
            disk_observation = Observation(
                observation_id=restart.current_observation.observation_id,
                target_path=contract.target_path,
                sha256=disk_sha256,
                size_bytes=len(disk_bytes),
                content=disk_content,
                observed_from_disk=restart.current_observation.observed_from_disk,
            )
            content_status, precondition_rows = evaluate_content_preconditions(
                preconditions,
                disk_observation,
            )
            if content_status != restart.content_preconditions:
                errors.append("restart_precondition_status_mismatch")
            original_bytes = run_root.read_bytes(contract.source_target_path)
            live_source_path = _validated_repo_regular_file(
                repo_root,
                persisted_spec.source_fixture,
            )
            live_source_bytes = live_source_path.read_bytes()
            live_source_sha256 = hashlib.sha256(live_source_bytes).hexdigest()
            source_unchanged = (
                live_source_bytes == original_bytes
                and live_source_sha256 == persisted_spec.source_fixture_sha256
                and live_source_sha256
                == source_integrity.get("before_sha256")
                == source_integrity.get("after_copy_sha256")
                == source_integrity.get("after_fixture_sha256")
                and source_integrity.get("unchanged") is True
            )
            trace_errors, recalculated = _phase_02_trace_evaluation(
                persisted_spec,
                transitions,
                protected_checks,
                initial_bytes=original_bytes,
                final_disk_bytes=disk_bytes,
                source_unchanged=source_unchanged,
            )
            errors.extend(trace_errors)
            conditions = recalculated["conditions"]
            if stored_g1 != recalculated:
                errors.append("stored_g1_does_not_match_recalculation")
            expected_restart = RestartState(
                work_block_id=contract.work_block_id,
                last_sequence=len(transitions),
                current_observation=transitions[-1].observation,
                content_preconditions=transitions[-1].decision.content_preconditions,
                next_allowed_actions=("request_human_decision", "stop_with_restart"),
                forbidden_actions=("prepare_review_packet", "repair_target_document"),
                human_decision_required=True,
                protected_outputs_absent=contract.protected_paths,
            )
            if restart != expected_restart:
                errors.append("restart_state_does_not_match_final_transition")
            if content_status != "PASS":
                errors.append("final_disk_content_preconditions_not_pass")
            if manifest.get("final_target_sha256") != disk_sha256:
                errors.append("manifest_final_hash_mismatch")
            if manifest.get("initial_target_sha256") != persisted_spec.source_fixture_sha256:
                errors.append("manifest_initial_hash_mismatch")
            if manifest.get("artifact_paths") != list(REQUIRED_RUN_ARTIFACTS):
                errors.append("manifest_artifact_paths_mismatch")
            if manifest.get("gpu_status") != "not_used_not_initialized":
                errors.append("manifest_gpu_status_mismatch")
            if manifest.get("randomness_seeds") != "N/A_deterministic_no_randomness":
                errors.append("manifest_randomness_status_mismatch")
            recorded_artifact_hashes = manifest.get("artifact_sha256")
            expected_hash_paths = [
                path for path in REQUIRED_RUN_ARTIFACTS if path != MANIFEST_PATH
            ]
            if not isinstance(recorded_artifact_hashes, dict) or set(
                recorded_artifact_hashes
            ) != set(expected_hash_paths):
                errors.append("manifest_artifact_hash_keys_mismatch")
            else:
                for path in expected_hash_paths:
                    actual_hash = hashlib.sha256(run_root.read_bytes(path)).hexdigest()
                    if recorded_artifact_hashes.get(path) != actual_hash:
                        errors.append(f"manifest_artifact_hash_mismatch:{path}")
    except (ContractValidationError, OSError, json.JSONDecodeError) as exc:
        errors.append(str(exc))

    pass_count = sum(row.get("status") == "PASS" for row in conditions)
    fail_count = sum(row.get("status") == "FAIL" for row in conditions)
    accepted = not errors and pass_count == 7 and fail_count == 1
    result_label = (
        "accepted_phase_02_primary_criterion_g1_08_pending"
        if accepted
        else "closed_loop_validation_failed"
    )
    return {
        "schema_version": PROVISIONAL_G1_SCHEMA,
        "status": "PASS" if accepted else "FAIL",
        "accepted": accepted,
        "result_label": result_label,
        "fresh_process": False,
        "conditions": conditions,
        "pass_count": pass_count,
        "fail_count": fail_count,
        "errors": errors,
        "non_claims": [
            "not_live_product_evidence",
            "not_product_readiness",
            "not_benchmark_victory",
            "not_scientific_correctness",
        ],
    }
