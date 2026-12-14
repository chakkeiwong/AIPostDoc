#!/usr/bin/env python3
"""D219 surface-of-record defense and next validation target gate."""

from __future__ import annotations

import csv
import json
import platform
import subprocess
import sys
import time
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
NODE_DIR = PKG / "node_cards"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

PLAN = ROOT / "docs/plans/bgs_d219_surface_of_record_defense_and_next_validation_target_gate_plan_2026_06_29.md"
D204_RESULT = FOUNDATION / "bgs_d204_committee_code_surface_and_artifact_map_2026_06_29/run/d204_committee_code_surface_and_artifact_map_result.json"
D204_MAP = FOUNDATION / "bgs_d204_committee_code_surface_and_artifact_map_2026_06_29/run/d204_code_surface_artifact_map.tsv"
D211_MATRIX = FOUNDATION / "bgs_d211_final_candidate_surface_gate_2026_06_29/run/d211_final_candidate_promotion_matrix.tsv"
D215_RESULT = FOUNDATION / "bgs_d215_final_candidate_surface_decision_gate_2026_06_29/run/d215_final_candidate_surface_decision_gate_result.json"
D215_MATRIX = FOUNDATION / "bgs_d215_final_candidate_surface_decision_gate_2026_06_29/run/d215_candidate_surface_decision_matrix.tsv"
D218_RESULT = FOUNDATION / "bgs_d218_independent_synthetic_known_truth_cross_implementation_gate_2026_06_29/run/d218_independent_synthetic_known_truth_cross_implementation_gate_result.json"
D120_CLOSE = FOUNDATION / "bgs_d120_active_lambcbl_boundary_observation_state_derivation_2026_06_27/d120_phase_close_record.md"
D120_MAP = FOUNDATION / "bgs_d120_active_lambcbl_boundary_observation_state_derivation_2026_06_27/cbl_five_object_derivation_map.md"
D131_AUDIT = FOUNDATION / "bgs_d131_active_cbl_full54_continuation_2026_06_27/run/d131_source_code_continuation_audit_result.json"
D131_SETUP = FOUNDATION / "bgs_d131_active_cbl_full54_continuation_2026_06_27/run/d131_no_cbl_setup_probe_result.json"

RESULT_JSON = RUN / "d219_surface_of_record_defense_and_next_validation_target_gate_result.json"
SURFACE_TSV = RUN / "d219_surface_decision_matrix.tsv"
TARGET_TSV = RUN / "d219_next_validation_targets.tsv"
BLOCKER_TSV = RUN / "d219_committee_blocker_update.tsv"
DECISION_MEMO = PKG / "surface_of_record_decision_memo.md"
PHASE_RESULT = PKG / "d219_phase_result.md"
GAP_LEDGER = PKG / "d219_gap_ledger_update.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d219.md"
NODE_CARD = NODE_DIR / "d219_node_001_surface_of_record_decision.md"


def rel(path: Path | None) -> str:
    if path is None:
        return "none"
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def git_commit() -> str:
    proc = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=str(ROOT),
        check=False,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    return proc.stdout.strip() or "UNKNOWN"


