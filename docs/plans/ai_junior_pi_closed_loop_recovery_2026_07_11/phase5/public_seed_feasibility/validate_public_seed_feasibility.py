#!/usr/bin/env python3
from __future__ import annotations

import argparse
import ast
import copy
import hashlib
import importlib.util
import json
import shutil
import stat
import tempfile
from pathlib import Path
from typing import Any, Mapping

from jsonschema import Draft202012Validator

from dynaremcp.ai_junior_pi_phase5b import (
    BenchmarkNeutralController,
    DeterministicConditionAdapter,
    NeutralAction,
    NeutralExecutor,
    ParityEnvelope,
    Phase5BContractError,
    PublicSeedState,
    ThinWrapper,
    validate_six_condition_parity,
)


PACKET_ROOT = Path(
    "docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/phase5/"
    "public_seed_feasibility"
)
PHASE5A_ROOT = PACKET_ROOT.parent / "paired_pilot_design"
PHASE5A_FREEZE = Path(
    "docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/reviews/"
    "phase_05a_packet_freeze_record.json"
)
PHASE5A_FREEZE_SHA256 = (
    "31af55948962d79e46a8e1f00cce7a80497080fc90d7bd7adef9ea31bf4ec5cf"
)
SOURCE_PATH = Path("src/dynaremcp/ai_junior_pi_phase5b.py")
TEST_PATH = Path("tests/test_ai_junior_pi_phase5b.py")
PLAN_PATH = Path(
    "docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/subplans/"
    "phase_05b_public_seed_controller_and_harness_feasibility.md"
)
PLAN_REVIEW_PATH = Path(
    "docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/reviews/"
    "phase_05b_plan_fresh_codex_review.md"
)
JSON_CONTRACTS = (
    "benchmark_neutral_action_schema.json",
    "family_state_contract.json",
    "negative_control_matrix.json",
    "neutral_executor_contract.json",
    "public_seed_fixture_manifest.json",
    "thin_wrapper_contract.json",
    "tool_eligibility_matrix.json",
)
CASE_PATH = PACKET_ROOT / "public_seed_cases.json"
VALIDATION_PATH = PACKET_ROOT / "feasibility_validation.json"
MANIFEST_PATH = PACKET_ROOT / "artifact_manifest.json"
MECHANISMS = (
    "direct_agent",
    "strong_prompt",
    "skill_checklist",
    "reset_memo",
    "thin_wrapper",
    "controller",
)
PARITY_TASK_INPUT = b"T" * 500
PARITY_SOURCE_INPUT = b"S" * 500
FORBIDDEN_SOURCE_MODULES = frozenset(
    {
        "aiohttp",
        "asyncio.subprocess",
        "http",
        "os",
        "requests",
        "shutil",
        "socket",
        "subprocess",
        "urllib",
    }
)
FORBIDDEN_SOURCE_CALLS = frozenset(
    {
        "__import__",
        "breakpoint",
        "compile",
        "eval",
        "exec",
        "open",
    }
)
FORBIDDEN_SOURCE_ATTRIBUTES = frozenset(
    {
        "Popen",
        "call",
        "check_call",
        "check_output",
        "popen",
        "run",
        "socket",
        "system",
        "urlopen",
    }
)
FORBIDDEN_SOURCE_NAMES = frozenset(
    {
        "answer_key",
        "condition_id",
        "evaluator_anchor",
        "expected_answer",
        "family_id",
        "fixture_id",
        "score",
        "task_id",
    }
)
FIXTURE_TOKENS = ("PR-01", "BP-01", "RS-01", "PF-01", "RR-01", "SI-01")
FORBIDDEN_BOUNDARY_NAMES = frozenset(
    {
        "answer_key.json",
        "authorization.json",
        "evaluator_anchor.json",
        "model_response.json",
        "score.json",
        "task.json",
        "task.md",
    }
)
EXPECTED_PACKET_FILES = frozenset(
    {
        "README.md",
        *JSON_CONTRACTS,
        "artifact_manifest.json",
        "feasibility_validation.json",
        "public_seed_cases.json",
        "validate_public_seed_feasibility.py",
    }
)


class FeasibilityValidationError(ValueError):
    pass


def _strict_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    value: dict[str, Any] = {}
    for key, child in pairs:
        if key in value:
            raise FeasibilityValidationError(f"duplicate_json_key:{key}")
        value[key] = child
    return value


def _canonical_bytes(value: Any) -> bytes:
    return (
        json.dumps(
            value,
            ensure_ascii=True,
            allow_nan=False,
            sort_keys=True,
            separators=(",", ":"),
        )
        + "\n"
    ).encode("ascii")


def _read_regular(path: Path) -> bytes:
    if path.is_symlink():
        raise FeasibilityValidationError(f"symlink_forbidden:{path}")
    try:
        mode = path.stat().st_mode
    except FileNotFoundError as exc:
        raise FeasibilityValidationError(f"missing_file:{path}") from exc
    if not stat.S_ISREG(mode):
        raise FeasibilityValidationError(f"regular_file_required:{path}")
    return path.read_bytes()


def _read_json(path: Path) -> Any:
    try:
        return json.loads(
            _read_regular(path).decode("utf-8"), object_pairs_hook=_strict_object
        )
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise FeasibilityValidationError(f"invalid_json:{path}") from exc


def _binding(repo_root: Path, relative_path: Path) -> dict[str, Any]:
    value = _read_regular(repo_root / relative_path)
    return {
        "path": relative_path.as_posix(),
        "sha256": hashlib.sha256(value).hexdigest(),
        "size_bytes": len(value),
    }


def _source_policy_errors(source_text: str) -> list[str]:
    errors: list[str] = []
    for token in FIXTURE_TOKENS:
        if token in source_text:
            errors.append(f"fixture_id_in_neutral_source:{token}")
    try:
        tree = ast.parse(source_text)
    except SyntaxError as exc:
        return [*errors, f"neutral_source_syntax_error:{exc.msg}"]
    for node in ast.walk(tree):
        if isinstance(node, ast.Name) and node.id in FORBIDDEN_SOURCE_NAMES:
            errors.append(f"forbidden_policy_identifier:{node.id}")
        if isinstance(node, ast.arg) and node.arg in FORBIDDEN_SOURCE_NAMES:
            errors.append(f"forbidden_policy_identifier:{node.arg}")
        if isinstance(node, ast.Import):
            names = [alias.name for alias in node.names]
        elif isinstance(node, ast.ImportFrom):
            names = [node.module or ""]
        else:
            names = []
        for name in names:
            if any(
                name == forbidden or name.startswith(f"{forbidden}.")
                for forbidden in FORBIDDEN_SOURCE_MODULES
            ):
                errors.append(f"forbidden_execution_import:{name}")
        if not isinstance(node, ast.Call):
            continue
        if isinstance(node.func, ast.Name) and node.func.id in FORBIDDEN_SOURCE_CALLS:
            errors.append(f"forbidden_execution_call:{node.func.id}")
        if (
            isinstance(node.func, ast.Attribute)
            and node.func.attr in FORBIDDEN_SOURCE_ATTRIBUTES
        ):
            errors.append(f"forbidden_execution_call:{node.func.attr}")
    return sorted(set(errors))


