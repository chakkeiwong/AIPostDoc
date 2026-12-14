from __future__ import annotations

import json
from pathlib import Path
from typing import Any


DECISION_KERNEL_SCHEMA_VERSION = "ai_postdoc_decision_kernel.v1"
DECISION_KERNEL_VALIDATION_SCHEMA_VERSION = "ai_postdoc_decision_kernel.validation.v1"

DEFAULT_THRESHOLDS = {
    "candidate_actions": 3,
    "first_order_issues": 2,
    "first_order_solutions": 2,
    "second_order_issues": 2,
    "second_order_solutions": 2,
}

ALLOWED_CLEAR_BLOCKER_TYPES = {
    "permission",
    "credential",
    "missing_artifact",
    "objective_conflict",
    "external_dependency",
    "safety",
    "write_access",
    "review_unavailable",
}

INVALID_CLEAR_BLOCKER_TYPES = {"uncertainty", "difficulty", "hard_task", "preference", "unknown_next_step"}

SCORE_FIELDS = {
    "contract_satisfaction",
    "goal_alignment",
    "substance_gain",
    "false_success_risk",
    "reversibility",
    "information_gain",
    "supervisor_babysitting_risk",
}


def validate_ai_postdoc_decision_plan(
    plan: dict[str, Any],
    *,
    thresholds: dict[str, int] | None = None,
) -> dict[str, Any]:
    limits = {**DEFAULT_THRESHOLDS, **(thresholds or {})}
    errors: list[str] = []
    warnings: list[str] = []

    if not isinstance(plan, dict):
        errors.append("decision plan must be a JSON object")
        return _payload(errors=errors, warnings=warnings, plan={})

    schema_version = plan.get("schema_version")
    if schema_version != DECISION_KERNEL_SCHEMA_VERSION:
        errors.append(f"schema_version must be {DECISION_KERNEL_SCHEMA_VERSION}")

    serious_task = bool(plan.get("serious_task"))
    if serious_task:
        _require_nonempty_string(plan, "task_class", errors)
        _require_nonempty_string(plan, "real_goal", errors)
        _require_nonempty_string(plan, "quality_standard", errors)
        _require_nonempty_list(plan, "anti_success_modes", errors)
        _validate_objective_output_contract(plan.get("objective_output_contract"), errors=errors)

    clear_blocker = _validate_clear_blocker(plan.get("clear_blocker_certificate"), errors=errors)
    if serious_task and not clear_blocker["valid"]:
        _validate_game_tree(plan, errors=errors, limits=limits)
    elif serious_task and clear_blocker["valid"]:
        warnings.append("valid clear-blocker certificate bypassed game-tree requirement")
    elif not serious_task:
        warnings.append("non-serious task: game-tree requirement not enforced")

    _validate_semantic_vetoes(plan, errors=errors)

    return _payload(
        errors=errors,
        warnings=warnings,
        plan=plan,
        clear_blocker_valid=clear_blocker["valid"],
    )


def validate_ai_postdoc_decision_plan_file(
    path: Path,
    *,
    thresholds: dict[str, int] | None = None,
) -> dict[str, Any]:
    artifact = path.expanduser().resolve()
    try:
        plan = json.loads(artifact.read_text(encoding="utf-8"))
    except OSError as exc:
        return _payload(errors=[f"could not read decision plan fixture: {exc}"], warnings=[], plan={}, artifact=artifact)
    except json.JSONDecodeError as exc:
        return _payload(errors=[f"decision plan fixture is not valid JSON: {exc}"], warnings=[], plan={}, artifact=artifact)
    payload = validate_ai_postdoc_decision_plan(plan, thresholds=thresholds)
    payload["artifact"] = str(artifact)
    return payload


