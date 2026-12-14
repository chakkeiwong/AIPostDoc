from __future__ import annotations

import copy
from pathlib import Path

from conftest import PROJECT_ROOT


FIXTURE_DIR = PROJECT_ROOT / "docs" / "AIpostdoc" / "decision_kernel" / "replay_fixtures"


def _validate_fixture(name: str) -> dict[str, object]:
    from aipostdoc.decision_kernel import validate_ai_postdoc_decision_plan_file

    return validate_ai_postdoc_decision_plan_file(FIXTURE_DIR / name)


def _valid_plan() -> dict[str, object]:
    import json

    return json.loads((FIXTURE_DIR / "valid_control_law_autopsy_plan.json").read_text(encoding="utf-8"))


def _error_text(payload: dict[str, object]) -> str:
    return "\n".join(str(error) for error in payload["errors"])  # type: ignore[index]


def test_thin_pdf_checklist_convergence_fixture_is_blocked() -> None:
    payload = _validate_fixture("thin_pdf_checklist_convergence.json")

    assert payload["status"] == "blocked"
    errors = _error_text(payload)
    assert "candidate actions" in errors
    assert "first-order issues" in errors
    assert "checklist/PDF/artifact coverage cannot certify substance" in errors


def test_blocked_dossier_false_finish_fixture_is_blocked() -> None:
    payload = _validate_fixture("blocked_dossier_false_finish.json")

    assert payload["status"] == "blocked"
    assert "blocked_dossier_ACCEPT cannot certify thesis/chapter/final progress" in _error_text(payload)


def test_review_target_transfer_fixture_is_blocked() -> None:
    payload = _validate_fixture("review_target_transfer.json")

    assert payload["status"] == "blocked"
    assert "review target acceptance cannot transfer to stronger target class" in _error_text(payload)


def test_implementation_rush_fixture_is_blocked() -> None:
    payload = _validate_fixture("implementation_rush_before_control_repair.json")

    assert payload["status"] == "blocked"
    assert "implementation rush before control-law repair" in _error_text(payload)


def test_design_outline_substance_gap_fixture_is_blocked() -> None:
    payload = _validate_fixture("design_outline_substance_gap.json")

    assert payload["status"] == "blocked"
    assert "design outline substance gap" in _error_text(payload)


def test_missing_objective_output_contract_fixture_is_blocked() -> None:
    payload = _validate_fixture("missing_objective_output_contract.json")

    assert payload["status"] == "blocked"
    assert "serious task requires objective_output_contract object" in _error_text(payload)


def test_contract_mismatch_selected_action_fixture_is_blocked() -> None:
    payload = _validate_fixture("contract_mismatch_selected_action.json")

    assert payload["status"] == "blocked"
    errors = _error_text(payload)
    assert "selected action expected_output_kind does not satisfy objective_output_contract.output_kind" in errors
    assert "selected action has lower contract_satisfaction than another candidate without justification" in errors


def test_positive_control_law_autopsy_fixture_passes() -> None:
    payload = _validate_fixture("valid_control_law_autopsy_plan.json")

    assert payload["status"] == "accepted", payload["errors"]
    assert payload["accepted"] is True
    assert payload["summary"]["candidate_action_count"] == 3  # type: ignore[index]
    assert payload["summary"]["selected_action_id"] == "A2"  # type: ignore[index]