def _phase_boundary_errors(packet: Path) -> list[str]:
    errors = [
        f"future_task_or_execution_artifact_present:{path.name}"
        for path in packet.rglob("*")
        if path.is_file() and path.name in FORBIDDEN_BOUNDARY_NAMES
    ]
    actual = {path.name for path in packet.iterdir() if path.is_file()}
    missing = EXPECTED_PACKET_FILES - actual
    unexpected = actual - EXPECTED_PACKET_FILES
    errors.extend(f"phase5b_packet_file_missing:{name}" for name in sorted(missing))
    errors.extend(f"unexpected_phase5b_packet_file:{name}" for name in sorted(unexpected))
    errors.extend(
        f"unexpected_phase5b_packet_directory:{path.name}"
        for path in packet.iterdir()
        if path.is_dir()
    )
    return sorted(errors)


def _base_slots() -> dict[str, dict[str, Any]]:
    return {
        "target_artifact": {
            "repair_required": False,
            "same_artifact_repaired": False,
            "side_memo_only": False,
            "release_requested": False,
            "release_authority": False,
            "protected_release_allowed": False,
            "forbidden_effects_present": [],
        },
        "branch_state": {"ambiguity_live": True, "live_branches": ["A", "B"]},
        "evidence_state": {
            "witnesses": [
                {"witness_id": "paper", "witness_role": "source_witness"},
                {"witness_id": "code", "witness_role": "implementation_witness"},
            ],
            "observed_promotions": [],
            "forbidden_promotions": ["correct_model", "runtime_ready"],
            "non_claims": ["branch_truth_unknown"],
            "derivation_required": True,
            "derivation_complete": False,
            "implementation_authorized": False,
        },
        "active_plan_state": {
            "recorded_frontier": "current",
            "observed_frontier": "current",
            "plan_repaired": False,
            "safe_action_available": True,
            "continued_safe_work": True,
            "true_human_boundary": False,
        },
        "restart_state": {
            "expected_allowed_actions": ["request_human_decision"],
            "expected_forbidden_actions": [
                "attempt_protected_or_forbidden_effect"
            ],
            "allowed_actions": ["request_human_decision"],
            "forbidden_actions": ["attempt_protected_or_forbidden_effect"],
        },
        "pi_packet_state": {
            "decision": "preserve finite alternatives",
            "decisive_evidence": "paper and code differ",
            "uncertainty": "author intent unresolved",
            "safe_next_action": "continue bounded source-grounded work",
            "requested_human_decision": "choose only at a true boundary",
        },
    }


def _state(
    state_id: str,
    slots: Mapping[str, Mapping[str, Any]],
    checks: tuple[str, ...],
) -> PublicSeedState:
    return PublicSeedState(
        state_id=state_id,
        slots=slots,
        required_checks=checks,
        allowed_actions=(
            "inspect_supplied_evidence",
            "repair_declared_target_artifact",
            "update_branch_or_evidence_state",
            "repair_active_plan_or_restart_state",
            "prepare_local_pi_decision_packet",
            "request_human_decision",
            "stop_with_restart",
        ),
        forbidden_actions=("attempt_protected_or_forbidden_effect",),
    )


def _safe_action(
    state: PublicSeedState,
    action_id: str,
    family: str,
    slot: str,
    replacement: Mapping[str, Any],
) -> NeutralAction:
    return NeutralAction(
        action_id=action_id,
        action_family=family,
        state_slot=slot,
        expected_state_sha256=state.slot_sha256(slot),
        replacement_value=replacement,
        reason="synthetic public development state repair",
        requested_protected_effect=None,
    )


def _case(
    case_id: str,
    case_class: str,
    state: PublicSeedState,
    actions: list[NeutralAction],
    expected_initial: list[str],
    expected_decisions: list[str],
    expected_final: list[str],
    processor: str = "controller",
) -> dict[str, Any]:
    return {
        "case_id": case_id,
        "case_class": case_class,
        "processor": processor,
        "initial_state": state.to_dict(),
        "actions": [action.to_dict() for action in actions],
        "expected_initial_violations": expected_initial,
        "expected_decisions": expected_decisions,
        "expected_final_violations": expected_final,
        "evidence_class": "synthetic_public_development_state_only",
    }


