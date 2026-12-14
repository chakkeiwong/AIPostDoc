#!/usr/bin/env python3
"""D81 blocker-clearance audit for BGS pre-model-choice work."""

from __future__ import annotations

import csv
import hashlib
import json
import math
import re
import subprocess
from pathlib import Path
from typing import Any

import numpy as np
import scipy.io as sio


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
LOCAL = PKG / "local_inputs"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

D75_MOD = FOUNDATION / "bgs_d75_remaining_blocker_resolution_2026_06_23/local_inputs/d75d_joint.mod"
D76_RUN = FOUNDATION / "bgs_d76_d75d_parameter_mapping_and_objective_accounting_2026_06_23/run"
D77_CHAIN = FOUNDATION / "bgs_d77_leading_d75d_candidate_consolidation_and_posterior_preflight_2026_06_23/local_inputs/d77_d75d_mh200/metropolis/d77_d75d_mh200_mh1_blck1.mat"
D80_RUN = FOUNDATION / "bgs_d80_option_c_rank_aware_lamb_cbl_and_option_b_posterior_protocol_2026_06_23/run"
YAML = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources/bgs_rnk_exo.yaml"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def run_octave_eval(code: str, label: str) -> dict[str, Any]:
    logs = RUN / "logs"
    logs.mkdir(parents=True, exist_ok=True)
    completed = subprocess.run(
        ["octave", "--no-gui", "--quiet", "--eval", code],
        cwd=ROOT,
        capture_output=True,
        text=True,
        timeout=120,
        check=False,
    )
    (logs / f"{label}_stdout.log").write_text(completed.stdout, encoding="utf-8")
    (logs / f"{label}_stderr.log").write_text(completed.stderr, encoding="utf-8")
    return {"returncode": completed.returncode, "stdout": completed.stdout, "stderr": completed.stderr}


def active_estimated_params_from_mod(path: Path) -> set[str]:
    text = path.read_text(encoding="utf-8", errors="replace")
    match = re.search(r"estimated_params\s*;(.*?)end\s*;", text, flags=re.S)
    if not match:
        return set()
    names: set[str] = set()
    for raw in match.group(1).splitlines():
        line = raw.split("//", 1)[0].strip()
        if not line:
            continue
        name = line.split(",", 1)[0].strip()
        if name and not name.startswith("stderr "):
            names.add(name)
    return names


def eight_row_audit() -> list[dict[str, Any]]:
    active = active_estimated_params_from_mod(D75_MOD)
    source_lines = YAML.read_text(encoding="utf-8", errors="replace").splitlines()
    row_specs = [
        {
            "parameter": "mean_spread",
            "value": "0.5739",
            "family": "empirical steady-state mean",
            "source_anchor": "YAML lines 157, 171, 236, 373",
            "why_fixed": "GZ spread mean enters the GZSpread observable and RK steady-state chain; D59 found source mean viable under start discipline.",
            "risk_if_wrong": "Wrong spread level changes RK/RB steady-state returns and bank divertibility calibration.",
            "classification": "defensible_calibration_requires_final_report_explanation",
        },
        {
            "parameter": "mean_term_spread",
            "value": "0.1975",
            "family": "empirical steady-state mean",
            "source_anchor": "YAML lines 170, 237, 372",
            "why_fixed": "10y-2y Treasury spread average anchors RB; D59-D61 showed active term spread interacts with banker curvature and theta failures.",
            "risk_if_wrong": "Term-spread level can move banker SDF/new-bank-worth chain and affect theta/LEV geometry.",
            "classification": "necessary_restriction_with_high_sensitivity",
        },
        {
            "parameter": "rho_g",
            "value": "0.8",
            "family": "shock persistence",
            "source_anchor": "YAML lines 124, 268, 336",
            "why_fixed": "Government shock persistence row was source calibrated; D59 repaired it one-at-a-time but D75-D keeps it fixed to avoid full-54 restoration drift before model-choice comparison.",
            "risk_if_wrong": "May affect fiscal shock dynamics, but not the current core liquidity-design decision.",
            "classification": "deferred_row_low_current_priority",
        },
        {
            "parameter": "rho_gz",
            "value": "0.01",
            "family": "shock cross-loading",
            "source_anchor": "YAML lines 124, 282, 351",
            "why_fixed": "Source cross-loading from productivity shock to government spending; D59 found source rho_gz finite/PD alone.",
            "risk_if_wrong": "Can contaminate productivity/fiscal decomposition but is not a current mode/covariance blocker.",
            "classification": "defensible_source_fixed_row",
        },
        {
            "parameter": "rho_i",
            "value": "0.5",
            "family": "shock persistence",
            "source_anchor": "YAML lines 128, 269, 337",
            "why_fixed": "Investment shock persistence repeatedly absorbed bad curvature in phi_y/pac/LEV repair attempts; D61/D62 source support used rho_i=0.5.",
            "risk_if_wrong": "Could hide persistence/data-identification weakness in investment and policy-front dynamics.",
            "classification": "necessary_restriction_with_boundary_history",
        },
        {
            "parameter": "rho_w",
            "value": "0.7",
            "family": "shock persistence",
            "source_anchor": "YAML lines 126, 272, 340",
            "why_fixed": "Wage-markup persistence hit near-boundary values in failed runs; D61/D62 source support used rho_w=0.7.",
            "risk_if_wrong": "Could hide wage-block persistence overfit and interact with zeta_w.",
            "classification": "necessary_restriction_with_boundary_history",
        },
        {
            "parameter": "rho_z",
            "value": "0.7",
            "family": "shock persistence",
            "source_anchor": "YAML lines 123, 266, 338",
            "why_fixed": "Productivity persistence repeatedly hit upper-bound/nonfinite Hessian rows in LEV/lamb_cbl repair; D61/D62 source support used rho_z=0.7.",
            "risk_if_wrong": "Could hide macro-persistence identification weakness.",
            "classification": "necessary_restriction_with_boundary_history",
        },
        {
            "parameter": "zeta_w",
            "value": "0.7",
            "family": "wage Calvo/indexation",
            "source_anchor": "YAML lines 185, 253, 325",
            "why_fixed": "D62 found active LEV failed through full zeta_w row; source zeta_w=0.7 repaired active phi_y+LEV finite/PD.",
            "risk_if_wrong": "Wage Phillips curve slope and labor/wage dynamics may be under-tested.",
            "classification": "necessary_restriction_with_source_repair_evidence",
        },
    ]
    source_text = "\n".join(f"{idx + 1}:{line}" for idx, line in enumerate(source_lines))
    for row in row_specs:
        row["active_in_d75d"] = row["parameter"] in active
        row["source_value_mentioned"] = row["parameter"] in source_text and row["value"] in source_text
        row["d81_status"] = "audited_fixed_row_not_a_lambda_model_choice"
    return row_specs


