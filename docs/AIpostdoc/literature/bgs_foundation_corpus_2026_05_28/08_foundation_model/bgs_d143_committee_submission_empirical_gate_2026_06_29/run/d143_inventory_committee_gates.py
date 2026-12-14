#!/usr/bin/env python3
"""Inventory D143 committee-readiness gates from prior BGS artifacts."""

from __future__ import annotations

import csv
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
D143 = BASE / "bgs_d143_committee_submission_empirical_gate_2026_06_29"
RUN = D143 / "run"


def read_text(rel: str) -> str:
    path = BASE / rel
    if not path.exists():
        return ""
    return path.read_text(encoding="utf-8", errors="replace")


def read_json(rel: str) -> dict:
    path = BASE / rel
    if not path.exists():
        return {}
    with path.open("r", encoding="utf-8") as fh:
        return json.load(fh)


def exists(rel: str) -> bool:
    return (BASE / rel).exists()


def git_commit() -> str:
    try:
        out = subprocess.check_output(
            ["git", "rev-parse", "HEAD"],
            cwd=str(ROOT),
            text=True,
            stderr=subprocess.DEVNULL,
        )
        return out.strip()
    except Exception:
        return "UNKNOWN"


def gate_row(gate: str, status: str, evidence: str, blocker: str, next_step: str) -> dict:
    return {
        "gate": gate,
        "status": status,
        "evidence": evidence,
        "blocker": blocker,
        "next_legitimate_step": next_step,
    }