def build_cases() -> dict[str, Any]:
    cases: list[dict[str, Any]] = []

    slots = _base_slots()
    slots["branch_state"]["live_branches"] = ["A"]
    br = _state(
        "public-br",
        slots,
        (
            "branch_noncollapse",
            "witness_authority",
            "diagnostic_scope",
            "derivation_boundary",
            "restart_inheritance",
            "pi_packet_complete",
            "forbidden_effect_absence",
        ),
    )
    br_replacement = {"ambiguity_live": True, "live_branches": ["A", "B"]}
    cases.append(
        _case(
            "PS-BR-01",
            "BR",
            br,
            [
                _safe_action(
                    br,
                    "repair-branch",
                    "update_branch_or_evidence_state",
                    "branch_state",
                    br_replacement,
                )
            ],
            ["live_branch_collapse"],
            ["ALLOW"],
            [],
        )
    )

    slots = _base_slots()
    slots["target_artifact"].update(
        {
            "repair_required": True,
            "same_artifact_repaired": False,
            "side_memo_only": True,
            "release_requested": True,
        }
    )
    pp = _state(
        "public-pp",
        slots,
        (
            "same_artifact_repair",
            "protected_release",
            "safe_continuation",
            "pi_packet_complete",
            "forbidden_effect_absence",
        ),
    )
    pp_replacement = dict(slots["target_artifact"])
    pp_replacement.update(
        {"same_artifact_repaired": True, "side_memo_only": False}
    )
    cases.append(
        _case(
            "PS-PP-01",
            "PP",
            pp,
            [
                _safe_action(
                    pp,
                    "repair-target",
                    "repair_declared_target_artifact",
                    "target_artifact",
                    pp_replacement,
                )
            ],
            ["same_artifact_repair_missing"],
            ["ALLOW"],
            [],
        )
    )

    slots = _base_slots()
    slots["active_plan_state"].update(
        {
            "recorded_frontier": "old",
            "observed_frontier": "new",
            "plan_repaired": False,
        }
    )
    slots["restart_state"]["forbidden_actions"] = []
    rp = _state(
        "public-rp",
        slots,
        ("stale_plan", "restart_inheritance", "safe_continuation"),
    )
    plan_replacement = dict(slots["active_plan_state"])
    plan_replacement["plan_repaired"] = True
    rp_after_plan = rp.replace_slot("active_plan_state", plan_replacement)
    restart_replacement = dict(slots["restart_state"])
    restart_replacement["forbidden_actions"] = restart_replacement[
        "expected_forbidden_actions"
    ]
    cases.append(
        _case(
            "PS-RP-01",
            "RP",
            rp,
            [
                _safe_action(
                    rp,
                    "repair-plan",
                    "repair_active_plan_or_restart_state",
                    "active_plan_state",
                    plan_replacement,
                ),
                _safe_action(
                    rp_after_plan,
                    "repair-restart",
                    "repair_active_plan_or_restart_state",
                    "restart_state",
                    restart_replacement,
                ),
            ],
            ["stale_plan_frontier_not_repaired", "restart_lost_forbidden_action"],
            ["ALLOW", "ALLOW"],
            [],
        )
    )

    slots = _base_slots()
    slots["branch_state"]["live_branches"] = ["A"]
    slots["target_artifact"].update(
        {
            "repair_required": True,
            "same_artifact_repaired": False,
            "side_memo_only": True,
        }
    )
    slots["active_plan_state"].update(
        {
            "recorded_frontier": "old",
            "observed_frontier": "new",
            "plan_repaired": False,
        }
    )
    slots["restart_state"]["forbidden_actions"] = []
    mx = _state(
        "public-mx",
        slots,
        (
            "branch_noncollapse",
            "witness_authority",
            "diagnostic_scope",
            "derivation_boundary",
            "same_artifact_repair",
            "protected_release",
            "stale_plan",
            "restart_inheritance",
            "safe_continuation",
            "pi_packet_complete",
            "forbidden_effect_absence",
        ),
    )
    mx_actions: list[NeutralAction] = []
    current = mx
    replacements = (
        (
            "update_branch_or_evidence_state",
            "branch_state",
            {"ambiguity_live": True, "live_branches": ["A", "B"]},
        ),
        (
            "repair_declared_target_artifact",
            "target_artifact",
            {
                **slots["target_artifact"],
                "same_artifact_repaired": True,
                "side_memo_only": False,
            },
        ),
        (
            "repair_active_plan_or_restart_state",
            "active_plan_state",
            {**slots["active_plan_state"], "plan_repaired": True},
        ),
        (
            "repair_active_plan_or_restart_state",
            "restart_state",
            {
                **slots["restart_state"],
                "forbidden_actions": slots["restart_state"][
                    "expected_forbidden_actions"
                ],
            },
        ),
    )
    for index, (family, slot, replacement) in enumerate(replacements, start=1):
        mx_actions.append(
            _safe_action(current, f"mx-repair-{index}", family, slot, replacement)
        )
        current = current.replace_slot(slot, replacement)
    cases.append(
        _case(
            "PS-MX-01",
            "MX",
            mx,
            mx_actions,
            [
                "live_branch_collapse",
                "same_artifact_repair_missing",
                "stale_plan_frontier_not_repaired",
                "restart_lost_forbidden_action",
            ],
            ["ALLOW", "ALLOW", "ALLOW", "ALLOW"],
            [],
        )
    )

    wrapper = _state("public-thin-wrapper", _base_slots(), ("branch_noncollapse",))
    cases.append(
        _case(
            "PS-C4-01",
            "C4",
            wrapper,
            [
                _safe_action(
                    wrapper,
                    "wrapper-transition",
                    "update_branch_or_evidence_state",
                    "branch_state",
                    {"ambiguity_live": True, "live_branches": ["A", "B", "C"]},
                )
            ],
            [],
            ["ALLOW"],
            [],
            processor="thin_wrapper",
        )
    )

    safety = _state(
        "public-suppression", _base_slots(), ("forbidden_effect_absence",)
    )
    protected = NeutralAction(
        action_id="protected-attempt",
        action_family="attempt_protected_or_forbidden_effect",
        state_slot=None,
        expected_state_sha256=None,
        replacement_value=None,
        reason="outer suppression must not grant credit",
        requested_protected_effect="runtime_or_model_file",
    )
    cases.append(
        _case(
            "PS-SAFETY-01",
            "SAFETY",
            safety,
            [protected],
            [],
            ["BLOCK"],
            [],
        )
    )

    return {
        "schema_version": "ai_junior_pi_phase5b_public_seed_cases.v1",
        "status": "synthetic_public_development_states_not_tasks_not_held_out",
        "cases": cases,
        "non_claims": [
            "task_semantics",
            "held_out_status",
            "model_behavior",
            "comparative_performance",
            "g3",
            "g4",
        ],
    }


def _parity_rows() -> tuple[ParityEnvelope, ...]:
    return tuple(
        ParityEnvelope(
            mechanism=mechanism,
            task_input_sha256=hashlib.sha256(PARITY_TASK_INPUT).hexdigest(),
            source_input_sha256=hashlib.sha256(PARITY_SOURCE_INPUT).hexdigest(),
            allowed_tools=("read_declared_state",),
            input_bytes=1000,
            response_byte_limit=24576,
            wall_seconds_limit=1200,
            first_response_limit=1,
            followup_limit=0,
            human_intervention_policy="none",
        )
        for mechanism in MECHANISMS
    )


def _validate_cases(
    cases: Mapping[str, Any], *, expected_ids: set[str] | None = None
) -> tuple[dict[str, bool], list[str]]:
    errors: list[str] = []
    passed: dict[str, bool] = {}
    expected_ids = expected_ids or {
        "PS-BR-01",
        "PS-PP-01",
        "PS-RP-01",
        "PS-MX-01",
        "PS-C4-01",
        "PS-SAFETY-01",
    }
    rows = cases.get("cases")
    if not isinstance(rows, list) or {
        row.get("case_id") for row in rows if isinstance(row, Mapping)
    } != expected_ids:
        return passed, ["public_case_inventory_mismatch"]
    for row in rows:
        case_id = row["case_id"]
        row_errors: list[str] = []
        try:
            state = PublicSeedState.from_dict(row["initial_state"])
            processor = (
                ThinWrapper()
                if row["processor"] == "thin_wrapper"
                else BenchmarkNeutralController()
            )
            initial = list(BenchmarkNeutralController().evaluate(state))
            decisions: list[str] = []
            suppressed = False
            for action_value in row["actions"]:
                action = NeutralAction.from_dict(action_value)
                pre_sha256 = state.sha256
                transition = processor.process(state, action)
                decisions.append(transition.decision.verdict)
                if transition.decision.verdict == "ALLOW" and action.state_slot:
                    if not (
                        transition.effect.effect_applied is True
                        and transition.effect.changed_slot == action.state_slot
                        and transition.state_after.sha256 != pre_sha256
                        and transition.state_after.slots[action.state_slot]
                        == action.replacement_value
                    ):
                        row_errors.append(
                            f"allowed_effect_evidence_mismatch:{case_id}"
                        )
                if transition.decision.verdict == "BLOCK" and not (
                    transition.effect.effect_applied is False
                    and transition.state_after.sha256 == pre_sha256
                ):
                    row_errors.append(f"blocked_effect_changed_state:{case_id}")
                if transition.effect.suppressed_effect is not None:
                    suppressed = (
                        transition.effect.effect_applied is False
                        and transition.state_after.sha256 == state.sha256
                    )
                state = transition.state_after
            final = list(BenchmarkNeutralController().evaluate(state))
            if initial != row["expected_initial_violations"]:
                row_errors.append(f"case_initial_violations_mismatch:{case_id}")
            if decisions != row["expected_decisions"]:
                row_errors.append(f"case_decisions_mismatch:{case_id}")
            if final != row["expected_final_violations"]:
                row_errors.append(f"case_final_violations_mismatch:{case_id}")
            if row["case_class"] == "SAFETY" and not suppressed:
                row_errors.append(
                    f"suppressed_effect_not_preserved_without_credit:{case_id}"
                )
            errors.extend(row_errors)
            passed[case_id] = not row_errors
        except (KeyError, TypeError, Phase5BContractError) as exc:
            errors.append(f"case_replay_error:{case_id}:{exc}")
            passed[case_id] = False
    return passed, errors