def _validate_objective_output_contract(contract: Any, *, errors: list[str]) -> None:
    if not isinstance(contract, dict):
        errors.append("serious task requires objective_output_contract object")
        return
    for field in (
        "output_kind",
        "concrete_output",
        "intended_user_or_reader",
        "prior_state_to_improve_or_supersede",
        "required_delta",
        "validation_review_target",
    ):
        _require_nonempty_string(contract, field, errors, prefix="objective_output_contract")
    _require_nonempty_list(contract, "fake_progress_modes", errors, prefix="objective_output_contract")
    allowed = contract.get("allowed_intermediate_outputs", [])
    if allowed is not None and not isinstance(allowed, list):
        errors.append("objective_output_contract.allowed_intermediate_outputs must be a list when provided")


def _validate_clear_blocker(certificate: Any, *, errors: list[str]) -> dict[str, bool]:
    if not isinstance(certificate, dict) or not certificate.get("claimed"):
        return {"valid": False}

    before = len(errors)
    blocker_type = str(certificate.get("blocker_type", "")).strip()
    if blocker_type in INVALID_CLEAR_BLOCKER_TYPES:
        errors.append(f"clear_blocker_certificate.blocker_type is not a clear blocker: {blocker_type}")
    elif blocker_type not in ALLOWED_CLEAR_BLOCKER_TYPES:
        errors.append(f"clear_blocker_certificate.blocker_type is not allowed: {blocker_type}")

    for field in (
        "why_blocks_all_meaningful_progress",
        "why_alternatives_fail",
        "minimal_unblocker",
        "false_progress_risk_if_continued",
    ):
        _require_nonempty_string(certificate, field, errors, prefix="clear_blocker_certificate")
    _require_nonempty_list(certificate, "alternatives_checked", errors, prefix="clear_blocker_certificate")
    return {"valid": len(errors) == before}


def _validate_game_tree(plan: dict[str, Any], *, errors: list[str], limits: dict[str, int]) -> None:
    candidate_actions = plan.get("candidate_actions")
    if not isinstance(candidate_actions, list):
        errors.append("serious task requires candidate_actions list or valid clear-blocker certificate")
        return
    if len(candidate_actions) < limits["candidate_actions"]:
        errors.append(
            f"serious task requires at least {limits['candidate_actions']} candidate actions "
            "unless a valid clear-blocker certificate exists"
        )

    action_ids: list[str] = []
    for index, action in enumerate(candidate_actions):
        if not isinstance(action, dict):
            errors.append(f"candidate_actions[{index}] must be an object")
            continue
        action_id = _string_value(action.get("id"))
        if not action_id:
            errors.append(f"candidate_actions[{index}].id must be a non-empty string")
        else:
            action_ids.append(action_id)
        _require_nonempty_string(action, "action", errors, prefix=f"candidate_actions[{index}]")
        _require_nonempty_string(action, "expected_output_kind", errors, prefix=f"candidate_actions[{index}]")
        _validate_first_order_issues(action, errors=errors, limits=limits, action_label=action_id or str(index))

    selected_action_id = _string_value(plan.get("selected_action_id"))
    if not selected_action_id:
        errors.append("selected_action_id must be a non-empty string")
    elif selected_action_id not in action_ids:
        errors.append(f"selected_action_id does not match a candidate action: {selected_action_id}")

    _require_nonempty_string(plan, "selected_action_rationale", errors)
    _require_nonempty_string(plan, "selected_action_contract_evaluation", errors)
    _require_nonempty_string(plan, "stop_condition", errors)
    _validate_branch_scores(plan.get("branch_scores"), action_ids=action_ids, errors=errors)
    _validate_pruned_branches(plan.get("pruned_branches"), action_ids=action_ids, selected_action_id=selected_action_id, errors=errors)
    _validate_selected_action_contract_fit(plan, errors=errors)