def load_json(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {}
    return json.loads(path.read_text(encoding="utf-8"))


def read_tsv(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        return []
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def surface_rows() -> list[dict[str, Any]]:
    d204 = load_json(D204_RESULT)
    d215 = load_json(D215_RESULT)
    d218 = load_json(D218_RESULT)
    d131_audit = load_json(D131_AUDIT)
    d131_setup = load_json(D131_SETUP)
    d215_rows = read_tsv(D215_MATRIX)
    matrix_by_surface = {row.get("surface", ""): row for row in d215_rows}

    limited_row = matrix_by_surface.get("limited B16 bridge", {})
    active_row = matrix_by_surface.get("ordinary active lamb_cbl/full-54 restoration", {})
    no_cbl_row = matrix_by_surface.get("D131 no-CBL observable robustness branch", {})
    joint_row = matrix_by_surface.get("joint lamb_cbl/NU_CBL reparameterization", {})

    return [
        {
            "surface": "limited B16 bridge",
            "source_target": "restricted source-backed runtime bridge with active-CBL/full-54 nonclaims",
            "executable_evidence": (
                f"D204 decision={d204.get('committee_decision', '')}; "
                "D139A/D213/D218 provide pydsge-Dynare bridge evidence"
            ),
            "final_candidate_status": "not_final_candidate",
            "surface_of_record_status": "select_for_next_validation",
            "veto_or_limit": limited_row.get("veto_or_limit", "final-candidate, posterior, OBC/effect-size, pipeline, and synthetic gates remain open"),
            "next_action": "use as named validation surface for bounded posterior/equivalent and pipeline work, with explicit nonclaims",
        },
        {
            "surface": "ordinary active lamb_cbl/full-54 restoration",
            "source_target": "literal active-CBL/full-54 restoration attempt",
            "executable_evidence": active_row.get("code_status", "D120/D131 block ordinary active runtime promotion"),
            "final_candidate_status": "blocked",
            "surface_of_record_status": "do_not_select",
            "veto_or_limit": "D120 says active lamb_cbl is a five-object boundary/observation-state problem; D131 blocks ordinary active restoration as source/method blocked",
            "next_action": "derive boundary-aware prior/likelihood or joint CBL contract before runtime",
        },
        {
            "surface": "D131 no-CBL robustness branch",
            "source_target": "Appendix-J-style robustness target excluding CBL observable/state",
            "executable_evidence": (
                f"D131 audit={d131_audit.get('verdict', '')}; setup={d131_setup.get('verdict', '')}"
            ),
            "final_candidate_status": "robustness_not_main_section5",
            "surface_of_record_status": "defer_as_robustness_comparison",
            "veto_or_limit": no_cbl_row.get("veto_or_limit", "changes empirical target relative to main Section 5"),
            "next_action": "keep as robustness comparison unless PI explicitly changes scientific target",
        },
        {
            "surface": "joint lamb_cbl/NU_CBL reparameterization",
            "source_target": "model-change hypothesis for total CBL coefficient",
            "executable_evidence": joint_row.get("code_status", "no runtime authorized or executed"),
            "final_candidate_status": "model_change_not_ready",
            "surface_of_record_status": "do_not_select_yet",
            "veto_or_limit": joint_row.get("veto_or_limit", "requires algebraic equivalence or model-change contract"),
            "next_action": "write derivation and prior/identification contract before runtime",
        },
    ]


def target_rows() -> list[dict[str, Any]]:
    return [
        {
            "target_id": "D219-T01",
            "validation_target": "limited B16 surface-of-record posterior/equivalent validation",
            "purpose": "test the strongest executable bridge without calling it final BGS truth",
            "entry_condition": "D219 selects limited B16 as surface of record and retains D215 final-candidate nonclaim",
            "minimum_next_artifact": "bounded posterior/equivalent validation plan with convergence/veto diagnostics or infeasibility certificate",
        },
        {
            "target_id": "D219-T02",
            "validation_target": "single limited-B16 regeneration pipeline",
            "purpose": "turn selected-point evidence into an auditable one-command or documented pipeline on the named surface",
            "entry_condition": "use D204 artifact map plus D198/D213 selected-point evidence",
            "minimum_next_artifact": "pipeline manifest from DGP/data/mode through pydsge and Dynare likelihood/recovery outputs",
        },
        {
            "target_id": "D219-T03",
            "validation_target": "surface-bound nonclaim chapter in committee report",
            "purpose": "make the report readable: what was tested, why it is useful, and why it is not final BGS truth",
            "entry_condition": "D219 surface decision accepted",
            "minimum_next_artifact": "reader-facing prose replacing artifact-code language with surface-of-record explanation",
        },
    ]


def blocker_rows() -> list[dict[str, Any]]:
    return [
        {
            "committee_blocker": "final candidate model and matched code surface",
            "status_after_d219": "open_but_surface_of_record_selected",
            "d219_effect": "limited B16 selected only as next validation surface, not as final BGS candidate",
            "next_needed": "posterior/equivalent validation and final-surface defense, or source-backed model-surface repair",
        },
        {
            "committee_blocker": "publication-grade posterior evidence",
            "status_after_d219": "open",
            "d219_effect": "D219 names the surface needed before bounded posterior/equivalent work can be meaningful",
            "next_needed": "run bounded posterior/equivalent validation on limited B16 surface of record or write infeasibility certificate",
        },
        {
            "committee_blocker": "independent synthetic-data or known-truth validation",
            "status_after_d219": "open",
            "d219_effect": "D219 resolves target-surface ambiguity for the next validation run",
            "next_needed": "surface-bound end-to-end validation pipeline and posterior/equivalent known-truth validation",
        },
    ]


def write_records(result: dict[str, Any], surfaces: list[dict[str, Any]], targets: list[dict[str, Any]], blockers: list[dict[str, Any]]) -> None:
    surface_table = [
        "| surface | surface-of-record status | final-candidate status | next action |",
        "| --- | --- | --- | --- |",
    ]
    for row in surfaces:
        surface_table.append(
            f"| {row['surface']} | {row['surface_of_record_status']} | {row['final_candidate_status']} | {row['next_action']} |"
        )
    target_table = ["| target | purpose | minimum next artifact |", "| --- | --- | --- |"]
    for row in targets:
        target_table.append(f"| {row['validation_target']} | {row['purpose']} | {row['minimum_next_artifact']} |")
    blocker_table = ["| blocker | status after D219 | next needed |", "| --- | --- | --- |"]
    for row in blockers:
        blocker_table.append(f"| {row['committee_blocker']} | {row['status_after_d219']} | {row['next_needed']} |")

    DECISION_MEMO.write_text(
        "\n".join(
            [
                "# Surface Of Record Decision Memo",
                "",
                "Decision: select the limited B16 bridge as the surface of record for the next bounded validation stage, while explicitly rejecting promotion to final BGS candidate.",
                "",
                "Why this is allowed: it is the strongest executable pydsge/Dynare bridge and now has clean selected-point synthetic replay evidence. Selecting it as a validation surface prevents further posterior or synthetic work from drifting across incompatible surfaces.",
                "",
                "Why this is limited: the selected surface remains a restricted bridge. It does not resolve active-CBL/full-54 restoration, exact OBC counterfactual validation, official QE/CBL structural effect-size validation, posterior validity, or final BGS truth.",
                "",
                "Surface decision:",
                "",
                *surface_table,
                "",
                "Next validation targets:",
                "",
                *target_table,
                "",
            ]
        ),
        encoding="utf-8",
    )
    PHASE_RESULT.write_text(
        "\n".join(
            [
                "# D219 Phase Result: Surface-Of-Record Defense And Next Validation Target Gate",
                "",
                f"Verdict: `{result['verdict']}`",
                "",
                result["interpretation"],
                "",
                "Surface decision:",
                "",
                *surface_table,
                "",
                "Next validation targets:",
                "",
                *target_table,
                "",
                "Committee blocker update:",
                "",
                *blocker_table,
                "",
                "Nonclaims: no final BGS truth, no final committee-ready report, no posterior validity, no exact OBC effect-size validation, and no source YAML/data/model edits.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    GAP_LEDGER.write_text("\n".join(["# D219 Gap Ledger Update", "", *blocker_table, ""]), encoding="utf-8")
    SENIOR_READOUT.write_text(
        "\n".join(
            [
                "# Senior PI Readout D219",
                "",
                result["interpretation"],
                "",
                "Plain-English status: we now have a named validation target, but not a final model. The limited B16 bridge is the surface to use for the next bounded posterior/equivalent and pipeline work because it is the strongest executable bridge. The report must keep saying it is not final BGS truth.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "# D219 Node 001: Surface Of Record Decision\n\n"
        f"Verdict: `{result['verdict']}`.\n\n"
        "Hypothesis: limited B16 can be selected as the next validation surface without being promoted to final BGS candidate.\n\n"
        "Result: accepted for surface-of-record validation only; final-candidate blocker remains open.\n",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    for path in (RUN, NODE_DIR):
        path.mkdir(parents=True, exist_ok=True)

    required = [PLAN, D204_RESULT, D204_MAP, D211_MATRIX, D215_RESULT, D215_MATRIX, D218_RESULT, D120_CLOSE, D120_MAP, D131_AUDIT, D131_SETUP]
    missing = [rel(path) for path in required if not path.exists()]
    result: dict[str, Any] = {
        "phase": "D219",
        "objective": "surface-of-record defense and next validation target gate",
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "plan": rel(PLAN),
        "nonclaims": [
            "no_final_bgs_truth",
            "no_final_committee_ready_report",
            "no_posterior_validity",
            "no_exact_obc_effect_size_validation",
            "no_source_yaml_data_model_edits",
        ],
    }
    if missing:
        result.update(
            {
                "verdict": "D219_BLOCKED_MISSING_REQUIRED_EVIDENCE",
                "missing_inputs": missing,
                "interpretation": "D219 cannot choose a surface of record because required evidence artifacts are missing.",
                "elapsed_seconds": round(time.time() - started, 6),
            }
        )
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return 1

    surfaces = surface_rows()
    targets = target_rows()
    blockers = blocker_rows()
    selected = [row for row in surfaces if row["surface_of_record_status"] == "select_for_next_validation"]
    verdict = "D219_LIMITED_B16_SELECTED_AS_SURFACE_OF_RECORD_NOT_FINAL_BGS"
    result.update(
        {
            "verdict": verdict,
            "selected_surface_of_record": selected[0]["surface"] if selected else None,
            "final_candidate_selected": False,
            "interpretation": (
                "D219 selects the limited B16 bridge as the surface of record for the next bounded validation stage, "
                "while preserving D215's conclusion that no surface is yet promotable as the final BGS candidate. "
                "This resolves the immediate execution ambiguity: posterior/equivalent known-truth and pipeline work should target the limited B16 bridge unless a new source-backed model-surface repair supersedes it. "
                "The decision does not close the final-candidate blocker, because active-CBL/full-54 restoration remains source/method blocked, no-CBL is a robustness target rather than the main Section 5 model, and joint CBL reparameterization remains a model-change hypothesis."
            ),
            "artifacts": {
                "surface_matrix": rel(SURFACE_TSV),
                "next_validation_targets": rel(TARGET_TSV),
                "blocker_update": rel(BLOCKER_TSV),
                "decision_memo": rel(DECISION_MEMO),
                "phase_result": rel(PHASE_RESULT),
                "gap_ledger": rel(GAP_LEDGER),
                "senior_readout": rel(SENIOR_READOUT),
            },
            "elapsed_seconds": round(time.time() - started, 6),
        }
    )

    write_tsv(
        SURFACE_TSV,
        surfaces,
        ["surface", "source_target", "executable_evidence", "final_candidate_status", "surface_of_record_status", "veto_or_limit", "next_action"],
    )
    write_tsv(
        TARGET_TSV,
        targets,
        ["target_id", "validation_target", "purpose", "entry_condition", "minimum_next_artifact"],
    )
    write_tsv(
        BLOCKER_TSV,
        blockers,
        ["committee_blocker", "status_after_d219", "d219_effect", "next_needed"],
    )
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    write_records(result, surfaces, targets, blockers)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
