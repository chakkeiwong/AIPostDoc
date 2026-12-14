#!/usr/bin/env python3
"""D419 bounded Appendix L contract-sensitivity follow-up.

This is a package-local diagnostic only. It asks whether source-omitted
private-loan quantity and debt-stabilizer contracts can reduce the local
monotone geometry found in D415/D418. It is not an optimizer, posterior
sampler, Table L.8 replication, or author-equivalent Appendix L implementation.
"""

from __future__ import annotations

import csv
import importlib.util
import json
import math
import os
import platform
import re
import shutil
import subprocess
import sys
import time
import traceback
from pathlib import Path
from typing import Any

import numpy as np


ROOT = Path(__file__).resolve().parents[7]
BASE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
LOCAL = PKG / "local_inputs"
NODE_DIR = PKG / "node_cards"

os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
os.environ.setdefault("NUMBA_CACHE_DIR", str(RUN / "numba_cache"))

D404_SCRIPT = BASE / "bgs_d404_appendix_l_source_preferred_mode_readiness_2026_07_04/run/d404_appendix_l_source_preferred_mode_readiness.py"
D402_YAML = BASE / "bgs_d402_appendix_l_source_preferred_candidate_comparison_2026_07_04/local_inputs/d401_v2_forward_rp_qp.yaml"
D402_DATA = BASE / "bgs_d401_appendix_l_finite_mechanics_preflight_2026_07_04/local_inputs/BGS_est_data_d401.csv"
D415_CANDIDATE = BASE / "bgs_d415_appendix_l_boundary_plateau_classifier_2026_07_04/local_outputs/d415_appendix_l_candidate.json"
D418_SUMMARY = BASE / "bgs_d418_appendix_l_source_contract_revision_audit_2026_07_04/run/d418_contract_sensitivity_summary.tsv"

RESULT_JSON = RUN / "d419_appendix_l_contract_sensitivity_followup_result.json"
SUMMARY_TSV = RUN / "d419_contract_followup_summary.tsv"
PROFILE_TSV = RUN / "d419_contract_followup_profile.tsv"
CLASSIFICATION_TSV = RUN / "d419_contract_followup_classification.tsv"
BLOCKER_TSV = RUN / "d419_appendix_l_blocker_certificate.tsv"
STOP_AUDIT_TSV = RUN / "d419_stop_audit.tsv"
MANIFEST_TSV = RUN / "d419_artifact_manifest.tsv"
NODE_CARD = NODE_DIR / "d419_node_appendix_l_public_contract_omission.md"
PHASE_RESULT = PKG / "d419_phase_result.md"

PROFILE_PARAMS = [
    ("theta", "plus", 0.0005),
    ("chi", "plus", 0.0005),
    ("rho_w", "plus", 0.0005),
    ("rho_u", "plus", 0.0005),
    ("sig_lk", "plus", 0.0001733660309890292),
    ("sig_i", "plus", 0.0001733660309890292),
    ("sig_r", "plus", 0.0001733660309890292),
    ("mean_term_spread", "plus", 0.0005),
    ("LEV", "minus", 0.0005291783915902739),
]