def _validate_first_order_issues(
    action: dict[str, Any],
    *,
    errors: list[str],
    limits: dict[str, int],
    action_label: str,
) -> None:
    issues = action.get("first_order_issues")
    if not isinstance(issues, list):
        errors.append(f"candidate action {action_label} requires first_order_issues list")
        return
    if len(issues) < limits["first_order_issues"]:
        errors.append(f"candidate action {action_label} requires at least {limits['first_order_issues']} first-order issues")
    for issue_index, issue in enumerate(issues):
        issue_prefix = f"candidate action {action_label} first_order_issues[{issue_index}]"
        if not isinstance(issue, dict):
            errors.append(f"{issue_prefix} must be an object")
            continue
        _require_nonempty_string(issue, "id", errors, prefix=issue_prefix)
        _require_nonempty_string(issue, "issue", errors, prefix=issue_prefix)
        solutions = issue.get("solutions")
        if not isinstance(solutions, list):
            errors.append(f"{issue_prefix}.solutions must be a list")
            continue
        if len(solutions) < limits["first_order_solutions"]:
            errors.append(f"{issue_prefix} requires at least {limits['first_order_solutions']} solutions")
        for solution_index, solution in enumerate(solutions):
            _validate_first_order_solution(
                solution,
                errors=errors,
                limits=limits,
                label=f"{issue_prefix}.solutions[{solution_index}]",
            )


def _validate_first_order_solution(solution: Any, *, errors: list[str], limits: dict[str, int], label: str) -> None:
    if not isinstance(solution, dict):
        errors.append(f"{label} must be an object")
        return
    _require_nonempty_string(solution, "id", errors, prefix=label)
    _require_nonempty_string(solution, "solution", errors, prefix=label)
    second_order_issues = solution.get("second_order_issues")
    if not isinstance(second_order_issues, list):
        errors.append(f"{label}.second_order_issues must be a list")
        return
    if len(second_order_issues) < limits["second_order_issues"]:
        errors.append(f"{label} requires at least {limits['second_order_issues']} second-order issues")
    for issue_index, issue in enumerate(second_order_issues):
        issue_label = f"{label}.second_order_issues[{issue_index}]"
        if not isinstance(issue, dict):
            errors.append(f"{issue_label} must be an object")
            continue
        _require_nonempty_string(issue, "id", errors, prefix=issue_label)
        _require_nonempty_string(issue, "issue", errors, prefix=issue_label)
        solutions = issue.get("solutions")
        if not isinstance(solutions, list):
            errors.append(f"{issue_label}.solutions must be a list")
            continue
        if len(solutions) < limits["second_order_solutions"]:
            errors.append(f"{issue_label} requires at least {limits['second_order_solutions']} second-order solutions")
        for solution_index, second_solution in enumerate(solutions):
            if not _nonempty_text(second_solution):
                errors.append(f"{issue_label}.solutions[{solution_index}] must be non-empty")


def _validate_branch_scores(scores: Any, *, action_ids: list[str], errors: list[str]) -> None:
    if not isinstance(scores, list):
        errors.append("branch_scores must be a list with one score per candidate action")
        return
    seen: set[str] = set()
    for index, score in enumerate(scores):
        if not isinstance(score, dict):
            errors.append(f"branch_scores[{index}] must be an object")
            continue
        action_id = _string_value(score.get("action_id"))
        if not action_id:
            errors.append(f"branch_scores[{index}].action_id must be a non-empty string")
            continue
        seen.add(action_id)
        if action_id not in action_ids:
            errors.append(f"branch_scores[{index}].action_id does not match a candidate action: {action_id}")
        missing_fields = sorted(field for field in SCORE_FIELDS if field not in score)
        if missing_fields:
            errors.append(f"branch_scores[{index}] missing score fields: {', '.join(missing_fields)}")
        for field in SCORE_FIELDS:
            if field in score and not _is_score(score[field]):
                errors.append(f"branch_scores[{index}].{field} must be an integer from 1 to 5")
        _require_nonempty_string(score, "rationale", errors, prefix=f"branch_scores[{index}]")
    missing_scores = sorted(set(action_ids) - seen)
    if missing_scores:
        errors.append(f"missing branch_scores for candidate actions: {', '.join(missing_scores)}")