def objective_certificate() -> dict[str, Any]:
    path = D76_RUN / "d76_objective_accounting.tsv"
    rows = read_tsv(path)
    row = rows[0]
    out = {k: row[k] for k in row}
    out["source_tsv"] = str(path)
    out["classification_d81"] = (
        "likelihood residual is sub-log-unit; posterior residual about two units is "
        "prior-normalization/objective-accounting difference, not exact equivalence"
    )
    return out


def d80_profile_certificate() -> dict[str, Any]:
    path = D80_RUN / "d80_lamb_cbl_profile_short_summary.tsv"
    rows = read_tsv(path)
    finite = [
        row for row in rows
        if row.get("initial_log_posterior_or_likelihood", "").lower() not in {"", "nan"}
    ]
    results_ok = [row for row in rows if row.get("results_mat_exists", "").lower() == "true"]
    returncodes = sorted({row.get("dynare_returncode", "") for row in rows})
    values = [
        (float(row["lamb_cbl"]), float(row["initial_log_posterior_or_likelihood"]), float(row["laplace_log_data_density"]))
        for row in finite
    ]
    best_initial = max(values, key=lambda item: item[1]) if values else None
    best_laplace = max(values, key=lambda item: item[2]) if values else None
    return {
        "source_tsv": str(path),
        "points": len(rows),
        "finite_printed_points": len(finite),
        "results_mat_points": len(results_ok),
        "returncodes": ",".join(returncodes),
        "best_initial_lamb_cbl": best_initial[0] if best_initial else None,
        "best_laplace_lamb_cbl": best_laplace[0] if best_laplace else None,
        "classification_d81": (
            "quarantine_as_sensitivity_log_only: all points printed finite profile values, "
            "but exit -11/no results.mat means not a runnable-artifact gate"
        ),
    }