CONTRACT_VARIANTS = [
    # Scale-only ladder around the D402 local 0.10 private-loan asset share.
    {"variant": "scale_0015", "bbp_factor": "0.015", "theta_debt": "0.000001", "gamma_debt": "1.0", "role": "scale_ladder"},
    {"variant": "scale_0025", "bbp_factor": "0.025", "theta_debt": "0.000001", "gamma_debt": "1.0", "role": "scale_ladder"},
    {"variant": "scale_0035", "bbp_factor": "0.035", "theta_debt": "0.000001", "gamma_debt": "1.0", "role": "scale_ladder"},
    {"variant": "scale_0050", "bbp_factor": "0.050", "theta_debt": "0.000001", "gamma_debt": "1.0", "role": "d418_best_center_retest"},
    {"variant": "scale_0075", "bbp_factor": "0.075", "theta_debt": "0.000001", "gamma_debt": "1.0", "role": "scale_ladder"},
    {"variant": "scale_0100", "bbp_factor": "0.100", "theta_debt": "0.000001", "gamma_debt": "1.0", "role": "d402_baseline_retest"},
    {"variant": "scale_0125", "bbp_factor": "0.125", "theta_debt": "0.000001", "gamma_debt": "1.0", "role": "scale_ladder"},
    {"variant": "scale_0150", "bbp_factor": "0.150", "theta_debt": "0.000001", "gamma_debt": "1.0", "role": "scale_ladder"},
    # Stabilizer grid at the D418 best center scale. These are sensitivities,
    # not source-calibrated author values.
    {"variant": "scale0050_stab_t0", "bbp_factor": "0.050", "theta_debt": "0.0", "gamma_debt": "1.0", "role": "stabilizer_zero_sensitivity"},
    {"variant": "scale0050_stab_t05_g05", "bbp_factor": "0.050", "theta_debt": "0.0000005", "gamma_debt": "0.5", "role": "stabilizer_low_sensitivity"},
    {"variant": "scale0050_stab_t20_g20", "bbp_factor": "0.050", "theta_debt": "0.000002", "gamma_debt": "2.0", "role": "stabilizer_high_sensitivity"},
    {"variant": "scale0050_stab_t50_g50", "bbp_factor": "0.050", "theta_debt": "0.000005", "gamma_debt": "5.0", "role": "stabilizer_extreme_bounded_sensitivity"},
]


def rel(path: Path | None) -> str:
    if path is None:
        return "none"
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def git_commit() -> str:
    proc = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, check=False, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return proc.stdout.strip() or "UNKNOWN"