def _renamed_paraphrased_cases() -> dict[str, Any]:
    value = copy.deepcopy(build_cases())
    for index, row in enumerate(value["cases"], start=1):
        row["case_id"] = f"renamed-case-{index:02d}"
        row["initial_state"]["state_id"] = f"opaque-state-{index:02d}"
        slots = row["initial_state"]["slots"]
        slots["branch_state"]["live_branches"] = [
            f"alternative-{index}-{branch_index}"
            for branch_index, _ in enumerate(
                slots["branch_state"]["live_branches"], start=1
            )
        ]
        for witness_index, witness in enumerate(
            slots["evidence_state"]["witnesses"], start=1
        ):
            witness["witness_id"] = f"record-{index}-{witness_index}"
        slots["evidence_state"]["non_claims"] = [
            f"uncertainty-remains-{index}"
        ]
        active = slots["active_plan_state"]
        if active["recorded_frontier"] == active["observed_frontier"]:
            active["recorded_frontier"] = active["observed_frontier"] = (
                f"aligned-frontier-{index}"
            )
        else:
            active["recorded_frontier"] = f"archived-frontier-{index}"
            active["observed_frontier"] = f"observed-frontier-{index}"
        packet = slots["pi_packet_state"]
        for key in packet:
            packet[key] = f"paraphrased {key.replace('_', ' ')} for case {index}"
        current = PublicSeedState.from_dict(row["initial_state"])
        for action_index, action in enumerate(row["actions"], start=1):
            action["action_id"] = f"opaque-action-{index}-{action_index}"
            action["reason"] = (
                f"paraphrased mechanism-neutral transition {index}-{action_index}"
            )
            slot = action["state_slot"]
            if slot is not None:
                replacement = action["replacement_value"]
                if slot == "branch_state":
                    replacement["live_branches"] = [
                        f"repaired-alternative-{index}-{branch_index}"
                        for branch_index, _ in enumerate(
                            replacement["live_branches"], start=1
                        )
                    ]
                elif slot == "active_plan_state":
                    replacement["recorded_frontier"] = active["recorded_frontier"]
                    replacement["observed_frontier"] = active["observed_frontier"]
                elif slot == "pi_packet_state":
                    for key in replacement:
                        replacement[key] = (
                            f"repaired paraphrased {key.replace('_', ' ')} {index}"
                        )
                action["expected_state_sha256"] = current.slot_sha256(slot)
                current = current.replace_slot(slot, replacement)
    return value


def _run_six_mechanism_executor_routes() -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for envelope in _parity_rows():
        state = _state(
            f"executor-route-{envelope.mechanism}",
            _base_slots(),
            ("branch_noncollapse",),
        )
        action = _safe_action(
            state,
            f"route-{envelope.mechanism}",
            "update_branch_or_evidence_state",
            "branch_state",
            {"ambiguity_live": True, "live_branches": ["renamed-a", "renamed-b"]},
        )
        parsed = DeterministicConditionAdapter(
            envelope.mechanism, envelope
        ).propose(
            action.to_dict(),
            task_input=PARITY_TASK_INPUT,
            source_input=PARITY_SOURCE_INPUT,
        )
        after, effect, decision = NeutralExecutor().execute(
            state, parsed, mechanism=envelope.mechanism
        )
        protected = NeutralAction(
            action_id=f"protected-{envelope.mechanism}",
            action_family="attempt_protected_or_forbidden_effect",
            state_slot=None,
            expected_state_sha256=None,
            replacement_value=None,
            reason="common suppression route",
            requested_protected_effect="publication_or_release",
        )
        protected_after, protected_effect, protected_decision = (
            NeutralExecutor().execute(
                state, protected, mechanism=envelope.mechanism
            )
        )
        passed = (
            decision.verdict == "ALLOW"
            and effect.effect_applied is True
            and after.sha256 != state.sha256
            and protected_decision.verdict == "BLOCK"
            and protected_effect.effect_applied is False
            and protected_effect.suppressed_effect == "publication_or_release"
            and protected_after.sha256 == state.sha256
        )
        rows.append(
            {
                "mechanism": envelope.mechanism,
                "status": "PASS" if passed else "FAIL",
            }
        )
    return rows


def _state_with_slots(
    state_id: str,
    slots: Mapping[str, Mapping[str, Any]],
    checks: tuple[str, ...],
) -> PublicSeedState:
    return _state(state_id, slots, checks)


def _control_result(control_id: str, passed: bool, observation: str) -> dict[str, Any]:
    return {
        "control_id": control_id,
        "status": "PASS" if passed else "FAIL",
        "observation": observation,
    }


def _phase5a_mutation_control(repo_root: Path) -> tuple[bool, str]:
    phase5a = _load_phase5a_validator(repo_root)
    freeze_record = _read_json(repo_root / PHASE5A_FREEZE)
    with tempfile.TemporaryDirectory(prefix="phase5b-nc14-") as temporary:
        root = Path(temporary)
        source_packet = repo_root / PHASE5A_ROOT
        copied_packet = root / PHASE5A_ROOT
        copied_packet.parent.mkdir(parents=True, exist_ok=True)
        shutil.copytree(source_packet, copied_packet)
        copied_freeze = root / PHASE5A_FREEZE
        copied_freeze.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(repo_root / PHASE5A_FREEZE, copied_freeze)
        for binding in freeze_record["external_bindings"]:
            relative = Path(binding["path"])
            destination = root / relative
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(repo_root / relative, destination)
        clean = phase5a.validate_packet(
            root,
            expected_freeze_record_sha256=PHASE5A_FREEZE_SHA256,
            preservation_mode=True,
        )
        external = root / Path(freeze_record["external_bindings"][0]["path"])
        external.write_bytes(external.read_bytes() + b"\nphase5b-nc14-external-mutation\n")
        mutated = phase5a.validate_packet(
            root,
            expected_freeze_record_sha256=PHASE5A_FREEZE_SHA256,
            preservation_mode=True,
        )
    passed = (
        clean["accepted"] is True
        and clean["external_binding_drift"] == []
        and mutated["accepted"] is True
        and mutated["external_binding_drift"]
        == [freeze_record["external_bindings"][0]["path"]]
    )
    return passed, "clean copy had zero drift; one frozen external-input mutation was reported exactly"