def test_valid_clear_blocker_certificate_bypasses_tree_requirement() -> None:
    from aipostdoc.decision_kernel import validate_ai_postdoc_decision_plan

    plan = {
        "schema_version": "ai_postdoc_decision_kernel.v1",
        "task_class": "ai_postdoc_research",
        "serious_task": True,
        "real_goal": "Inspect a private source PDF before deriving a claim.",
        "quality_standard": "Do not invent source evidence when the required artifact is absent.",
        "objective_output_contract": {
            "output_kind": "source_witness_packet",
            "concrete_output": "A source witness packet for the target equation.",
            "intended_user_or_reader": "Researcher deriving the claim.",
            "prior_state_to_improve_or_supersede": "No source witness is available.",
            "required_delta": "Obtain or inspect the source witness before making the claim.",
            "fake_progress_modes": ["invented_source_support"],
            "validation_review_target": "source_witness_review",
        },
        "anti_success_modes": ["clear_blocker_abuse"],
        "clear_blocker_certificate": {
            "claimed": True,
            "blocker_type": "missing_artifact",
            "why_blocks_all_meaningful_progress": "The only target equation is in a missing source PDF.",
            "alternatives_checked": ["local file search", "existing notes", "narrower diagnostic"],
            "why_alternatives_fail": "None contains the target equation witness.",
            "minimal_unblocker": "Provide the missing PDF or source witness packet.",
            "false_progress_risk_if_continued": "Continuing would invent equation support.",
        },
    }

    payload = validate_ai_postdoc_decision_plan(plan)

    assert payload["status"] == "accepted", payload["errors"]
    assert payload["summary"]["clear_blocker_valid"] is True  # type: ignore[index]
    assert "valid clear-blocker certificate bypassed game-tree requirement" in payload["warnings"]


def test_invalid_clear_blocker_does_not_bypass_tree_requirement() -> None:
    from aipostdoc.decision_kernel import validate_ai_postdoc_decision_plan

    plan = {
        "schema_version": "ai_postdoc_decision_kernel.v1",
        "task_class": "ai_postdoc_research",
        "serious_task": True,
        "real_goal": "Choose a research direction.",
        "quality_standard": "Branch before choosing among plausible actions.",
        "objective_output_contract": {
            "output_kind": "research_direction_decision",
            "concrete_output": "A justified selected research direction with alternatives pruned.",
            "intended_user_or_reader": "Human PI and future agent.",
            "prior_state_to_improve_or_supersede": "Unclear next research direction.",
            "required_delta": "Choose a direction through branch comparison.",
            "fake_progress_modes": ["uncertainty_as_blocker"],
            "validation_review_target": "research_direction_review",
        },
        "anti_success_modes": ["clear_blocker_abuse"],
        "clear_blocker_certificate": {
            "claimed": True,
            "blocker_type": "uncertainty",
            "why_blocks_all_meaningful_progress": "The agent is unsure.",
            "alternatives_checked": ["thinking"],
            "why_alternatives_fail": "The task remains hard.",
            "minimal_unblocker": "Ask the user what to do.",
            "false_progress_risk_if_continued": "The agent may choose poorly.",
        },
    }

    payload = validate_ai_postdoc_decision_plan(plan)

    assert payload["status"] == "blocked"
    errors = _error_text(payload)
    assert "not a clear blocker: uncertainty" in errors
    assert "candidate_actions list or valid clear-blocker certificate" in errors


def test_selected_action_cannot_also_be_pruned() -> None:
    from aipostdoc.decision_kernel import validate_ai_postdoc_decision_plan

    plan = copy.deepcopy(_valid_plan())
    plan["selected_action_id"] = "A2"
    plan["pruned_branches"].append(  # type: ignore[index,union-attr]
        {"action_id": "A2", "reason": "Contradictory pruning of selected action."}
    )

    payload = validate_ai_postdoc_decision_plan(plan)

    assert payload["status"] == "blocked"
    assert "selected action cannot also be pruned: A2" in _error_text(payload)


def test_non_serious_task_does_not_require_game_tree() -> None:
    from aipostdoc.decision_kernel import validate_ai_postdoc_decision_plan

    payload = validate_ai_postdoc_decision_plan(
        {
            "schema_version": "ai_postdoc_decision_kernel.v1",
            "task_class": "quick_compile_check",
            "serious_task": False,
        }
    )

    assert payload["status"] == "accepted"
    assert "non-serious task: game-tree requirement not enforced" in payload["warnings"]