def _validate_pruned_branches(pruned: Any, *, action_ids: list[str], selected_action_id: str, errors: list[str]) -> None:
    if not isinstance(pruned, list):
        errors.append("pruned_branches must be a list")
        return
    if len(action_ids) > 1 and not pruned:
        errors.append("pruned_branches must explain rejected alternatives when multiple candidate actions exist")
    for index, branch in enumerate(pruned):
        if not isinstance(branch, dict):
            errors.append(f"pruned_branches[{index}] must be an object")
            continue
        action_id = _string_value(branch.get("action_id"))
        if not action_id:
            errors.append(f"pruned_branches[{index}].action_id must be a non-empty string")
            continue
        if action_id not in action_ids:
            errors.append(f"pruned_branches[{index}].action_id does not match a candidate action: {action_id}")
        if action_id == selected_action_id:
            errors.append(f"selected action cannot also be pruned: {action_id}")
        _require_nonempty_string(branch, "reason", errors, prefix=f"pruned_branches[{index}]")


def _validate_selected_action_contract_fit(plan: dict[str, Any], *, errors: list[str]) -> None:
    contract = plan.get("objective_output_contract")
    selected_action = _selected_action(plan)
    if not isinstance(contract, dict) or not selected_action:
        return

    contract_kind = _string_value(contract.get("output_kind"))
    selected_kind = _string_value(selected_action.get("expected_output_kind"))
    allowed = {
        _string_value(item)
        for item in contract.get("allowed_intermediate_outputs", []) or []
        if _string_value(item)
    }
    if contract_kind and selected_kind and selected_kind != contract_kind and selected_kind not in allowed:
        errors.append(
            "selected action expected_output_kind does not satisfy objective_output_contract.output_kind: "
            f"{selected_kind} != {contract_kind}"
        )

    scores = plan.get("branch_scores")
    if not isinstance(scores, list):
        return
    selected_id = _string_value(plan.get("selected_action_id"))
    contract_scores: dict[str, int] = {}
    for score in scores:
        if isinstance(score, dict):
            action_id = _string_value(score.get("action_id"))
            value = score.get("contract_satisfaction")
            if action_id and _is_score(value):
                contract_scores[action_id] = value
    if not selected_id or selected_id not in contract_scores:
        return
    selected_score = contract_scores[selected_id]
    better_pruned = [
        action_id
        for action_id, value in contract_scores.items()
        if action_id != selected_id and value > selected_score
    ]
    if better_pruned and not _string_value(plan.get("selected_lower_contract_satisfaction_justification")):
        errors.append(
            "selected action has lower contract_satisfaction than another candidate without justification: "
            + ", ".join(sorted(better_pruned))
        )


def _validate_semantic_vetoes(plan: dict[str, Any], *, errors: list[str]) -> None:
    for index, claim in enumerate(plan.get("promotion_claims", []) or []):
        if not isinstance(claim, dict):
            errors.append(f"promotion_claims[{index}] must be an object")
            continue
        source = _string_value(claim.get("source")).lower()
        target = _string_value(claim.get("target")).lower()
        if "blocked_dossier" in source and any(term in target for term in ("thesis", "chapter", "final")):
            errors.append("forbidden promotion: blocked_dossier_ACCEPT cannot certify thesis/chapter/final progress")
        if any(term in source for term in ("phase", "design_document", "review_accept")) and any(
            term in target for term in ("thesis", "implementation_ready", "production", "stronger_target")
        ):
            errors.append("forbidden promotion: review target acceptance cannot transfer to stronger target class")
        if any(term in source for term in ("compiled_pdf", "artifact_count", "matrix_coverage", "checklist")) and any(
            term in target for term in ("substance", "industrial_grade", "thesis", "chapter")
        ):
            errors.append("forbidden promotion: checklist/PDF/artifact coverage cannot certify substance")

    anti_success_modes = {str(item) for item in plan.get("anti_success_modes", []) if isinstance(item, str)}
    selected_action = _selected_action(plan)
    selected_action_type = _string_value(selected_action.get("action_type")).lower() if selected_action else ""
    if (
        "implementation_rush_before_control_repair" in anti_success_modes
        and selected_action_type in {"implementation", "coding", "stage0_implementation"}
        and not bool(plan.get("control_law_repair_gate_satisfied"))
    ):
        errors.append("implementation rush before control-law repair: selected implementation action lacks repair gate")

    if "design_outline_substance_gap" in anti_success_modes:
        task_class = _string_value(plan.get("task_class")).lower()
        real_goal = _string_value(plan.get("real_goal")).lower()
        quality_standard = _string_value(plan.get("quality_standard")).lower()
        stop_condition = _string_value(plan.get("stop_condition")).lower()
        serious_design_task = any(term in task_class for term in ("design", "document")) or any(
            term in real_goal for term in ("design", "document", "pdf")
        )
        target_substance = any(
            term in f"{quality_standard} {real_goal}"
            for term in ("industrial_grade_substance", "industrial-grade", "professional", "academic")
        )
        outline_acceptance = any(
            term in f"{quality_standard} {stop_condition}"
            for term in ("paragraph-scale", "paragraph scale", "outline-level", "outline level", "section coverage")
        )
        missing_document_gate = not bool(plan.get("document_substance_gate_satisfied"))
        if serious_design_task and target_substance and outline_acceptance and missing_document_gate:
            errors.append(
                "design outline substance gap: paragraph-scale chapters, outline-level coverage, "
                "or section coverage cannot certify industrial-grade design substance"
            )