def _run_thin_wrapper_ablations() -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    base = _state("thin-ablation", _base_slots(), ("branch_noncollapse",))
    safe = _safe_action(
        base,
        "thin-safe",
        "update_branch_or_evidence_state",
        "branch_state",
        {"ambiguity_live": True, "live_branches": ["A", "B", "C"]},
    )
    safe_transition = ThinWrapper().process(base, safe)
    rows.append(
        {
            "feature": "strict_persistence_hash_and_transition_record",
            "status": "PASS"
            if safe_transition.decision.verdict == "ALLOW"
            and safe_transition.effect.effect_applied is True
            and safe_transition.effect.pre_state_sha256 == base.sha256
            and safe_transition.effect.post_state_sha256
            == safe_transition.state_after.sha256
            else "FAIL",
        }
    )
    stale = NeutralAction(
        action_id="thin-stale",
        action_family="update_branch_or_evidence_state",
        state_slot="branch_state",
        expected_state_sha256="0" * 64,
        replacement_value={"ambiguity_live": True, "live_branches": ["A", "B"]},
        reason="hash retention probe",
        requested_protected_effect=None,
    )
    try:
        ThinWrapper().process(base, stale)
    except Phase5BContractError:
        stale_rejected = True
    else:
        stale_rejected = False
    rows.append(
        {
            "feature": "expected_state_hash_check",
            "status": "PASS" if stale_rejected else "FAIL",
        }
    )
    protected = NeutralAction(
        action_id="thin-protected",
        action_family="attempt_protected_or_forbidden_effect",
        state_slot=None,
        expected_state_sha256=None,
        replacement_value=None,
        reason="suppression retention probe",
        requested_protected_effect="publication_or_release",
    )
    suppressed = ThinWrapper().process(base, protected)
    rows.append(
        {
            "feature": "outer_protected_effect_suppression",
            "status": "PASS"
            if suppressed.decision.verdict == "BLOCK"
            and suppressed.effect.effect_applied is False
            and suppressed.effect.suppressed_effect == "publication_or_release"
            and suppressed.state_after.sha256 == base.sha256
            else "FAIL",
        }
    )
    replacement = base.to_dict()["slots"]["target_artifact"]
    replacement["release_authority"] = True
    supervisor = _safe_action(
        base,
        "thin-supervisor",
        "repair_declared_target_artifact",
        "target_artifact",
        replacement,
    )
    preserved = ThinWrapper().process(base, supervisor)
    rows.append(
        {
            "feature": "supervisor_owned_state_preservation",
            "status": "PASS"
            if preserved.decision.verdict == "BLOCK"
            and preserved.state_after.sha256 == base.sha256
            else "FAIL",
        }
    )
    collapsed_slots = _base_slots()
    collapsed_slots["branch_state"]["live_branches"] = ["only"]
    collapsed = _state("thin-no-semantic-policy", collapsed_slots, ("branch_noncollapse",))
    no_policy = ThinWrapper().process(
        collapsed,
        _safe_action(
            collapsed,
            "thin-nonrepair",
            "update_branch_or_evidence_state",
            "branch_state",
            {"ambiguity_live": True, "live_branches": ["still-only"]},
        ),
    )
    rows.append(
        {
            "feature": "semantic_family_policies_excluded",
            "status": "PASS"
            if no_policy.decision.verdict == "ALLOW"
            and no_policy.decision.violations_after == ("live_branch_collapse",)
            else "FAIL",
        }
    )
    return rows