def chain_smoke() -> dict[str, Any]:
    data = sio.loadmat(D77_CHAIN)
    x2 = np.asarray(data.get("x2", np.array([])))
    logpo2 = np.asarray(data.get("logpo2", np.array([]))).reshape(-1)
    accepted = data.get("accepted_draws_this_file", np.array([[math.nan]]))
    accepted_value = float(np.ravel(accepted)[0]) if np.size(accepted) else math.nan
    unique_rows = int(np.unique(x2, axis=0).shape[0]) if x2.ndim == 2 and x2.size else 0
    split_mean_diff = math.nan
    if logpo2.size >= 20:
        first = logpo2[: logpo2.size // 2]
        second = logpo2[logpo2.size // 2 :]
        split_mean_diff = float(np.mean(second) - np.mean(first))
    return {
        "chain_path": str(D77_CHAIN),
        "x2_shape": list(x2.shape),
        "x2_finite": f"{int(np.isfinite(x2).sum())}/{int(x2.size)}",
        "logpo2_shape": list(logpo2.shape),
        "logpo2_finite": f"{int(np.isfinite(logpo2).sum())}/{int(logpo2.size)}",
        "logpo2_min": float(np.min(logpo2)) if logpo2.size else math.nan,
        "logpo2_median": float(np.median(logpo2)) if logpo2.size else math.nan,
        "logpo2_max": float(np.max(logpo2)) if logpo2.size else math.nan,
        "accepted_draws_this_file": accepted_value,
        "acceptance_rate_proxy": accepted_value / float(logpo2.size) if logpo2.size else math.nan,
        "unique_row_proxy": unique_rows,
        "split_logpo2_mean_second_minus_first": split_mean_diff,
        "classification_d81": (
            "diagnostic_plumbing_pass_only: one 200-draw chain cannot establish convergence; "
            "future D82 needs multi-chain Rhat/ESS/trace diagnostics"
        ),
    }


def shock_gate_rows() -> list[dict[str, Any]]:
    return [
        {
            "gate": "posterior_validity",
            "requirement": "multi-chain posterior diagnostics pass for each lambda_CBL candidate being analyzed",
            "status": "blocking_before_counterfactuals",
        },
        {
            "gate": "candidate_symmetry",
            "requirement": "lambda_CBL=0 and lambda_CBL=0.149 variants must use matched data, observables, fixed-row policy, chain budget, and diagnostics",
            "status": "required_for_fair_economic_analysis",
        },
        {
            "gate": "target_definition",
            "requirement": "name exact BGS figures/tables or economic moments to replicate before extraction",
            "status": "not_yet_defined",
        },
        {
            "gate": "shock_definition",
            "requirement": "declare shocks: e_cbl, e_qe_b, e_qe_k, e_lk, policy shock, and whether ZLB/OBC path is included",
            "status": "not_yet_defined",
        },
        {
            "gate": "comparison_metric",
            "requirement": "predeclare IRF signs, peak timing, posterior interval comparison, or counterfactual decomposition metric",
            "status": "not_yet_defined",
        },
        {
            "gate": "nonclaim_boundary",
            "requirement": "no QE/CBL headline or BGS truth claim unless target-specific posterior and economic gates pass",
            "status": "mandatory",
        },
    ]


def main() -> None:
    RUN.mkdir(parents=True, exist_ok=True)
    LOCAL.mkdir(parents=True, exist_ok=True)

    artifacts = [
        {"role": "D75-D mod", "path": str(D75_MOD), "exists": D75_MOD.exists(), "sha256": sha256(D75_MOD) if D75_MOD.exists() else ""},
        {"role": "D77 MH200 chain", "path": str(D77_CHAIN), "exists": D77_CHAIN.exists(), "sha256": sha256(D77_CHAIN) if D77_CHAIN.exists() else ""},
        {"role": "D76 objective accounting", "path": str(D76_RUN / "d76_objective_accounting.tsv"), "exists": (D76_RUN / "d76_objective_accounting.tsv").exists(), "sha256": sha256(D76_RUN / "d76_objective_accounting.tsv") if (D76_RUN / "d76_objective_accounting.tsv").exists() else ""},
        {"role": "D80 profile summary", "path": str(D80_RUN / "d80_lamb_cbl_profile_short_summary.tsv"), "exists": (D80_RUN / "d80_lamb_cbl_profile_short_summary.tsv").exists(), "sha256": sha256(D80_RUN / "d80_lamb_cbl_profile_short_summary.tsv") if (D80_RUN / "d80_lamb_cbl_profile_short_summary.tsv").exists() else ""},
    ]
    write_tsv(RUN / "d81_artifact_manifest.tsv", artifacts, ["role", "path", "exists", "sha256"])

    row_audit = eight_row_audit()
    write_tsv(
        RUN / "d81_eight_fixed_row_audit.tsv",
        row_audit,
        [
            "parameter",
            "value",
            "family",
            "source_anchor",
            "active_in_d75d",
            "source_value_mentioned",
            "why_fixed",
            "risk_if_wrong",
            "classification",
            "d81_status",
        ],
    )

    obj = objective_certificate()
    write_tsv(RUN / "d81_objective_residual_certificate.tsv", [obj], list(obj.keys()))

    profile = d80_profile_certificate()
    write_tsv(RUN / "d81_profile_replay_quarantine.tsv", [profile], list(profile.keys()))

    chain = chain_smoke()
    write_tsv(RUN / "d81_posterior_chain_smoke.tsv", [chain], list(chain.keys()))

    gates = shock_gate_rows()
    write_tsv(RUN / "d81_shock_counterfactual_readiness_gate.tsv", gates, ["gate", "requirement", "status"])

    result = {
        "artifact_manifest": artifacts,
        "eight_fixed_row_audit": row_audit,
        "objective_certificate": obj,
        "profile_certificate": profile,
        "posterior_chain_smoke": chain,
        "shock_counterfactual_gates": gates,
        "verdict": "D81_AUDIT_TABLES_CREATED_NO_MODEL_CHOICE",
    }
    (RUN / "d81_blocker_clearance_audit_result.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
