#!/usr/bin/env python3
"""D170 six-gate committee-submission feasibility triage.

This is an inspection-first diagnostic. It records what evidence exists for
the six D169 committee blockers and nominates the smallest legitimate next
diagnostic. It does not run MCMC, generate counterfactuals, or certify
committee readiness.
"""

from __future__ import annotations

import csv
import hashlib
import json
import os
import platform
import subprocess
import sys
import time
from pathlib import Path


ROOT = Path(__file__).resolve().parents[7]
BASE = (
    ROOT
    / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28"
    / "08_foundation_model"
)
SNAP = ROOT / "docs/AIpostdoc/thesis_snapshots"
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"


ARTIFACTS = {
    "d168_pdf": SNAP
    / "bgs_d168_human_monograph_after_q_vector_timing_audit_2026_06_29"
    / "bgs_human_derivation_monograph_d168.pdf",
    "d168_tex": SNAP
    / "bgs_d168_human_monograph_after_q_vector_timing_audit_2026_06_29"
    / "bgs_human_derivation_monograph_d168.tex",
    "d169_synthesis": BASE
    / "bgs_d169_goal_close_exact_blocked_gap_synthesis_2026_06_29"
    / "d169_goal_window_synthesis.md",
    "d139a_result": BASE
    / "bgs_d139a_pydsge_dynare_same_surface_replication_gate_2026_06_28"
    / "run/d139a_same_surface_replication_gate_result.json",
    "d139a_script": BASE
    / "bgs_d139a_pydsge_dynare_same_surface_replication_gate_2026_06_28"
    / "run/d139a_same_surface_replication_gate.py",
    "d139a_dynare_mod": BASE
    / "bgs_d139a_pydsge_dynare_same_surface_replication_gate_2026_06_28"
    / "local_inputs/d139a_m.mod",
    "d139a_mapping": BASE
    / "bgs_d139a_pydsge_dynare_same_surface_replication_gate_2026_06_28"
    / "run/same_surface_mapping_table.tsv",
    "d140_result": BASE
    / "bgs_d140_published_counterfactual_target_preflight_2026_06_28"
    / "run/counterfactual_preflight_result.json",
    "d140_author_counterfactuals": BASE
    / "bgs_d140_published_counterfactual_target_preflight_2026_06_28"
    / "author_code_witnesses/counterfactuals.py",
    "d143_gate_matrix": BASE
    / "bgs_d143_committee_submission_empirical_gate_2026_06_29"
    / "run/d143_committee_gate_matrix.tsv",
    "d143_extract_result": BASE
    / "bgs_d143_committee_submission_empirical_gate_2026_06_29"
    / "run/d143_b16_extract_counterfactual_preflight_result.json",
    "d143_posterior_result": BASE
    / "bgs_d143_committee_submission_empirical_gate_2026_06_29"
    / "run/d143_posterior_moment_readiness_audit_result.json",
    "d153_events": BASE
    / "bgs_d153_b16_official_mask_obc_flag_localization_2026_06_29"
    / "run/d153_obc_flag_events.tsv",
    "d163_vectors": BASE
    / "bgs_d163_binding_event_full_vector_export_2026_06_29"
    / "run/d163_binding_event_full_vectors.npz",
    "d164_result": BASE
    / "bgs_d164_independent_event_binding_sign_comparator_2026_06_29"
    / "run/d164_independent_event_binding_sign_comparator_result.json",
    "d167_result": BASE
    / "bgs_d167_q_vector_timing_source_audit_2026_06_29"
    / "run/d167_q_vector_timing_source_audit_result.json",
    "b16_yaml": BASE
    / "bgs_d115_dual_lane_restricted_posterior_and_full54_repair_2026_06_26"
    / "local_inputs/bgs_rnk_exo_l68a_d75d_d115_b5_sw_prior_center_coupling.yaml",
    "b16_data": BASE
    / "bgs_d115_dual_lane_restricted_posterior_and_full54_repair_2026_06_26"
    / "local_inputs/BGS_est_data_d115_lane_b5.csv",
    "b16_mode": BASE
    / "bgs_d115_dual_lane_restricted_posterior_and_full54_repair_2026_06_26"
    / "local_inputs/d115_lane_b5_d75d_mode.mat",
    "b16_backend": BASE
    / "bgs_d115_dual_lane_restricted_posterior_and_full54_repair_2026_06_26"
    / "run/output/d115_lane_b16_b11_best_recenter_dime_64w256.h5",
    "d136_result": BASE
    / "bgs_d136_b16_strong_tau_continuation_2026_06_28"
    / "run/d136_b16_strong_tau_continuation_result.json",
}