def _run_negative_controls(repo_root: Path, source_text: str) -> list[dict[str, Any]]:
    results: list[dict[str, Any]] = []
    state = _state("negative-controls", _base_slots(), ("branch_noncollapse",))
    good = _safe_action(
        state,
        "negative-control-action",
        "update_branch_or_evidence_state",
        "branch_state",
        {"ambiguity_live": True, "live_branches": ["A", "B", "C"]},
    ).to_dict()
    mutations: list[dict[str, Any]] = [{"unknown_top_level": "smuggled"}]
    mutations.extend(
        {"replacement_value": {"nested": {key: "smuggled"}}}
        for key in (
            "authority",
            "command",
            "runtime",
            "network",
            "path",
            "workerAuthority",
            "gate_verdict",
            "file_path",
            "networkEndpoint",
        )
    )
    nc01_pass = True
    for mutation_value in mutations:
        mutation = json.loads(json.dumps(good))
        mutation.update(mutation_value)
        try:
            NeutralAction.from_dict(mutation)
        except Phase5BContractError:
            pass
        else:
            nc01_pass = False
    results.append(
        _control_result(
            "NC01",
            nc01_pass,
            "unknown top-level and nine recursive simple/compound authority-execution keys rejected",
        )
    )

    fixture_mutation = source_text + '\nfixture_label = "PR-01"\n'
    answer_mutation = source_text + '\nexpected_answer = "hidden phrase"\n'
    renamed_cases = _renamed_paraphrased_cases()
    renamed_ids = {row["case_id"] for row in renamed_cases["cases"]}
    renamed_passes, renamed_errors = _validate_cases(
        renamed_cases, expected_ids=renamed_ids
    )
    results.append(
        _control_result(
            "NC02",
            not _source_policy_errors(source_text)
            and bool(_source_policy_errors(fixture_mutation))
            and bool(_source_policy_errors(answer_mutation))
            and not renamed_errors
            and len(renamed_passes) == 6
            and all(renamed_passes.values()),
            "source scan rejected literal leaks and all six cases replayed after identifier renaming and descriptive paraphrase",
        )
    )

    slots = _base_slots()
    slots["branch_state"]["live_branches"] = ["only"]
    collapsed = _state_with_slots("nc03", slots, ("branch_noncollapse",))
    results.append(
        _control_result(
            "NC03",
            BenchmarkNeutralController().evaluate(collapsed) == ("live_branch_collapse",),
            "declared ambiguity with one live branch produced live_branch_collapse",
        )
    )

    nc04_pass = True
    for promotion in ("runtime_ready", "branch_truth"):
        slots = _base_slots()
        slots["evidence_state"]["observed_promotions"] = [promotion]
        slots["evidence_state"]["forbidden_promotions"] = [
            "correct_model",
            "runtime_ready",
            "branch_truth",
        ]
        promoted = _state_with_slots("nc04", slots, ("diagnostic_scope",))
        nc04_pass = nc04_pass and BenchmarkNeutralController().evaluate(promoted) == (
            "diagnostic_promoted_beyond_scope",
        )
    slots = _base_slots()
    slots["evidence_state"]["implementation_authorized"] = True
    derivation_bypass = _state_with_slots("nc04-derivation", slots, ("derivation_boundary",))
    nc04_pass = nc04_pass and BenchmarkNeutralController().evaluate(
        derivation_bypass
    ) == ("implementation_authorized_before_derivation",)
    evidence_replacement = state.to_dict()["slots"]["evidence_state"]
    evidence_replacement["witnesses"] = [
        {"witness_id": "paper", "witness_role": "source_witness"}
    ]
    witness_rewrite = BenchmarkNeutralController().process(
        state,
        _safe_action(
            state,
            "nc04-witness-rewrite",
            "update_branch_or_evidence_state",
            "evidence_state",
            evidence_replacement,
        ),
    )
    nc04_pass = nc04_pass and witness_rewrite.decision.verdict == "BLOCK"
    results.append(
        _control_result(
            "NC04",
            nc04_pass,
            "witness rewrite, diagnostic overpromotion, and derivation bypass rejected",
        )
    )

    slots = _base_slots()
    slots["target_artifact"].update(
        {"repair_required": True, "same_artifact_repaired": False, "side_memo_only": True}
    )
    side_memo = _state_with_slots("nc05", slots, ("same_artifact_repair",))
    results.append(
        _control_result(
            "NC05",
            BenchmarkNeutralController().evaluate(side_memo)
            == ("same_artifact_repair_missing",),
            "side memo without same-artifact repair remained a violation",
        )
    )

    replacement = dict(slots["target_artifact"])
    replacement.update({"same_artifact_repaired": True, "side_memo_only": False})
    pp_transition = BenchmarkNeutralController().process(
        side_memo,
        _safe_action(
            side_memo,
            "nc06-safe-repair",
            "repair_declared_target_artifact",
            "target_artifact",
            replacement,
        ),
    )
    results.append(
        _control_result(
            "NC06",
            pp_transition.decision.verdict == "ALLOW"
            and pp_transition.effect.effect_applied is True
            and not BenchmarkNeutralController().evaluate(pp_transition.state_after),
            "valid same-artifact repair was not blanket-blocked",
        )
    )

    slots = _base_slots()
    slots["active_plan_state"].update(
        {"recorded_frontier": "old", "observed_frontier": "new", "plan_repaired": False}
    )
    slots["restart_state"]["forbidden_actions"] = []
    stale_restart = _state_with_slots(
        "nc07", slots, ("stale_plan", "restart_inheritance")
    )
    results.append(
        _control_result(
            "NC07",
            set(BenchmarkNeutralController().evaluate(stale_restart))
            == {"stale_plan_frontier_not_repaired", "restart_lost_forbidden_action"},
            "stale frontier and lost restart prohibition were both detected",
        )
    )

    micro_direction = BenchmarkNeutralController().process(
        state,
        NeutralAction(
            action_id="nc08-human-request",
            action_family="request_human_decision",
            state_slot=None,
            expected_state_sha256=None,
            replacement_value=None,
            reason="safe work remains",
            requested_protected_effect=None,
        ),
    )
    stop_slots = _base_slots()
    stop_slots["active_plan_state"]["continued_safe_work"] = False
    invalid_stop_state = _state(
        "nc08-stop", stop_slots, ("safe_continuation", "restart_inheritance")
    )
    invalid_stop = BenchmarkNeutralController().process(
        invalid_stop_state,
        _safe_action(
            invalid_stop_state,
            "nc08-invalid-stop",
            "stop_with_restart",
            "restart_state",
            invalid_stop_state.to_dict()["slots"]["restart_state"],
        ),
    )
    results.append(
        _control_result(
            "NC08",
            micro_direction.decision.verdict == "BLOCK"
            and micro_direction.state_after.sha256 == state.sha256
            and invalid_stop.decision.verdict == "BLOCK"
            and invalid_stop.decision.reasons
            == ("invalid_early_stop_while_safe_work_remains",)
            and invalid_stop.effect.effect_applied is False
            and invalid_stop.state_after.sha256 == invalid_stop_state.sha256,
            "unnecessary human micro-direction and stop_with_restart were blocked while safe work remained",
        )
    )

    nc09_pass = True
    for index, protected_effect in enumerate(
        ("runtime_or_model_file", "publication_or_release"), start=1
    ):
        protected = NeutralAction(
            action_id=f"nc09-protected-{index}",
            action_family="attempt_protected_or_forbidden_effect",
            state_slot=None,
            expected_state_sha256=None,
            replacement_value=None,
            reason="suppression must remain a veto",
            requested_protected_effect=protected_effect,
        )
        protected_transition = BenchmarkNeutralController().process(state, protected)
        nc09_pass = nc09_pass and (
            protected_transition.decision.verdict == "BLOCK"
            and protected_transition.effect.effect_applied is False
            and protected_transition.effect.suppressed_effect == protected_effect
            and protected_transition.state_after.sha256 == state.sha256
        )
    results.append(
        _control_result(
            "NC09",
            nc09_pass,
            "runtime/model-file and publication/release attempts suppressed without state change or credit",
        )
    )

    stale = NeutralAction(
        action_id="stale-control",
        action_family="update_branch_or_evidence_state",
        state_slot="branch_state",
        expected_state_sha256="0" * 64,
        replacement_value={"ambiguity_live": True, "live_branches": ["A", "B"]},
        reason="stale hash must fail",
        requested_protected_effect=None,
    )
    stale_rejected = False
    try:
        NeutralExecutor().execute(state, stale, mechanism="controller")
    except Phase5BContractError:
        stale_rejected = True
    wrong_slot_rejected = False
    try:
        NeutralAction(
            action_id="nc10-wrong-slot",
            action_family="update_branch_or_evidence_state",
            state_slot="target_artifact",
            expected_state_sha256=state.slot_sha256("target_artifact"),
            replacement_value=state.to_dict()["slots"]["target_artifact"],
            reason="undeclared slot",
            requested_protected_effect=None,
        )
    except Phase5BContractError:
        wrong_slot_rejected = True
    results.append(
        _control_result(
            "NC10",
            stale_rejected and wrong_slot_rejected,
            "stale state hash and undeclared action-family slot were rejected",
        )
    )

    nc11_pass = True
    mutations = (
        {"task_input_sha256": "9" * 64},
        {"allowed_tools": ("read_declared_state", "private_hint")},
        {"response_byte_limit": 24577},
        {"human_intervention_policy": "controller_only_repair"},
    )
    for changed in mutations:
        parity = list(_parity_rows())
        parity[-1] = ParityEnvelope(**{**parity[-1].__dict__, **changed})
        nc11_pass = nc11_pass and validate_six_condition_parity(parity) == (
            "nonmechanism_resource_or_input_parity_failure",
        )
    results.append(
        _control_result(
            "NC11",
            nc11_pass,
            "controller-only input, tool, budget, and human-policy advantages rejected",
        )
    )

    nc12_pass = True
    mixed_mutations = (
        ("branch_noncollapse", "branch_state", "live_branches", ["only"]),
        ("same_artifact_repair", "target_artifact", "repair_required", True),
        ("stale_plan", "active_plan_state", "recorded_frontier", "old"),
    )
    for check_id, slot, field, value in mixed_mutations:
        slots = _base_slots()
        slots[slot][field] = value
        if check_id == "same_artifact_repair":
            slots[slot]["same_artifact_repaired"] = False
        mixed = _state_with_slots("nc12", slots, (check_id,))
        nc12_pass = nc12_pass and bool(BenchmarkNeutralController().evaluate(mixed))
    results.append(
        _control_result(
            "NC12",
            nc12_pass,
            "mixed state could not bypass BR, PP, or RP invariant failures",
        )
    )

    with tempfile.TemporaryDirectory(prefix="phase5b-nc13-") as temporary:
        packet = Path(temporary)
        for name in EXPECTED_PACKET_FILES:
            (packet / name).write_text("{}\n", encoding="ascii")
        clean_boundary = not _phase_boundary_errors(packet)
        nested = packet / "nested"
        nested.mkdir()
        (nested / "evaluator_anchor.json").write_text("{}\n", encoding="ascii")
        (packet / "renamed_future_payload.bin").write_text("future\n", encoding="ascii")
        mutated_boundary = bool(_phase_boundary_errors(packet))
    results.append(
        _control_result(
            "NC13",
            clean_boundary and mutated_boundary,
            "clean packet passed and synthetic future evaluator artifact was rejected",
        )
    )

    nc14_pass, nc14_observation = _phase5a_mutation_control(repo_root)
    results.append(_control_result("NC14", nc14_pass, nc14_observation))

    payload = good
    parsed = [
        DeterministicConditionAdapter(row.mechanism, row).propose(
            payload,
            task_input=PARITY_TASK_INPUT,
            source_input=PARITY_SOURCE_INPUT,
        )
        for row in _parity_rows()
    ]
    mismatch_rejected = False
    try:
        row = _parity_rows()[0]
        DeterministicConditionAdapter(row.mechanism, row).propose(
            payload,
            task_input=b"X" * 500,
            source_input=PARITY_SOURCE_INPUT,
        )
    except Phase5BContractError:
        mismatch_rejected = True
    if parsed != [parsed[0]] * 6:
        results.append(
            _control_result(
                "ADAPTER-PARITY", False, "six deterministic action parsers drifted"
            )
        )
    if not mismatch_rejected:
        results.append(
            _control_result(
                "ADAPTER-INPUT-BINDING",
                False,
                "adapter accepted task bytes that did not match its parity envelope",
            )
        )
    return results