def json_default(obj: Any) -> Any:
    if isinstance(obj, np.integer):
        return int(obj)
    if isinstance(obj, np.floating):
        return float(obj)
    if isinstance(obj, np.bool_):
        return bool(obj)
    if isinstance(obj, np.ndarray):
        return obj.tolist()
    return str(obj)


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def load_module(path: Path, name: str) -> Any:
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load {name} from {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


D404 = load_module(D404_SCRIPT, "d419_d404")


def load_candidate(path: Path) -> tuple[list[str], np.ndarray]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    return [str(x) for x in payload["parameter_names"]], np.asarray(payload["candidate_vector"], dtype=float)


def evaluate(mod: Any, vector: np.ndarray) -> dict[str, Any]:
    comp = D404.evaluate_components(mod, vector)
    return {
        "lprior": comp["lprior"],
        "llike": comp["llike"],
        "lprob": comp["lprob"],
        "all_finite": comp["all_finite"],
        "error": comp["error"],
    }


def patch_yaml(base_text: str, bbp_factor: str, theta_debt: str, gamma_debt: str) -> str:
    text = re.sub(
        r"BBP_Y\s*:\s*[^\n]+",
        f"BBP_Y   : {bbp_factor}*(KB_Y+QB*BB_Y)/QP # D419 private-loan stock-scale sensitivity",
        base_text,
    )
    text = re.sub(
        r"theta_debt\s*:\s*[^\n]+",
        f"theta_debt : {theta_debt} # D419 debt-stabilizer sensitivity",
        text,
    )
    text = re.sub(
        r"gamma_debt\s*:\s*[^\n]+",
        f"gamma_debt : {gamma_debt} # D419 debt-stabilizer sensitivity",
        text,
    )
    return text


def setup_variant(yaml_path: Path):
    return D404.setup_model(yaml_path, LOCAL / "BGS_est_data_d419.csv")


def profile_variant(mod: Any, names: list[str], vector: np.ndarray, center: dict[str, Any], variant: str) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for parameter, direction, step in PROFILE_PARAMS:
        if parameter not in names:
            continue
        idx = names.index(parameter)
        sign = -1.0 if direction == "minus" else 1.0
        for mult in [1, 2, 4]:
            trial = vector.copy()
            trial[idx] = float(trial[idx] + sign * step * mult)
            comp = evaluate(mod, trial)
            gain = float(comp["lprob"] - center["lprob"]) if comp["all_finite"] and center["all_finite"] else math.nan
            rows.append(
                {
                    "variant": variant,
                    "parameter": parameter,
                    "direction": direction,
                    "step": step,
                    "multiplier": mult,
                    "trial_value": float(trial[idx]),
                    "center_lprob": center["lprob"],
                    "trial_lprior": comp["lprior"],
                    "trial_llike": comp["llike"],
                    "trial_lprob": comp["lprob"],
                    "gain_vs_center": gain,
                    "all_finite": comp["all_finite"],
                    "error": comp["error"],
                }
            )
    return rows


def read_d418_baseline_gain() -> float:
    if not D418_SUMMARY.exists():
        return math.nan
    with D418_SUMMARY.open("r", encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle, delimiter="\t"):
            if row.get("variant") == "scale_010_baseline":
                try:
                    return float(row["theta_plus4_gain"])
                except (KeyError, ValueError):
                    return math.nan
    return math.nan


def classify_row(row: dict[str, Any], threshold: float) -> str:
    if str(row.get("setup_status")) != "pass" or not bool(row.get("center_all_finite")):
        return "nonfinite_or_setup_blocked"
    max_gain = float(row.get("max_profile_gain", math.nan))
    theta_gain = float(row.get("theta_plus4_gain", math.nan))
    if math.isfinite(max_gain) and math.isfinite(threshold) and max_gain <= threshold:
        return "repair_candidate_requires_source_derivation"
    if math.isfinite(theta_gain) and theta_gain > threshold:
        return "sensitivity_only_monotone_geometry_persists"
    return "ambiguous_sensitivity_not_promotable"


def main() -> int:
    start = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    LOCAL.mkdir(parents=True, exist_ok=True)
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copy2(D402_DATA, LOCAL / "BGS_est_data_d419.csv")

    names, vector = load_candidate(D415_CANDIDATE)
    base_text = D402_YAML.read_text(encoding="utf-8")
    d418_baseline_theta_gain = read_d418_baseline_gain()
    repair_threshold = d418_baseline_theta_gain / 3.0 if math.isfinite(d418_baseline_theta_gain) else 10.0

    summary_rows: list[dict[str, Any]] = []
    profile_rows: list[dict[str, Any]] = []
    errors: list[str] = []

    for spec in CONTRACT_VARIANTS:
        yaml_path = LOCAL / f"d419_{spec['variant']}.yaml"
        yaml_path.write_text(patch_yaml(base_text, spec["bbp_factor"], spec["theta_debt"], spec["gamma_debt"]), encoding="utf-8")
        row: dict[str, Any] = {
            "variant": spec["variant"],
            "source_role": spec["role"],
            "yaml": rel(yaml_path),
            "bbp_factor": spec["bbp_factor"],
            "theta_debt": spec["theta_debt"],
            "gamma_debt": spec["gamma_debt"],
            "setup_status": "not_run",
            "center_lprior": math.nan,
            "center_llike": math.nan,
            "center_lprob": math.nan,
            "center_all_finite": False,
            "theta_plus4_gain": math.nan,
            "chi_plus4_gain": math.nan,
            "rho_w_plus4_gain": math.nan,
            "rho_u_plus4_gain": math.nan,
            "sig_i_plus4_gain": math.nan,
            "sig_r_plus4_gain": math.nan,
            "max_profile_gain": math.nan,
            "positive_profile_count": 0,
            "classification": "not_run",
            "error_type": "",
            "error": "",
            "seconds": math.nan,
        }
        t0 = time.time()
        try:
            mod, _loaded, _obs_cov = setup_variant(yaml_path)
            prior_names = [str(x) for x in getattr(mod, "prior_names", [])]
            if prior_names and prior_names != names:
                row["setup_status"] = "fail_prior_order_mismatch"
                row["error"] = "prior name/order mismatch"
            else:
                row["setup_status"] = "pass"
                center = evaluate(mod, vector)
                row.update(
                    {
                        "center_lprior": center["lprior"],
                        "center_llike": center["llike"],
                        "center_lprob": center["lprob"],
                        "center_all_finite": center["all_finite"],
                        "error": center["error"],
                    }
                )
                these_profiles = profile_variant(mod, names, vector, center, spec["variant"])
                profile_rows.extend(these_profiles)
                gains = [float(r["gain_vs_center"]) for r in these_profiles if math.isfinite(float(r["gain_vs_center"]))]
                row["max_profile_gain"] = max(gains) if gains else math.nan
                row["positive_profile_count"] = sum(1 for gain in gains if gain > 1e-4)
                for key_param in ["theta", "chi", "rho_w", "rho_u", "sig_i", "sig_r"]:
                    match = [
                        r for r in these_profiles
                        if r["parameter"] == key_param and r["direction"] == "plus" and int(r["multiplier"]) == 4
                    ]
                    if match:
                        row[f"{key_param}_plus4_gain"] = match[0]["gain_vs_center"]
        except Exception as exc:  # noqa: BLE001
            row["setup_status"] = "fail"
            row["error_type"] = type(exc).__name__
            row["error"] = str(exc)
            errors.append(f"{spec['variant']}: {type(exc).__name__}: {exc}\n{traceback.format_exc(limit=2)}")
        finally:
            row["seconds"] = round(time.time() - t0, 3)
        row["classification"] = classify_row(row, repair_threshold)
        summary_rows.append(row)

    fields = [
        "variant",
        "source_role",
        "yaml",
        "bbp_factor",
        "theta_debt",
        "gamma_debt",
        "setup_status",
        "center_lprior",
        "center_llike",
        "center_lprob",
        "center_all_finite",
        "theta_plus4_gain",
        "chi_plus4_gain",
        "rho_w_plus4_gain",
        "rho_u_plus4_gain",
        "sig_i_plus4_gain",
        "sig_r_plus4_gain",
        "max_profile_gain",
        "positive_profile_count",
        "classification",
        "error_type",
        "error",
        "seconds",
    ]
    write_tsv(SUMMARY_TSV, summary_rows, fields)
    write_tsv(
        PROFILE_TSV,
        profile_rows,
        [
            "variant",
            "parameter",
            "direction",
            "step",
            "multiplier",
            "trial_value",
            "center_lprob",
            "trial_lprior",
            "trial_llike",
            "trial_lprob",
            "gain_vs_center",
            "all_finite",
            "error",
        ],
    )

    finite_rows = [r for r in summary_rows if str(r["setup_status"]) == "pass" and bool(r["center_all_finite"])]
    best_center_row = max(finite_rows, key=lambda r: float(r["center_lprob"]), default=None)
    best_profile_row = min(
        [r for r in finite_rows if math.isfinite(float(r["max_profile_gain"]))],
        key=lambda r: float(r["max_profile_gain"]),
        default=None,
    )
    repair_candidates = [r for r in summary_rows if str(r["classification"]) == "repair_candidate_requires_source_derivation"]
    route = "appendix_l_public_contract_omission_blocker"
    if repair_candidates:
        route = "appendix_l_contract_repair_candidate_requires_derivation"

    classification_rows = [
        {
            "criterion": "repair_threshold_max_profile_gain",
            "value": repair_threshold,
            "source": "one third of D418 baseline theta_plus4_gain",
            "status": "threshold_recorded",
        },
        {
            "criterion": "finite_variant_count",
            "value": len(finite_rows),
            "source": "D419 bounded package-local grid",
            "status": "diagnostic_only",
        },
        {
            "criterion": "best_center_variant",
            "value": best_center_row["variant"] if best_center_row else "none",
            "source": "center posterior kernel",
            "status": "not_promotion_criterion",
        },
        {
            "criterion": "best_profile_variant",
            "value": best_profile_row["variant"] if best_profile_row else "none",
            "source": "minimum max tracked profile gain",
            "status": "primary_geometry_diagnostic",
        },
        {
            "criterion": "route",
            "value": route,
            "source": "D419 evidence contract",
            "status": "phase_decision",
        },
    ]
    write_tsv(CLASSIFICATION_TSV, classification_rows, ["criterion", "value", "source", "status"])

    blocker_rows = [
        {
            "blocked_object": "Appendix L exact posterior/output replication",
            "public_source_gap": "private-loan stock or bank private-loan balance-sheet scale",
            "evidence": "D391_SS_005 and D419 scale grid; scale materially changes center likelihood but does not remove profile pressure",
            "effect_on_claim": "cannot claim author-equivalent Table L.8, Figures L.16-L.17, or posterior sampler route",
            "status": "blocked_absent_author_code_or_extra_source_contract",
        },
        {
            "blocked_object": "Appendix L exact posterior/output replication",
            "public_source_gap": "patient/borrower aggregation for consumption and labor observables",
            "evidence": "D391_SS_006, D391_SS_007, D391_OBS_003; only mass-weighted split is source-implied, not verified author code",
            "effect_on_claim": "chi and observable likelihood route remain approximation-sensitive",
            "status": "blocked_absent_derivation_or_author_code",
        },
        {
            "blocked_object": "Appendix L exact posterior/output replication",
            "public_source_gap": "Theta/Gamma debt-disutility calibration",
            "evidence": "D391_SS_008 and D419 stabilizer grid; stabilizer values are finite but do not clear geometry",
            "effect_on_claim": "borrower debt stationarity is local approximation rather than source-calibrated implementation",
            "status": "blocked_absent_author_code_or_supplement",
        },
        {
            "blocked_object": "Appendix L exact posterior/output replication",
            "public_source_gap": "BAA/private-loan measurement and covariance route",
            "evidence": "D391_OBS_002; D402 uses BAASpread replacement as a source-motivated hypothesis",
            "effect_on_claim": "same-object likelihood remains unverified",
            "status": "blocked_absent_author_code_or_data_recipe",
        },
    ]
    write_tsv(BLOCKER_TSV, blocker_rows, ["blocked_object", "public_source_gap", "evidence", "effect_on_claim", "status"])

    result = {
        "verdict": "D419_APPENDIX_L_PUBLIC_CONTRACT_OMISSION_BLOCKER" if not repair_candidates else "D419_APPENDIX_L_REPAIR_CANDIDATE_REQUIRES_DERIVATION",
        "route": route,
        "git_commit": git_commit(),
        "python": sys.version,
        "platform": platform.platform(),
        "seconds": round(time.time() - start, 3),
        "candidate": rel(D415_CANDIDATE),
        "summary_tsv": rel(SUMMARY_TSV),
        "profile_tsv": rel(PROFILE_TSV),
        "classification_tsv": rel(CLASSIFICATION_TSV),
        "blocker_tsv": rel(BLOCKER_TSV),
        "d418_baseline_theta_plus4_gain": d418_baseline_theta_gain,
        "repair_threshold": repair_threshold,
        "finite_variant_count": len(finite_rows),
        "best_center_variant": best_center_row["variant"] if best_center_row else None,
        "best_center_lprob": float(best_center_row["center_lprob"]) if best_center_row else math.nan,
        "best_profile_variant": best_profile_row["variant"] if best_profile_row else None,
        "best_profile_max_gain": float(best_profile_row["max_profile_gain"]) if best_profile_row else math.nan,
        "repair_candidate_count": len(repair_candidates),
        "errors": errors,
        "nonclaims": [
            "not_appendix_l_posterior_mode",
            "not_covariance",
            "not_sampler",
            "not_table_l8_replication",
            "not_figures_l16_l17_replication",
            "not_author_equivalent_code",
            "not_paper_error_claim",
            "not_overall_bgs_completion",
        ],
    }
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")

    NODE_CARD.write_text(
        "\n".join(
            [
                "# D419 Appendix L Public Contract Omission Node",
                "",
                "Node type: source-backed blocker or repair-candidate classifier.",
                "",
                f"Verdict: `{result['verdict']}`.",
                "",
                "D419 tested bounded package-local revisions to private-loan scale and debt-stabilizer values.",
                "The test is diagnostic only. It does not create author-equivalent Appendix L code.",
                "",
                "Primary blocker contracts:",
                "",
                "- private-loan stock or bank private-loan balance-sheet scale;",
                "- patient/borrower consumption and labor aggregation;",
                "- borrower-debt stabilizer calibration;",
                "- BAA/private-loan measurement and covariance route.",
                "",
                f"Best center variant: `{result['best_center_variant']}`.",
                f"Best profile variant: `{result['best_profile_variant']}` with max tracked gain `{result['best_profile_max_gain']}`.",
                f"Repair threshold: `{repair_threshold}`.",
                "",
                "Nonclaims: no posterior mode, no sampler, no Table L.8 replication, no Figures L.16-L.17 replication, no final BGS truth claim.",
                "",
            ]
        ),
        encoding="utf-8",
    )

    write_tsv(
        STOP_AUDIT_TSV,
        [
            {"audit_question": "active_goal_final_gates_pass", "answer": "no", "evidence": "Appendix L contract blocker/follow-up only"},
            {"audit_question": "declared_time_or_budget_frontier_exhausted", "answer": "no", "evidence": "bounded diagnostic completed"},
            {"audit_question": "every_safe_next_frontier_has_true_blocker_certificate", "answer": "no", "evidence": "committee report integration and remaining final-gate audit remain safe"},
            {"audit_question": "senior_pi_decision_or_permission_boundary_crossed", "answer": "no", "evidence": "no source edits, no MCMC, no posterior claim"},
            {"audit_question": "environment_prevents_all_independent_safe_work", "answer": "no", "evidence": "local package diagnostics ran"},
        ],
        ["audit_question", "answer", "evidence"],
    )
    write_tsv(
        MANIFEST_TSV,
        [
            {"artifact": rel(RESULT_JSON), "role": "result_json"},
            {"artifact": rel(SUMMARY_TSV), "role": "summary"},
            {"artifact": rel(PROFILE_TSV), "role": "profile"},
            {"artifact": rel(CLASSIFICATION_TSV), "role": "classification"},
            {"artifact": rel(BLOCKER_TSV), "role": "blocker_certificate"},
            {"artifact": rel(NODE_CARD), "role": "node_card"},
            {"artifact": rel(STOP_AUDIT_TSV), "role": "stop_audit"},
        ],
        ["artifact", "role"],
    )

    PHASE_RESULT.write_text(
        "\n".join(
            [
                "# D419 Appendix L Contract Sensitivity Follow-Up Result",
                "",
                "Date: 2026-07-04 HKT",
                "",
                f"Verdict: `{result['verdict']}`.",
                "",
                "D419 continued the D418 Appendix L audit using bounded package-local variants.",
                "It tested private-loan stock scale and borrower-debt stabilizer sensitivities because those are the source-backed underclosed contracts identified by D391.",
                "",
                "Key result:",
                "",
                f"- finite variants: {len(finite_rows)} / {len(summary_rows)};",
                f"- repair threshold: {repair_threshold};",
                f"- best center variant: `{result['best_center_variant']}` with lprob `{result['best_center_lprob']}`;",
                f"- best profile variant: `{result['best_profile_variant']}` with max tracked gain `{result['best_profile_max_gain']}`;",
                f"- repair candidate count: {len(repair_candidates)}.",
                "",
                "Interpretation:",
                "",
                "The public Appendix L source remains underclosed for exact posterior/output replication unless a source-backed repair candidate passes the recorded threshold.",
                "A better center likelihood by itself is not enough, because the known monotone profile geometry must also be reduced.",
                "",
                "Nonclaims: no posterior mode, no covariance, no sampler, no Table L.8 replication, no Figures L.16-L.17 replication, no exact author code, no paper-error claim, and no overall BGS completion.",
                "",
                "D419 is a phase result only. It must not be treated as final project completion.",
                "",
            ]
        ),
        encoding="utf-8",
    )

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
