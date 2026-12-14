#!/usr/bin/env python3
"""D418 bounded Appendix L contract-sensitivity diagnostic.

This is not an optimizer or posterior run. It tests whether source-omitted
Appendix L contracts named in D391 (private-loan scale and borrower-debt
stabilizer) materially change the D415 monotone local geometry.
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

RESULT_JSON = RUN / "d418_appendix_l_contract_sensitivity_result.json"
SENSITIVITY_TSV = RUN / "d418_contract_sensitivity_summary.tsv"
LOCAL_PROFILE_TSV = RUN / "d418_contract_sensitivity_profile.tsv"
ROUTE_TSV = RUN / "d418_route_matrix.tsv"
STOP_AUDIT_TSV = RUN / "d418_stop_audit.tsv"
MANIFEST_TSV = RUN / "d418_artifact_manifest.tsv"

CONTRACT_VARIANTS = [
    {
        "variant": "scale_005",
        "bbp_factor": "0.05",
        "theta_debt": "0.000001",
        "gamma_debt": "1.0",
        "source_role": "private_loan_stock_scale_sensitivity",
    },
    {
        "variant": "scale_010_baseline",
        "bbp_factor": "0.10",
        "theta_debt": "0.000001",
        "gamma_debt": "1.0",
        "source_role": "d402_local_baseline_scale",
    },
    {
        "variant": "scale_020",
        "bbp_factor": "0.20",
        "theta_debt": "0.000001",
        "gamma_debt": "1.0",
        "source_role": "private_loan_stock_scale_sensitivity",
    },
    {
        "variant": "stabilizer_low",
        "bbp_factor": "0.10",
        "theta_debt": "0.0000005",
        "gamma_debt": "0.5",
        "source_role": "debt_stabilizer_sensitivity",
    },
    {
        "variant": "stabilizer_high",
        "bbp_factor": "0.10",
        "theta_debt": "0.000002",
        "gamma_debt": "2.0",
        "source_role": "debt_stabilizer_sensitivity",
    },
]

PROFILE_PARAMS = [
    ("theta", "plus", 0.0005),
    ("chi", "plus", 0.0005),
    ("rho_w", "plus", 0.0005),
    ("rho_u", "plus", 0.0005),
    ("sig_lk", "plus", 0.0001733660309890292),
    ("mean_term_spread", "plus", 0.0005),
    ("LEV", "minus", 0.0005291783915902739),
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


D404 = load_module(D404_SCRIPT, "d418_d404")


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
        f"BBP_Y   : {bbp_factor}*(KB_Y+QB*BB_Y)/QP # D418 private-loan stock-scale sensitivity",
        base_text,
    )
    text = re.sub(
        r"theta_debt\s*:\s*[^\n]+",
        f"theta_debt : {theta_debt} # D418 debt-stabilizer sensitivity",
        text,
    )
    text = re.sub(
        r"gamma_debt\s*:\s*[^\n]+",
        f"gamma_debt : {gamma_debt} # D418 debt-stabilizer sensitivity",
        text,
    )
    return text


def setup_variant(yaml_path: Path):
    return D404.setup_model(yaml_path, LOCAL / "BGS_est_data_d418.csv")


def profile_variant(mod: Any, names: list[str], vector: np.ndarray, center: dict[str, Any], variant: str) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for parameter, direction, step in PROFILE_PARAMS:
        if parameter not in names:
            continue
        idx = names.index(parameter)
        sign = -1.0 if direction == "minus" else 1.0
        gains: list[float] = []
        for mult in [1, 2, 4]:
            trial = vector.copy()
            trial[idx] = float(trial[idx] + sign * step * mult)
            comp = evaluate(mod, trial)
            gain = float(comp["lprob"] - center["lprob"]) if comp["all_finite"] and center["all_finite"] else math.nan
            if math.isfinite(gain):
                gains.append(gain)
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


def main() -> int:
    start = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    LOCAL.mkdir(parents=True, exist_ok=True)
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copy2(D402_DATA, LOCAL / "BGS_est_data_d418.csv")

    names, vector = load_candidate(D415_CANDIDATE)
    base_text = D402_YAML.read_text(encoding="utf-8")
    summary_rows: list[dict[str, Any]] = []
    profile_rows: list[dict[str, Any]] = []
    errors: list[str] = []

    for spec in CONTRACT_VARIANTS:
        yaml_path = LOCAL / f"d418_{spec['variant']}.yaml"
        yaml_path.write_text(patch_yaml(base_text, spec["bbp_factor"], spec["theta_debt"], spec["gamma_debt"]), encoding="utf-8")
        row: dict[str, Any] = {
            "variant": spec["variant"],
            "source_role": spec["source_role"],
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
            "max_profile_gain": math.nan,
            "positive_profile_count": 0,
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
                for key_param in ["theta", "chi", "rho_w"]:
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
            errors.append(f"{spec['variant']}: {type(exc).__name__}: {exc}")
        finally:
            row["seconds"] = round(time.time() - t0, 3)
        summary_rows.append(row)

    write_tsv(
        SENSITIVITY_TSV,
        summary_rows,
        [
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
            "max_profile_gain",
            "positive_profile_count",
            "error_type",
            "error",
            "seconds",
        ],
    )
    write_tsv(
        LOCAL_PROFILE_TSV,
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
    best_center = max((float(r["center_lprob"]) for r in finite_rows), default=math.nan)
    baseline = next((r for r in finite_rows if r["variant"] == "scale_010_baseline"), None)
    baseline_lprob = float(baseline["center_lprob"]) if baseline else math.nan
    best_center_gain_vs_baseline = best_center - baseline_lprob if math.isfinite(best_center) and math.isfinite(baseline_lprob) else math.nan
    best_max_profile = min((float(r["max_profile_gain"]) for r in finite_rows if math.isfinite(float(r["max_profile_gain"]))), default=math.nan)
    route = "contract_sensitivity_does_not_clear_monotone_geometry"
    if math.isfinite(best_max_profile) and best_max_profile < 1.0 and all(int(r["positive_profile_count"]) <= 2 for r in finite_rows):
        route = "contract_sensitivity_candidate_for_followup"

    result = {
        "verdict": "D418_CONTRACT_SENSITIVITY_EXECUTED_WITH_NONCLAIMS",
        "git_commit": git_commit(),
        "python": sys.version,
        "platform": platform.platform(),
        "seconds": round(time.time() - start, 3),
        "candidate": rel(D415_CANDIDATE),
        "summary_tsv": rel(SENSITIVITY_TSV),
        "profile_tsv": rel(LOCAL_PROFILE_TSV),
        "finite_variant_count": len(finite_rows),
        "baseline_lprob": baseline_lprob,
        "best_center_lprob": best_center,
        "best_center_gain_vs_baseline": best_center_gain_vs_baseline,
        "best_minimax_profile_gain": best_max_profile,
        "route": route,
        "errors": errors,
        "nonclaims": [
            "not_appendix_l_posterior_mode",
            "not_covariance",
            "not_sampler",
            "not_table_l8_replication",
            "not_figures_l16_l17_replication",
            "not_author_equivalent_code",
        ],
    }
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")

    write_tsv(
        ROUTE_TSV,
        [
            {
                "route": route,
                "decision": "do_not_promote_to_sampler",
                "reason": "bounded contract sensitivities are explanatory unless they clear local monotone profile pressure",
                "next_frontier": "D419_appendix_l_contract_sensitivity_followup_or_blocker_certificate",
            }
        ],
        ["route", "decision", "reason", "next_frontier"],
    )
    write_tsv(
        STOP_AUDIT_TSV,
        [
            {"audit_question": "active_goal_final_gates_pass", "answer": "no", "evidence": "Appendix L contract sensitivity only"},
            {"audit_question": "declared_time_or_budget_frontier_exhausted", "answer": "no", "evidence": "bounded diagnostic completed"},
            {"audit_question": "every_safe_next_frontier_has_true_blocker_certificate", "answer": "no", "evidence": "D419 followup/blocker certificate remains safe"},
            {"audit_question": "senior_pi_decision_or_permission_boundary_crossed", "answer": "no", "evidence": "no source edit, no MCMC, no posterior claim"},
            {"audit_question": "environment_prevents_all_independent_safe_work", "answer": "no", "evidence": "local package diagnostics ran"},
        ],
        ["audit_question", "answer", "evidence"],
    )
    write_tsv(
        MANIFEST_TSV,
        [
            {"artifact": rel(RESULT_JSON), "role": "result_json"},
            {"artifact": rel(SENSITIVITY_TSV), "role": "summary"},
            {"artifact": rel(LOCAL_PROFILE_TSV), "role": "profile"},
            {"artifact": rel(ROUTE_TSV), "role": "route"},
            {"artifact": rel(STOP_AUDIT_TSV), "role": "stop_audit"},
        ],
        ["artifact", "role"],
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
