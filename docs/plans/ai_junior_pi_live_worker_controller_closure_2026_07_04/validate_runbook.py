#!/usr/bin/env python3
"""Validate the AI Junior PI live-worker controller-closure runbook package."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parent
MASTER = ROOT / "master_program.md"
RUNBOOK = ROOT / "visible_gated_runbook.md"
LEDGER = ROOT / "execution_ledger.md"
PRIOR = ROOT.parent / "ai_junior_pi_real_worker_controller_wrapper_2026_07_04"

PHASES = {
    "00": (
        "Program Setup And Review",
        ROOT / "subplans" / "phase_00_program_setup_and_review.md",
        ROOT / "results" / "phase_00_program_setup_and_review_result.md",
    ),
    "01": (
        "Live Worker Input And Finalization Contract",
        ROOT / "subplans" / "phase_01_live_worker_input_finalization_contract.md",
        ROOT / "results" / "phase_01_live_worker_input_finalization_contract_result.md",
    ),
    "02": (
        "Single-File Live Worker Smoke",
        ROOT / "subplans" / "phase_02_single_file_live_worker_smoke.md",
        ROOT / "results" / "phase_02_single_file_live_worker_smoke_result.md",
    ),
    "03": (
        "Live Worker Fixture Matrix",
        ROOT / "subplans" / "phase_03_live_worker_fixture_matrix.md",
        ROOT / "results" / "phase_03_live_worker_fixture_matrix_result.md",
    ),
    "04": (
        "Finalization Protocol Hardening",
        ROOT / "subplans" / "phase_04_finalization_protocol_hardening.md",
        ROOT / "results" / "phase_04_finalization_protocol_hardening_result.md",
    ),
    "05": (
        "Controller Loop Skeleton",
        ROOT / "subplans" / "phase_05_controller_loop_skeleton.md",
        ROOT / "results" / "phase_05_controller_loop_skeleton_result.md",
    ),
    "06": (
        "Benchmark And Product Boundary Handoff",
        ROOT / "subplans" / "phase_06_benchmark_product_boundary_handoff.md",
        ROOT / "results" / "phase_06_benchmark_product_boundary_handoff_result.md",
    ),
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

END_MARKERS = (
    "run the required local checks",
    "write a phase result / close record",
    "draft or refresh the next subplan",
    "review the next subplan for consistency, correctness, feasibility, artifact coverage, and boundary safety",
)

MASTER_MARKERS = (
    "docs/AIpostdoc/proposal/ai_junior_pi_full_proposal_v0.tex",
    "supervised live worker output",
    "Phase 05 dummy matrix",
    "Explicit approval is required before",
    "not product readiness",
    "Claude remains reviewer only",
)

RUNBOOK_MARKERS = (
    "Codex in the current conversation is the supervisor and executor",
    "Claude is a read-only reviewer only",
    "If a phase reaches a live-worker/model execution boundary",
    "Visible State Machine",
    "Human-Required Stop Conditions",
    "VERDICT: AGREE",
    "VERDICT: REVISE",
)

BOUNDARY_MARKERS = (
    "approval",
    "live-worker",
    "not product",
    "not benchmark",
    "runtime/model-file",
)


def read_text(path: Path, errors: list[str]) -> str:
    if not path.exists():
        errors.append(f"missing_file:{path}")
        return ""
    return path.read_text(encoding="utf-8")


def rel(path: Path) -> str:
    try:
        return str(path.relative_to(Path.cwd()))
    except ValueError:
        return str(path)


def validate() -> dict[str, Any]:
    errors: list[str] = []
    warnings: list[str] = []

    master = read_text(MASTER, errors)
    runbook = read_text(RUNBOOK, errors)
    ledger = read_text(LEDGER, errors)

    for marker in MASTER_MARKERS:
        if marker not in master:
            errors.append(f"master_missing_marker:{marker}")
    for marker in RUNBOOK_MARKERS:
        if marker not in runbook:
            errors.append(f"runbook_missing_marker:{marker}")

    prior_required = (
        PRIOR / "results" / "phase_06_evidence_next_boundary_result.md",
        PRIOR / "runs" / "phase_05_dummy_worker_matrix" / "matrix_summary.json",
        PRIOR / "runs" / "phase_05_dummy_worker_matrix" / "invariant_diff_ledger.jsonl",
    )
    for path in prior_required:
        if not path.exists():
            errors.append(f"missing_prior_evidence:{path}")

    for phase_id, (name, subplan_path, result_path) in PHASES.items():
        if name not in master:
            errors.append(f"master_missing_phase:{phase_id}:{name}")
        if name not in runbook:
            errors.append(f"runbook_missing_phase:{phase_id}:{name}")
        if rel(subplan_path) not in runbook:
            errors.append(f"runbook_missing_subplan_path:{phase_id}")
        if rel(result_path) not in runbook:
            errors.append(f"runbook_missing_result_path:{phase_id}")
        subplan = read_text(subplan_path, errors)
        for section in REQUIRED_SUBPLAN_SECTIONS:
            if section not in subplan:
                errors.append(f"subplan_missing_section:{phase_id}:{section}")
        for marker in END_MARKERS:
            if marker not in subplan:
                errors.append(f"subplan_missing_end_marker:{phase_id}:{marker}")
        lowered = subplan.lower()
        for marker in BOUNDARY_MARKERS:
            if marker not in lowered:
                errors.append(f"subplan_missing_boundary_marker:{phase_id}:{marker}")

    for directory in ("subplans", "results", "reviews", "runs", "logs"):
        if not (ROOT / directory).exists():
            errors.append(f"missing_directory:{ROOT / directory}")

    if "Initial Skeptical Audit" not in ledger or "Phase 00" not in ledger:
        errors.append("ledger_missing_initial_audit_or_phase00")

    missing_results = [
        phase_id for phase_id, (_, _, result_path) in PHASES.items() if not result_path.exists()
    ]
    if missing_results:
        warnings.append("phase_results_not_yet_written:" + ",".join(missing_results))

    status = "accepted" if not errors else "blocked"
    return {
        "schema_version": "ai_junior_pi_live_worker_controller_closure_runbook_validation.v1",
        "status": status,
        "accepted": status == "accepted",
        "errors": errors,
        "warnings": warnings,
        "phase_count": len(PHASES),
        "master_program": str(MASTER),
        "runbook": str(RUNBOOK),
        "ledger": str(LEDGER),
        "prior_wrapper_package": str(PRIOR),
        "non_claims": [
            "not_product_capability",
            "not_real_agent_benchmark",
            "not_benchmark_completion",
            "not_runtime_or_model_file_authorization",
        ],
    }


if __name__ == "__main__":
    print(json.dumps(validate(), indent=2, sort_keys=True))