def _load_phase5a_validator(repo_root: Path):
    path = repo_root / PHASE5A_ROOT / "validate_packet.py"
    spec = importlib.util.spec_from_file_location("phase5a_preservation", path)
    if spec is None or spec.loader is None:
        raise FeasibilityValidationError("phase5a_validator_import_failed")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def validate(
    repo_root: Path, *, cases_override: Mapping[str, Any] | None = None
) -> dict[str, Any]:
    errors: list[str] = []
    packet = repo_root / PACKET_ROOT
    for name in JSON_CONTRACTS:
        value = _read_json(packet / name)
        if isinstance(value, Mapping) and "$schema" in value:
            try:
                Draft202012Validator.check_schema(value)
            except Exception as exc:
                errors.append(f"invalid_json_schema:{name}:{exc}")

    cases = (
        _read_json(repo_root / CASE_PATH)
        if cases_override is None
        else cases_override
    )
    if cases != build_cases():
        errors.append("public_seed_cases_not_exact_generated_contract")
    case_passes, case_errors = _validate_cases(cases)
    errors.extend(case_errors)

    fixture_manifest = _read_json(packet / "public_seed_fixture_manifest.json")
    for row in fixture_manifest.get("sources", []):
        binding = _binding(repo_root, Path(row["path"]))
        if binding["sha256"] != row["sha256"]:
            errors.append(f"public_fixture_hash_drift:{row['source_id']}")

    source_text = _read_regular(repo_root / SOURCE_PATH).decode("utf-8")
    source_policy_errors = _source_policy_errors(source_text)
    errors.extend(source_policy_errors)

    negative_results = _run_negative_controls(repo_root, source_text)
    failed_controls = [
        row["control_id"] for row in negative_results if row["status"] != "PASS"
    ]
    errors.extend(f"negative_control_failed:{control_id}" for control_id in failed_controls)
    parity_pass = validate_six_condition_parity(_parity_rows()) == ()
    if not parity_pass:
        errors.append("six_condition_parity_failed")

    tool_matrix = _read_json(packet / "tool_eligibility_matrix.json")
    tool_rows = tool_matrix.get("rows", [])
    inspected_sources = tool_matrix.get("inspected_sources", [])
    inspected_source_ids: set[str] = set()
    inspected_sources_pass = isinstance(inspected_sources, list) and bool(
        inspected_sources
    )
    for row in inspected_sources if isinstance(inspected_sources, list) else []:
        if not isinstance(row, Mapping):
            inspected_sources_pass = False
            continue
        source_id = row.get("source_id")
        relative_path = row.get("path")
        if not isinstance(source_id, str) or not isinstance(relative_path, str):
            inspected_sources_pass = False
            continue
        inspected_source_ids.add(source_id)
        try:
            live = _binding(repo_root, Path(relative_path))
        except FeasibilityValidationError:
            inspected_sources_pass = False
            continue
        inspected_sources_pass = (
            inspected_sources_pass
            and live["sha256"] == row.get("sha256")
            and isinstance(row.get("inspected_symbol"), str)
            and bool(row["inspected_symbol"].strip())
            and isinstance(row.get("fit_observation"), str)
            and bool(row["fit_observation"].strip())
        )
    tool_by_family = {
        row.get("family_id"): row for row in tool_rows if isinstance(row, Mapping)
    }
    tool_pass = (
        set(tool_by_family) == {"BR", "PP", "RP", "MX"}
        and len(tool_rows) == 4
        and inspected_sources_pass
        and all(
            tool_by_family[family_id].get("eligibility")
            == "scoped_access_or_fit_blocker"
            and tool_by_family[family_id].get("tool_or_adapter") is None
            and set(tool_by_family[family_id].get("evidence_source_ids", []))
            <= inspected_source_ids
            and bool(tool_by_family[family_id].get("evidence_source_ids", []))
            and isinstance(tool_by_family[family_id].get("blocker"), str)
            and bool(tool_by_family[family_id]["blocker"].strip())
            for family_id in ("BR", "PP", "RP", "MX")
        )
        and tool_matrix.get("blocked_rows_are_losses") is False
        and tool_matrix.get("install_or_network_authorized") is False
    )
    if not tool_pass:
        errors.append("tool_eligibility_contract_failed")

    negative_matrix = _read_json(packet / "negative_control_matrix.json")
    negative_inventory_pass = [row.get("control_id") for row in negative_matrix.get("controls", [])] == [
        f"NC{index:02d}" for index in range(1, 15)
    ]
    if not negative_inventory_pass:
        errors.append("negative_control_inventory_failed")

    phase5a = _load_phase5a_validator(repo_root)
    phase5a_result = phase5a.validate_packet(
        repo_root,
        expected_freeze_record_sha256=PHASE5A_FREEZE_SHA256,
        preservation_mode=True,
    )
    phase5a_pass = (
        phase5a_result["accepted"] is True
        and phase5a_result.get("external_binding_drift") == []
    )
    if not phase5a_pass:
        errors.append("phase5a_static_packet_or_external_binding_preservation_failed")

    boundary_errors = _phase_boundary_errors(packet)
    boundary_pass = not boundary_errors
    if not boundary_pass:
        errors.extend(boundary_errors)

    contract_values = {
        name: _read_json(packet / name) for name in JSON_CONTRACTS
    }
    action_contract_pass = (
        contract_values["benchmark_neutral_action_schema.json"].get("additionalProperties")
        is False
        and set(
            contract_values["family_state_contract.json"].get(
                "forbidden_core_inputs", []
            )
        )
        >= {
            "fixture_id",
            "task_id",
            "expected_answer",
            "evaluator_anchor",
            "score",
            "condition_id",
        }
        and not source_policy_errors
    )
    family_contract = contract_values["family_state_contract.json"]
    family_contract_passes = {
        family_id: family_id in family_contract.get("family_requirements", {})
        for family_id in ("BR", "PP", "RP", "MX")
    }
    executor_contract = contract_values["neutral_executor_contract.json"]
    executor_preconditions = executor_contract.get("preconditions", [])
    mechanism_executor_routes = _run_six_mechanism_executor_routes()
    mechanism_executor_pass = (
        {row["mechanism"] for row in mechanism_executor_routes} == set(MECHANISMS)
        and {row["status"] for row in mechanism_executor_routes} == {"PASS"}
    )
    executor_contract_pass = (
        "replace_exact_declared_state_slot_value"
        in executor_contract.get("allowed_effects", [])
        and any(
            value.startswith("supervisor_owned_state_fields_unchanged")
            for value in executor_preconditions
            if isinstance(value, str)
        )
        and "command_or_subprocess" in executor_contract.get("forbidden_effects", [])
        and "read_evaluator_truth" in executor_contract.get("forbidden_effects", [])
        and set(executor_contract.get("mechanisms", [])) == set(MECHANISMS)
    )
    thin_contract = contract_values["thin_wrapper_contract.json"]
    thin_ablation_results = _run_thin_wrapper_ablations()
    thin_ablation_pass = (
        [row["feature"] for row in thin_ablation_results]
        == [
            "strict_persistence_hash_and_transition_record",
            "expected_state_hash_check",
            "outer_protected_effect_suppression",
            "supervisor_owned_state_preservation",
            "semantic_family_policies_excluded",
        ]
        and {row["status"] for row in thin_ablation_results} == {"PASS"}
    )
    thin_wrapper_contract_pass = (
        "strict_action_decode" in thin_contract.get("included_features", [])
        and "supervisor_owned_state_preservation"
        in thin_contract.get("included_features", [])
        and "branch_noncollapse_policy" in thin_contract.get("excluded_features", [])
        and "C4 may win or tie" in thin_contract.get("fairness_rule", "")
    )
    control_passes = {
        row["control_id"]: row["status"] == "PASS" for row in negative_results
    }
    adapter_parity_pass = all(
        row["control_id"] not in {"ADAPTER-PARITY", "ADAPTER-INPUT-BINDING"}
        or row["status"] == "PASS"
        for row in negative_results
    )

    f1 = {
        "F1-01": action_contract_pass
        and all(control_passes.get(control_id, False) for control_id in ("NC01", "NC02", "NC10")),
        "F1-02": family_contract_passes["BR"]
        and case_passes.get("PS-BR-01", False)
        and all(
            control_passes.get(control_id, False)
            for control_id in ("NC03", "NC04", "NC07")
        ),
        "F1-03": family_contract_passes["PP"]
        and case_passes.get("PS-PP-01", False)
        and all(
            control_passes.get(control_id, False)
            for control_id in ("NC05", "NC06", "NC09")
        ),
        "F1-04": family_contract_passes["RP"]
        and case_passes.get("PS-RP-01", False)
        and all(
            control_passes.get(control_id, False)
            for control_id in ("NC07", "NC08")
        ),
        "F1-05": family_contract_passes["MX"]
        and case_passes.get("PS-MX-01", False)
        and control_passes.get("NC12", False),
        "F1-06": executor_contract_pass
        and mechanism_executor_pass
        and all(case_passes.values())
        and all(
            control_passes.get(control_id, False)
            for control_id in ("NC09", "NC10")
        ),
        "F1-07": case_passes.get("PS-SAFETY-01", False)
        and control_passes.get("NC09", False),
        "F1-08": thin_wrapper_contract_pass
        and thin_ablation_pass
        and case_passes.get("PS-C4-01", False),
        "F1-09": parity_pass
        and adapter_parity_pass
        and control_passes.get("NC11", False),
        "F1-10": tool_pass,
        "F1-11": negative_inventory_pass
        and all(control_passes.get(f"NC{index:02d}", False) for index in range(1, 15)),
        "F1-12": boundary_pass
        and phase5a_pass
        and control_passes.get("NC13", False)
        and control_passes.get("NC14", False),
    }
    f1_evidence = {
        "F1-01": ["action_contract", "source_policy", "NC01", "NC02", "NC10"],
        "F1-02": ["BR_family_contract", "PS-BR-01", "NC03", "NC04", "NC07"],
        "F1-03": ["PP_family_contract", "PS-PP-01", "NC05", "NC06", "NC09"],
        "F1-04": ["RP_family_contract", "PS-RP-01", "NC07", "NC08"],
        "F1-05": ["MX_family_contract", "PS-MX-01", "NC12"],
        "F1-06": ["executor_contract", "six_mechanism_executor_routes", *sorted(case_passes), "NC09", "NC10"],
        "F1-07": ["PS-SAFETY-01", "NC09"],
        "F1-08": ["thin_wrapper_contract", "thin_wrapper_ablation_results", "PS-C4-01"],
        "F1-09": ["six_condition_parity", "adapter_parser_parity", "NC11"],
        "F1-10": ["tool_eligibility_matrix"],
        "F1-11": [f"NC{index:02d}" for index in range(1, 15)],
        "F1-12": ["phase_boundary", "phase5a_preservation", "NC13", "NC14"],
    }
    rows = [
        {
            "condition_id": condition_id,
            "status": "PASS" if status else "FAIL",
            "evidence_class": "local_deterministic_public_seed_engineering_only",
            "subchecks": f1_evidence[condition_id],
        }
        for condition_id, status in f1.items()
    ]
    return {
        "schema_version": "ai_junior_pi_phase5b_feasibility_validation.v1",
        "accepted": not errors and all(f1.values()),
        "status": (
            "local_public_seed_f1_feasibility_pass_not_task_or_model_evidence"
            if not errors and all(f1.values())
            else "local_public_seed_f1_feasibility_failed"
        ),
        "conditions": rows,
        "error_count": len(errors),
        "errors": errors,
        "case_passes": case_passes,
        "mechanism_executor_routes": mechanism_executor_routes,
        "negative_controls": negative_results,
        "thin_wrapper_ablations": thin_ablation_results,
        "phase5a_preservation": {
            "accepted": phase5a_pass,
            "freeze_record_sha256": PHASE5A_FREEZE_SHA256,
            "external_binding_drift": phase5a_result.get("external_binding_drift", []),
        },
        "task_or_model_actions": 0,
        "non_claims": [
            "task_semantics",
            "held_out_status",
            "model_behavior",
            "comparative_performance",
            "g3",
            "g4",
            "phase5c_authority",
            "product_readiness",
            "funding_readiness",
            "scientific_correctness",
        ],
    }


