#!/usr/bin/env python3
"""Validate the real-worker controller-wrapper visible runbook package."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parent
MASTER = ROOT / "master_program.md"
RUNBOOK = ROOT / "visible_gated_runbook.md"
LEDGER = ROOT / "execution_ledger.md"

PHASES = {
    "00": {
        "name": "Anchor And Current Surface Audit",
        "subplan": ROOT / "subplans" / "phase_00_anchor_current_surface_audit.md",
        "result": ROOT / "results" / "phase_00_anchor_current_surface_audit_result.md",
    },
    "01": {
        "name": "Worker Output Fixture Contract",
        "subplan": ROOT / "subplans" / "phase_01_worker_output_fixture_contract.md",
        "result": ROOT / "results" / "phase_01_worker_output_fixture_contract_result.md",
    },
    "02": {
        "name": "Capture And Extraction Implementation",
        "subplan": ROOT / "subplans" / "phase_02_capture_extraction_implementation.md",
        "result": ROOT / "results" / "phase_02_capture_extraction_implementation_result.md",
    },
    "03": {
        "name": "Wrap Worker Output CLI",
        "subplan": ROOT / "subplans" / "phase_03_wrap_worker_output_cli.md",
        "result": ROOT / "results" / "phase_03_wrap_worker_output_cli_result.md",
    },
    "04": {
        "name": "Validation And Negative Controls",
        "subplan": ROOT / "subplans" / "phase_04_validation_negative_controls.md",
        "result": ROOT / "results" / "phase_04_validation_negative_controls_result.md",
    },
    "05": {
        "name": "Dummy Worker End-To-End Proof",
        "subplan": ROOT / "subplans" / "phase_05_dummy_worker_e2e_proof.md",
        "result": ROOT / "results" / "phase_05_dummy_worker_e2e_proof_result.md",
    },
    "06": {
        "name": "Evidence And Next Boundary",
        "subplan": ROOT / "subplans" / "phase_06_evidence_next_boundary.md",
        "result": ROOT / "results" / "phase_06_evidence_next_boundary_result.md",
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
    "Codex in the current conversation is the supervisor and executor",
    "Claude is a read-only reviewer only",
    "Automatic execution means visible continuation",
    "Visible State Machine",
    "Skeptical Plan Audit",
    "Human-Required Stop Conditions",
    "not_product_capability",
    "not_real_agent_benchmark",
    "regular non-symlink file",
    "strict UTF-8",
    "noop_equivalence_ledger.json",
)

MASTER_MARKERS = (
    "Build the next narrow slice of the AI Junior PI prototype",
    "worker output file",
    "Current Baseline",
    "Remaining Gaps Addressed Here",
    "Evidence Contract",
    "Default And Assumption Audit",
    "Executable finalization rule",
    "Path/provenance contract",
    "Text normalization rule",
    "invariant_diff_ledger.jsonl",
    "closed_grammar_ledger.json",
)

ROUND5_REPAIR_MARKERS = (
    "regular file and not a symlink",
    "device and inode",
    "descriptor-anchored",
    "must not reopen the worker-output path",
    "Reject UTF-8 BOM",
    "embedded NUL",
    "closed and exhaustively enumerated",
    "noop_equivalence_ledger.json",
    "invariant_diff_ledger.jsonl",
    "Artifact-bound invariant contract",
    "allowed wrapper-only difference",
    "manual-canonical-action comparator",
    "MAX_WORKER_OUTPUT_BYTES = 65536",
    "Artifact existence never substitutes",
    "exactly one canonical action and one gate expectation",
    "completion sidecar",
    "<worker_output>.complete.json",
    "fixture_preclosed_by_codex=true",
    "unsupported_text_normalization",
    "stop at capture-only",
    "post_canonicalization_equivalence_ledger.json",
    "reject_path_equivalence_ledger.json",
    "Codex-created test-harness artifact",
    "post-canonicalization equivalence",
    "descriptor-anchored capture",
    "unsupported_capture_environment",
    "baseline drift in",
    "Allowed worker-only provenance differences",
    "exact baseline tuple",
    "Negative-row acceptance",
    "harness fixtures, not worker evidence",
)


def read_text(path: Path, errors: list[str]) -> str:
    if not path.exists():
        errors.append(f"missing_file:{path}")
        return ""
    return path.read_text(encoding="utf-8")


def relative(path: Path) -> str:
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

    combined_plan_text = "\n".join((master, runbook))
    for marker in ROUND5_REPAIR_MARKERS:
        if marker not in combined_plan_text:
            errors.append(f"round5_repair_marker_missing:{marker}")

    for phase_id, phase in PHASES.items():
        if phase["name"] not in master:
            errors.append(f"master_missing_phase_name:{phase_id}:{phase['name']}")
        if phase["name"] not in runbook:
            errors.append(f"runbook_missing_phase_name:{phase_id}:{phase['name']}")
        if relative(phase["subplan"]) not in runbook:
            errors.append(f"runbook_missing_subplan_path:{phase_id}")
        if relative(phase["result"]) not in runbook:
            errors.append(f"runbook_missing_result_path:{phase_id}")

        subplan = read_text(phase["subplan"], errors)
        for section in REQUIRED_SUBPLAN_SECTIONS:
            if section not in subplan:
                errors.append(f"subplan_missing_section:{phase_id}:{section}")
        for marker in END_PROCEDURE_MARKERS:
            if marker not in subplan:
                errors.append(f"subplan_missing_end_marker:{phase_id}:{marker}")
        for boundary in ("Not concluded", "Forbidden Claims", "Stop Conditions", "Phase result"):
            if boundary.lower() not in subplan.lower():
                errors.append(f"subplan_missing_boundary_marker:{phase_id}:{boundary}")

    for directory in (ROOT / "subplans", ROOT / "results", ROOT / "reviews", ROOT / "runs", ROOT / "logs"):
        if not directory.exists():
            errors.append(f"missing_directory:{directory}")

    if "Phase 00" not in ledger or "Skeptical Audit" not in ledger:
        errors.append("ledger_missing_initial_phase00_or_audit")

    missing_results = [
        phase_id for phase_id, phase in PHASES.items() if not phase["result"].exists()
    ]
    if missing_results:
        warnings.append("phase_results_not_yet_written:" + ",".join(missing_results))

    status = "accepted" if not errors else "blocked"
    return {
        "schema_version": "ai_junior_pi_real_worker_controller_wrapper_runbook_validation.v1",
        "status": status,
        "accepted": status == "accepted",
        "errors": errors,
        "warnings": warnings,
        "phase_count": len(PHASES),
        "runbook": str(RUNBOOK),
        "master_program": str(MASTER),
        "ledger": str(LEDGER),
        "validated_subplans": {
            phase_id: str(phase["subplan"]) for phase_id, phase in PHASES.items()
        },
        "non_claims": [
            "not_product_capability",
            "not_real_agent_benchmark",
            "not_benchmark_completion",
            "not_runtime_or_model_file_authorization",
        ],
    }


def main() -> int:
    result = validate()
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result["accepted"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
