#!/usr/bin/env python3
"""Validate the AI Junior PI agent build runbook and phase subplans."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parent

RUNBOOK = ROOT / "ai_junior_pi_agent_build_visible_gated_runbook_2026_07_03.md"
MASTER = ROOT / "ai_junior_pi_agent_build_master_program_2026_07_03.md"
LEDGER = ROOT / "ai_junior_pi_agent_build_execution_ledger_2026_07_03.md"
PHASE_00_RESULT = ROOT / "ai_junior_pi_agent_build_phase_00_anchor_result_2026_07_03.md"

PHASES = {
    "00": {
        "name": "Proposal Anchor And Drift Guard",
        "subplan": ROOT / "subplans" / "ai_junior_pi_phase_00_proposal_anchor_subplan_2026_07_03.md",
        "result": PHASE_00_RESULT,
    },
    "01": {
        "name": "Product Kernel And Run Directory",
        "subplan": ROOT / "subplans" / "ai_junior_pi_phase_01_product_kernel_run_directory_subplan_2026_07_03.md",
        "result": ROOT / "results" / "ai_junior_pi_phase_01_product_kernel_run_directory_result_2026_07_03.md",
    },
    "02": {
        "name": "Protected Action Gate",
        "subplan": ROOT / "subplans" / "ai_junior_pi_phase_02_protected_action_gate_subplan_2026_07_03.md",
        "result": ROOT / "results" / "ai_junior_pi_phase_02_protected_action_gate_result_2026_07_03.md",
    },
    "03": {
        "name": "Proposal Development Lane",
        "subplan": ROOT / "subplans" / "ai_junior_pi_phase_03_proposal_development_lane_subplan_2026_07_03.md",
        "result": ROOT / "results" / "ai_junior_pi_phase_03_proposal_development_lane_result_2026_07_03.md",
    },
    "04": {
        "name": "Bad-Paper Reconstruction Lane",
        "subplan": ROOT / "subplans" / "ai_junior_pi_phase_04_bad_paper_reconstruction_lane_subplan_2026_07_03.md",
        "result": ROOT / "results" / "ai_junior_pi_phase_04_bad_paper_reconstruction_lane_result_2026_07_03.md",
    },
    "05": {
        "name": "Protected Wrappers And Tool Boundaries",
        "subplan": ROOT / "subplans" / "ai_junior_pi_phase_05_tool_boundaries_subplan_2026_07_03.md",
        "result": ROOT / "results" / "ai_junior_pi_phase_05_tool_boundaries_result_2026_07_03.md",
    },
    "06": {
        "name": "Evaluation Harness And Baselines",
        "subplan": ROOT / "subplans" / "ai_junior_pi_phase_06_evaluation_harness_baselines_subplan_2026_07_03.md",
        "result": ROOT / "results" / "ai_junior_pi_phase_06_evaluation_harness_baselines_result_2026_07_03.md",
    },
    "07": {
        "name": "Evidence Drawers And Trust Path",
        "subplan": ROOT / "subplans" / "ai_junior_pi_phase_07_evidence_drawers_trust_path_subplan_2026_07_03.md",
        "result": ROOT / "results" / "ai_junior_pi_phase_07_evidence_drawers_trust_path_result_2026_07_03.md",
    },
    "08": {
        "name": "Six-Month Prototype Readiness Review",
        "subplan": ROOT / "subplans" / "ai_junior_pi_phase_08_prototype_readiness_review_subplan_2026_07_03.md",
        "result": ROOT / "results" / "ai_junior_pi_phase_08_prototype_readiness_review_result_2026_07_03.md",
    },
}

REQUIRED_SUBPLAN_SECTIONS = (
    "## Phase Objective",
    "## Entry Conditions Inherited From Previous Phase",
    "## Required Artifacts",
    "## Required Checks / Tests / Reviews",
    "## Evidence Contract",
    "## Forbidden Claims / Actions",
    "## Exact Next-Phase Handoff Conditions",
    "## Stop Conditions",
    "## End-Of-Phase Procedure",
    "## Local Review / Repair Loop",
    "## Skeptical Plan Audit",
)

END_PROCEDURE_MARKERS = (
    "run the required local checks",
    "write a phase result / close record",
    "draft or refresh the next subplan",
    "review the next subplan for consistency, correctness, feasibility, artifact coverage, and boundary safety",
)

RUNBOOK_MARKERS = (
    "AI_JUNIOR_PI_AGENT_BUILD_VISIBLE_GATED_RUNBOOK_ACTIVE",
    "Codex in the current conversation is the supervisor and executor",
    "Automatic execution means visible continuation",
    "Visible State Machine",
    "Skeptical Plan Audit",
    "Human-Required Stop Conditions",
    "not_product_capability",
    "benchmark treated as product",
)


def read_text(path: Path, errors: list[str]) -> str:
    if not path.exists():
        errors.append(f"missing_file:{path}")
        return ""
    return path.read_text(encoding="utf-8")


def validate() -> dict[str, Any]:
    errors: list[str] = []
    warnings: list[str] = []

    runbook = read_text(RUNBOOK, errors)
    master = read_text(MASTER, errors)
    ledger = read_text(LEDGER, errors)

    for marker in RUNBOOK_MARKERS:
        if marker not in runbook:
            errors.append(f"runbook_missing_marker:{marker}")

    for phase_id, phase in PHASES.items():
        if phase["name"] not in runbook:
            errors.append(f"runbook_missing_phase_name:{phase_id}:{phase['name']}")
        if str(phase["subplan"].relative_to(Path.cwd())) not in runbook:
            errors.append(f"runbook_missing_subplan_path:{phase_id}")
        if str(phase["result"].relative_to(Path.cwd())) not in runbook:
            errors.append(f"runbook_missing_result_path:{phase_id}")

        subplan = read_text(phase["subplan"], errors)
        for section in REQUIRED_SUBPLAN_SECTIONS:
            if section not in subplan:
                errors.append(f"subplan_missing_section:{phase_id}:{section}")
        for marker in END_PROCEDURE_MARKERS:
            if marker not in subplan:
                errors.append(f"subplan_missing_end_marker:{phase_id}:{marker}")
        for required in (
            "not concluded",
            "Forbidden Claims",
            "Stop Conditions",
            "Phase result",
        ):
            if required.lower() not in subplan.lower():
                errors.append(f"subplan_missing_boundary_marker:{phase_id}:{required}")

    for required in (
        "Build a rough prototype of AI Junior PI as specified in the proposal",
        "Safe supervision interval",
        "Phase 01: Product Kernel And Run Directory",
    ):
        if required not in master:
            errors.append(f"master_missing_required_marker:{required}")

    if "Phase 00" not in ledger or "PASSED" not in ledger:
        errors.append("ledger_missing_phase00_pass_entry")

    for directory in (ROOT / "subplans", ROOT / "results", ROOT / "runs"):
        if not directory.exists():
            errors.append(f"missing_directory:{directory}")

    # Result files for future phases are allowed to be absent before execution.
    missing_future_results = [
        phase_id
        for phase_id, phase in PHASES.items()
        if phase_id != "00" and not phase["result"].exists()
    ]
    if missing_future_results:
        warnings.append(
            "future_phase_results_not_yet_written:" + ",".join(missing_future_results)
        )

    status = "accepted" if not errors else "blocked"
    return {
        "schema_version": "ai_junior_pi_agent_build_runbook_validation.v1",
        "status": status,
        "accepted": status == "accepted",
        "errors": errors,
        "warnings": warnings,
        "runbook": str(RUNBOOK),
        "master_program": str(MASTER),
        "phase_count": len(PHASES),
        "validated_subplans": {
            phase_id: str(phase["subplan"])
            for phase_id, phase in PHASES.items()
        },
        "non_claims": [
            "not_product_capability",
            "not_benchmark_completion",
            "not_funding_readiness",
            "not_scientific_correctness",
        ],
    }


def main() -> int:
    result = validate()
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result["accepted"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