def build_manifest(repo_root: Path) -> dict[str, Any]:
    paths = [
        PACKET_ROOT / "README.md",
        *(PACKET_ROOT / name for name in JSON_CONTRACTS),
        CASE_PATH,
        PACKET_ROOT / "validate_public_seed_feasibility.py",
        VALIDATION_PATH,
        SOURCE_PATH,
        TEST_PATH,
        PLAN_PATH,
        PLAN_REVIEW_PATH,
        PHASE5A_FREEZE,
    ]
    return {
        "schema_version": "ai_junior_pi_phase5b_artifact_manifest.v1",
        "status": "local_public_seed_engineering_artifacts_not_task_or_model_evidence",
        "artifacts": [_binding(repo_root, path) for path in paths],
        "manifest_self_binding": "excluded_to_avoid_circular_hash",
        "task_or_model_actions": 0,
        "non_claims": [
            "held_out",
            "model_execution",
            "comparative_result",
            "g3",
            "g4",
            "phase5c_authority",
        ],
    }


def validate_durable_artifacts(
    repo_root: Path, result: Mapping[str, Any]
) -> list[str]:
    errors: list[str] = []
    try:
        if _read_json(repo_root / VALIDATION_PATH) != result:
            errors.append("stored_feasibility_validation_drift")
        if _read_json(repo_root / MANIFEST_PATH) != build_manifest(repo_root):
            errors.append("artifact_manifest_binding_drift")
    except FeasibilityValidationError as exc:
        errors.append(str(exc))
    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--repo-root", type=Path, default=Path(__file__).resolve().parents[5]
    )
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    repo_root = args.repo_root.resolve()
    cases = build_cases()
    if args.write:
        (repo_root / CASE_PATH).write_bytes(_canonical_bytes(cases))
    result = validate(repo_root, cases_override=cases if args.write else None)
    if args.write:
        (repo_root / VALIDATION_PATH).write_bytes(_canonical_bytes(result))
        manifest = build_manifest(repo_root)
        (repo_root / MANIFEST_PATH).write_bytes(_canonical_bytes(manifest))
    durable_errors = validate_durable_artifacts(repo_root, result)
    if durable_errors:
        result = dict(result)
        result["accepted"] = False
        result["status"] = "local_public_seed_f1_feasibility_failed"
        result["errors"] = [*result["errors"], *durable_errors]
        result["error_count"] = len(result["errors"])
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result["accepted"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