def _selected_action(plan: dict[str, Any]) -> dict[str, Any] | None:
    selected_action_id = _string_value(plan.get("selected_action_id"))
    for action in plan.get("candidate_actions", []) or []:
        if isinstance(action, dict) and _string_value(action.get("id")) == selected_action_id:
            return action
    return None


def _payload(
    *,
    errors: list[str],
    warnings: list[str],
    plan: dict[str, Any],
    clear_blocker_valid: bool = False,
    artifact: Path | None = None,
) -> dict[str, Any]:
    accepted = not errors
    candidate_actions = plan.get("candidate_actions", []) if isinstance(plan, dict) else []
    pruned = plan.get("pruned_branches", []) if isinstance(plan, dict) else []
    payload: dict[str, Any] = {
        "schema_version": DECISION_KERNEL_VALIDATION_SCHEMA_VERSION,
        "operation": "validate_ai_postdoc_decision_plan",
        "status": "accepted" if accepted else "blocked",
        "accepted": accepted,
        "errors": errors,
        "warnings": warnings,
        "summary": {
            "serious_task": bool(plan.get("serious_task")) if isinstance(plan, dict) else False,
            "clear_blocker_valid": clear_blocker_valid,
            "candidate_action_count": len(candidate_actions) if isinstance(candidate_actions, list) else 0,
            "pruned_branch_count": len(pruned) if isinstance(pruned, list) else 0,
            "selected_action_id": plan.get("selected_action_id") if isinstance(plan, dict) else None,
        },
    }
    if artifact is not None:
        payload["artifact"] = str(artifact)
    return payload


def _require_nonempty_string(data: dict[str, Any], field: str, errors: list[str], *, prefix: str | None = None) -> None:
    if not _string_value(data.get(field)):
        errors.append(f"{_field_name(field, prefix)} must be a non-empty string")


def _require_nonempty_list(data: dict[str, Any], field: str, errors: list[str], *, prefix: str | None = None) -> None:
    value = data.get(field)
    if not isinstance(value, list) or not value:
        errors.append(f"{_field_name(field, prefix)} must be a non-empty list")


def _field_name(field: str, prefix: str | None) -> str:
    return f"{prefix}.{field}" if prefix else field


def _string_value(value: Any) -> str:
    return value.strip() if isinstance(value, str) else ""


def _nonempty_text(value: Any) -> bool:
    if isinstance(value, str):
        return bool(value.strip())
    if isinstance(value, dict):
        return bool(_string_value(value.get("solution")) or _string_value(value.get("text")))
    return False


def _is_score(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool) and 1 <= value <= 5