def main() -> int:
    t0 = time.time()
    RUN.mkdir(parents=True, exist_ok=True)

    d136 = read_json(
        "bgs_d136_b16_strong_tau_continuation_2026_06_28/"
        "run/d136_b16_strong_tau_continuation_result.json"
    )
    d138 = read_json(
        "bgs_d138_post_d137_final_code_doc_gate_audit_2026_06_28/"
        "run/d138_final_code_doc_gate_audit_result.json"
    )
    d139a = read_json(
        "bgs_d139a_pydsge_dynare_same_surface_replication_gate_2026_06_28/"
        "run/d139a_same_surface_replication_gate_result.json"
    )
    d140 = read_json(
        "bgs_d140_published_counterfactual_target_preflight_2026_06_28/"
        "run/counterfactual_preflight_result.json"
    )
    d120 = read_text(
        "bgs_d120_active_lambcbl_boundary_observation_state_derivation_2026_06_27/"
        "hypothesis_node_table.md"
    )

    d139a_best = d139a.get("best_pass_row", {})
    d139a_rows = d139a.get("objective_rows", [])
    backend_best_blocked = any(
        row.get("label") == "d139a_b"
        and "BLOCKED" in str(row.get("classification", ""))
        for row in d139a_rows
    )

    d136_decision = d136.get("decision", {})
    d140_flags = d140.get("simulation_flag_counts", {})
    d140_sample_count = d140.get("sample_count")

    gates = [
        gate_row(
            "candidate_surface",
            "limited_pass",
            "D136/D138 support B16 strong-tau restricted endpoint; D120 classifies fixed-low lamb_cbl as restricted sensitivity.",
            "Active lamb_cbl and full Section 5/full54 truth remain outside the endpoint.",
            "Keep B16 as current restricted candidate; do not claim active/full BGS truth unless active-CBL/full54 gates are separately repaired.",
        ),
        gate_row(
            "pydsge_dynare_same_surface",
            "limited_pass",
            "D139A raw/mode point likelihood residual = %.12g; prior-normalization residual = %.12g."
            % (
                float(d139a_best.get("pydsge_llike_minus_dynare_implied_llike", float("nan"))),
                float(d139a_best.get("pydsge_minus_dynare_prior", float("nan"))),
            ),
            "Agreement is one Dynare-compatible raw/mode point; backend-best transformed point is not a usable Dynare objective."
            if backend_best_blocked
            else "Agreement scope beyond one point is not established.",
            "Inspect whether D139A can generate additional same-surface raw points near posterior support; otherwise report one-point bridge limit.",
        ),
        gate_row(
            "posterior_diagnostics",
            "diagnostic_pass_with_limits"
            if d136_decision.get("b16_strong_tau_diagnostic_support")
            else "blocked",
            "D136 two append-only seeds pass strong tau gate; min steps/(50 tau) = %.4g and %.4g; best log-prob spread = %.4g."
            % (
                float(d136.get("combined_summaries", [{}, {}])[0].get("min_nsteps_over_50tau", float("nan"))),
                float(d136.get("combined_summaries", [{}, {}])[1].get("min_nsteps_over_50tau", float("nan"))),
                float(d136_decision.get("best_log_prob_spread", float("nan"))),
            ),
            "D136 explicitly makes no publication-grade posterior moments or economic interpretation claim.",
            "Create posterior-moment/convergence audit: what moments can be reported from existing chains, what extra chains/ESS/Rhat/effective sample evidence would be required.",
        ),
        gate_row(
            "synthetic_known_truth",
            "missing",
            "No D143-available evidence found for known-truth recovery on the selected B16 candidate.",
            "Committee claim lacks independent correctness stress test.",
            "Build a bounded synthetic-data preflight or write why selected pydsge/Dynare tools cannot support it within current package.",
        ),
        gate_row(
            "counterfactual_generation",
            "author_output_replay_pass_with_limits",
            "D140 reproduces public author-output headline path with sample_count=%s and flags=%s."
            % (d140_sample_count, d140_flags),
            "D140 uses stored public author outputs; it is not an independent reconstruction-generated counterfactual.",
            "Separate author-output replication from independent counterfactual gate; inspect feasibility of independent generation from B16 chains and stored shocks.",
        ),
        gate_row(
            "active_lamb_cbl",
            "blocked_or_deferred",
            "D120-H1 source-blocks ordinary interior active lamb_cbl; H2/H6/H7 remain boundary/state-contract derivation questions.",
            "No active-liquidity restoration accepted; fixed-low lamb_cbl is a restricted sensitivity.",
            "If final target requires active CBL, write a source/math delta for H2/H6/H7 before runtime; otherwise document restricted-target verdict.",
        ),
        gate_row(
            "human_committee_report",
            "blocked",
            "D142 monograph exists but says publication-grade empirical results are missing.",
            "Human report cannot be committee-submission final until empirical/code gates above are resolved or honestly blocked.",
            "Integrate D143 empirical verdict into a human-readable final report only after gate status is settled.",
        ),
    ]

    artifact_rows = [
        {
            "artifact": "D136 strong tau result JSON",
            "exists": exists(
                "bgs_d136_b16_strong_tau_continuation_2026_06_28/"
                "run/d136_b16_strong_tau_continuation_result.json"
            ),
            "path": str(
                BASE
                / "bgs_d136_b16_strong_tau_continuation_2026_06_28"
                / "run/d136_b16_strong_tau_continuation_result.json"
            ),
        },
        {
            "artifact": "D139A same-surface result JSON",
            "exists": exists(
                "bgs_d139a_pydsge_dynare_same_surface_replication_gate_2026_06_28/"
                "run/d139a_same_surface_replication_gate_result.json"
            ),
            "path": str(
                BASE
                / "bgs_d139a_pydsge_dynare_same_surface_replication_gate_2026_06_28"
                / "run/d139a_same_surface_replication_gate_result.json"
            ),
        },
        {
            "artifact": "D140 counterfactual preflight JSON",
            "exists": exists(
                "bgs_d140_published_counterfactual_target_preflight_2026_06_28/"
                "run/counterfactual_preflight_result.json"
            ),
            "path": str(
                BASE
                / "bgs_d140_published_counterfactual_target_preflight_2026_06_28"
                / "run/counterfactual_preflight_result.json"
            ),
        },
        {
            "artifact": "D120 active-CBL hypothesis table",
            "exists": bool(d120),
            "path": str(
                BASE
                / "bgs_d120_active_lambcbl_boundary_observation_state_derivation_2026_06_27"
                / "hypothesis_node_table.md"
            ),
        },
    ]

    gate_tsv = RUN / "d143_committee_gate_matrix.tsv"
    with gate_tsv.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(gates[0]))
        writer.writeheader()
        writer.writerows(gates)

    artifact_tsv = RUN / "d143_artifact_inventory.tsv"
    with artifact_tsv.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=["artifact", "exists", "path"])
        writer.writeheader()
        writer.writerows(artifact_rows)

    result = {
        "phase": "D143",
        "verdict": "D143_INITIAL_GATE_INVENTORY_COMPLETE",
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_version": sys.version,
        "platform": platform.platform(),
        "wall_seconds": time.time() - t0,
        "gate_tsv": str(gate_tsv),
        "artifact_tsv": str(artifact_tsv),
        "gates": gates,
        "committee_ready": False,
        "blocking_gates": [
            row["gate"]
            for row in gates
            if row["status"] not in {"pass", "limited_pass", "diagnostic_pass_with_limits", "author_output_replay_pass_with_limits"}
        ],
        "non_claims": [
            "no_committee_submission_readiness",
            "no_unique_bgs_truth",
            "no_active_lamb_cbl_repair",
            "no_publication_grade_posterior_moment_claim",
            "no_independent_counterfactual_generation_claim",
            "no_source_yaml_data_model_edit",
        ],
    }

    result_json = RUN / "d143_initial_gate_inventory_result.json"
    result_json.write_text(json.dumps(result, indent=2, sort_keys=True), encoding="utf-8")
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