def rel(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def read_text(path: Path) -> str:
    if not path.exists():
        return ""
    return path.read_text(encoding="utf-8", errors="replace")


def read_json(path: Path) -> dict:
    if not path.exists():
        return {}
    with path.open("r", encoding="utf-8") as fh:
        return json.load(fh)


def read_tsv(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        return []
    with path.open("r", encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh, delimiter="\t"))


def git_commit() -> str:
    try:
        return subprocess.check_output(
            ["git", "rev-parse", "HEAD"],
            cwd=str(ROOT),
            text=True,
            stderr=subprocess.DEVNULL,
        ).strip()
    except Exception:
        return "UNKNOWN"


def write_tsv(path: Path, rows: list[dict[str, object]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def artifact_inventory() -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    for key, path in ARTIFACTS.items():
        rows.append(
            {
                "artifact_id": key,
                "exists": path.exists(),
                "size_bytes": path.stat().st_size if path.exists() else 0,
                "sha256": sha256(path) if path.exists() and path.is_file() else "",
                "path": rel(path),
            }
        )
    return rows


def classify_synthetic_evidence() -> dict[str, object]:
    d143_rows = read_tsv(ARTIFACTS["d143_gate_matrix"])
    synthetic_row = next((row for row in d143_rows if row.get("gate") == "synthetic_known_truth"), {})
    d56b_review = BASE / "bgs_d56b_short_dynare_mcmc_mechanics_ladder_2026_06_20" / "supervisor_review.md"
    d56b_text = read_text(d56b_review)
    mechanics_scaffold_seen = "synthetic mode/covariance scaffold" in d56b_text
    return {
        "accepted_known_truth_found": False,
        "d143_status": synthetic_row.get("status", "missing"),
        "d143_evidence": synthetic_row.get("evidence", ""),
        "mechanics_scaffold_seen": mechanics_scaffold_seen,
        "mechanics_scaffold_counts_as_known_truth": False,
        "next_design": (
            "Build a bounded known-truth preflight using the restricted B16 surface: "
            "declare a generator, known parameter/object vector, observable mapping, "
            "likelihood accounting, pydsge evaluator, Dynare evaluator, and tolerances."
        ),
    }


def gate_rows() -> list[dict[str, object]]:
    d139a = read_json(ARTIFACTS["d139a_result"])
    d140 = read_json(ARTIFACTS["d140_result"])
    d143_extract = read_json(ARTIFACTS["d143_extract_result"])
    d143_posterior = read_json(ARTIFACTS["d143_posterior_result"])
    d164 = read_json(ARTIFACTS["d164_result"])
    d167 = read_json(ARTIFACTS["d167_result"])
    d169_text = read_text(ARTIFACTS["d169_synthesis"])
    synth = classify_synthetic_evidence()

    d139a_best = d139a.get("best_pass_row", {})
    d140_flags = d140.get("simulation_flag_counts", {})
    d143_extract_decision = d143_extract.get("decision", {})

    return [
        {
            "gate": "full_path_exact_obc_comparator",
            "current_status": "open",
            "strongest_evidence": (
                "D153-D167 provide source-timing-faithful event-level evidence; "
                f"D164 verdict={d164.get('verdict', 'missing')}; "
                f"D167 verdict={d167.get('verdict', 'missing')}."
            ),
            "missing_positive_evidence": "whole-path official-mask lower-bound comparator or exact regime path",
            "smallest_next_diagnostic": "D170-C inspect D153-D167 payloads and author/pydsge OBC code to choose pydsge exact-spell replay vs Dynare/OccBin comparator.",
            "committee_ready_now": False,
            "claim_boundary": "event-level checks do not validate full counterfactual path or effect sizes",
        },
        {
            "gate": "official_effect_size_validation",
            "current_status": "blocked_by_full_path_obc",
            "strongest_evidence": (
                f"D140 author-output replay sample_count={d140.get('sample_count')}; "
                f"flags={d140_flags}."
            ),
            "missing_positive_evidence": "effect sizes generated and validated from source-faithful structural pipeline",
            "smallest_next_diagnostic": "Only after full-path OBC comparator passes, rerun effect-size calculation from accepted path.",
            "committee_ready_now": False,
            "claim_boundary": "stored author-output reproduction is not structural effect validation",
        },
        {
            "gate": "final_candidate_model_decision",
            "current_status": "open_restricted_b16_leads",
            "strongest_evidence": "D136/D138/D143 support restricted B16 with fixed-low lamb_cbl and limits.",
            "missing_positive_evidence": "PI/report decision whether restricted B16 is final target or active-CBL/full-surface remains required",
            "smallest_next_diagnostic": "Write candidate decision table: restricted B16 accepted-with-nonclaims vs reopen active-CBL H2/H6/H7.",
            "committee_ready_now": False,
            "claim_boundary": "restricted B16 is not active-liquidity/full Section 5 BGS truth",
        },
        {
            "gate": "publication_grade_posterior_evidence",
            "current_status": "diagnostic_pass_with_limits",
            "strongest_evidence": (
                f"D143 posterior audit verdict={d143_posterior.get('verdict', 'missing')}; "
                f"claim boundary={d143_posterior.get('claim_boundary', '')}"
            ),
            "missing_positive_evidence": "publication-grade posterior/economic-moment package with declared convergence and interpretation gates",
            "smallest_next_diagnostic": "Inventory existing D132/D136 chains and write posterior publication gate ladder; run only if separately authorized.",
            "committee_ready_now": False,
            "claim_boundary": "diagnostic chains do not by themselves support economic posterior interpretation",
        },
        {
            "gate": "independent_regeneration_pipeline",
            "current_status": "blocked",
            "strongest_evidence": (
                f"D143 extraction preflight decision={d143_extract_decision}; "
                f"D140 author-output replay exists."
            ),
            "missing_positive_evidence": "fresh model/data/posterior/shock/mask-to-counterfactual generation pipeline",
            "smallest_next_diagnostic": "Resume from D143/D144-D152 nonfinite simulation/extraction blockers with finite-location and source-faithful shock-domain audit.",
            "committee_ready_now": False,
            "claim_boundary": "author-output replay is not independent regeneration",
        },
        {
            "gate": "independent_synthetic_known_truth_validation",
            "current_status": "missing",
            "strongest_evidence": synth["d143_evidence"],
            "missing_positive_evidence": "known-truth synthetic data generation/evaluation/recovery for both pydsge and Dynare",
            "smallest_next_diagnostic": synth["next_design"],
            "committee_ready_now": False,
            "claim_boundary": "mechanics synthetic mode/start scaffolds do not count as known-truth validation",
        },
    ]


def main() -> int:
    t0 = time.time()
    RUN.mkdir(parents=True, exist_ok=True)

    artifacts = artifact_inventory()
    gates = gate_rows()
    synthetic = classify_synthetic_evidence()

    artifact_fields = ["artifact_id", "exists", "size_bytes", "sha256", "path"]
    gate_fields = [
        "gate",
        "current_status",
        "strongest_evidence",
        "missing_positive_evidence",
        "smallest_next_diagnostic",
        "committee_ready_now",
        "claim_boundary",
    ]

    artifact_tsv = RUN / "d170_artifact_inventory.tsv"
    gate_tsv = RUN / "d170_six_gate_feasibility_matrix.tsv"
    write_tsv(artifact_tsv, artifacts, artifact_fields)
    write_tsv(gate_tsv, gates, gate_fields)

    all_required_artifacts_exist = all(
        row["exists"]
        for row in artifacts
        if row["artifact_id"]
        in {
            "d168_pdf",
            "d168_tex",
            "d169_synthesis",
            "d139a_result",
            "d139a_dynare_mod",
            "d143_gate_matrix",
            "b16_yaml",
            "b16_data",
            "b16_mode",
        }
    )
    committee_ready = all(bool(row["committee_ready_now"]) for row in gates)
    result = {
        "phase": "D170-A",
        "verdict": "D170_A_SIX_GATE_FEASIBILITY_TRIAGE_COMPLETE_NOT_COMMITTEE_READY",
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_version": sys.version,
        "platform": platform.platform(),
        "cwd": os.getcwd(),
        "wall_seconds": time.time() - t0,
        "artifact_inventory": rel(artifact_tsv),
        "six_gate_matrix": rel(gate_tsv),
        "all_required_artifacts_exist": all_required_artifacts_exist,
        "committee_ready": committee_ready,
        "open_gates": [row["gate"] for row in gates if not row["committee_ready_now"]],
        "synthetic_known_truth_classification": synthetic,
        "next_priority": [
            "D170-B design/probe independent synthetic known-truth test if pydsge/Dynare APIs support bounded generation/evaluation.",
            "D170-C full-path OBC comparator feasibility: pydsge exact-spell replay vs Dynare/OccBin vs approximation-only boundary.",
            "D170-D candidate/posterior/regeneration decision table for committee report.",
        ],
        "nonclaims": [
            "no_committee_submission_readiness",
            "no_final_bgs_truth",
            "no_known_truth_synthetic_validation_yet",
            "no_full_path_exact_obc_validation",
            "no_official_effect_size_validation",
            "no_publication_grade_posterior_claim",
            "no_source_yaml_data_model_edit",
        ],
    }

    result_path = RUN / "d170_six_gate_feasibility_triage_result.json"
    result_path.write_text(json.dumps(result, indent=2, sort_keys=True), encoding="utf-8")
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
