#!/usr/bin/env python3
"""D115-B10 active-geometry conditional profiles around the B8 base.

This Lane B diagnostic starts from the B8 active-mode candidate vector
(``phi_y=0``, ``rho_lk=0.95``) and profiles source-backed parameters that B9
identified as persistent mixing offenders. It is a bounded conditional
profile, not an optimizer, posterior run, or final parameter default.
"""

from __future__ import annotations

import csv
import importlib.util
import json
import math
import os
import platform
import subprocess
import sys
import time
import traceback
from pathlib import Path
from typing import Any

import numpy as np


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
LOCAL = PKG / "local_inputs"
NODE_CARDS = PKG / "node_cards"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

D91 = FOUNDATION / "bgs_d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol_2026_06_26"
D91_RUNNER = D91 / "run/d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol.py"
B5_YAML = LOCAL / "bgs_rnk_exo_l68a_d75d_d115_b5_sw_prior_center_coupling.yaml"
B5_DATA = LOCAL / "BGS_est_data_d115_lane_b5.csv"
B5_MODE = LOCAL / "d115_lane_b5_d75d_mode.mat"
B8_RESULT = RUN / "d115_lane_b8_joint_active_update_dime_diagnostic_result.json"
B8_OVERRIDE = RUN / "d115_lane_b8_active_mode_override_manifest.json"
B9_RESULT = RUN / "d115_lane_b9_b8_rhat_localization_result.json"

RESULT_JSON = RUN / "d115_lane_b10_b8_active_geometry_profiles_result.json"
PROFILE_TSV = RUN / "d115_lane_b10_active_geometry_profile.tsv"
SUMMARY_TSV = RUN / "d115_lane_b10_active_geometry_summary.tsv"
SETUP_TSV = RUN / "d115_lane_b10_active_geometry_setup.tsv"
NODE_CARD = NODE_CARDS / "d115_node_b10_b8_active_geometry_profiles.md"

EXPECTED_NDIM = 45
UPDATE_GATE = 1.0

ACTIVE_SPECS: dict[str, dict[str, Any]] = {
    "phiss": {
        "family": "investment_adjustment_cost_and_capital_accumulation",
        "source": 6.0,
        "prior_center": 4.0,
        "values": [2.0, 4.0, 6.0, 8.0, 10.0, 12.0],
        "source_anchor": "BGS YAML L23, L45, L89, L104, L251, L320",
    },
    "i_p": {
        "family": "price_indexation_nkpc",
        "source": 0.4,
        "prior_center": 0.5,
        "values": [0.05, 0.1, 0.3, 0.4, 0.5, 0.7, 0.9],
        "source_anchor": "BGS YAML L41, L256, L321",
    },
    "rho_r": {
        "family": "monetary_policy_shock_persistence",
        "source": 0.5,
        "prior_center": 0.5,
        "values": [0.1, 0.3, 0.5, 0.7, 0.9, 0.98],
        "source_anchor": "BGS YAML L127, L270, L335",
    },
    "mu_p": {
        "family": "price_markup_moving_average",
        "source": 0.01,
        "prior_center": 0.5,
        "values": [0.001, 0.01, 0.05, 0.1, 0.3, 0.5, 0.8, 0.99],
        "source_anchor": "BGS YAML L125, L281, L349",
    },
    "theta": {
        "family": "banker_survival_and_old_bank_net_worth",
        "source": 0.95,
        "prior_center": 0.95,
        "values": [0.5, 0.7, 0.8, 0.8287471166222823, 0.9, 0.95, 0.98, 0.995],
        "source_anchor": "BGS YAML L64-L66, L193, L197, L227, L369",
    },
    "rho": {
        "family": "interest_rate_smoothing_taylor_rule",
        "source": 0.8,
        "prior_center": 0.75,
        "values": [0.3, 0.5, 0.75, 0.8, 0.9, 0.98],
        "source_anchor": "BGS YAML L139, L265, L333",
    },
    "kap_tau": {
        "family": "fiscal_debt_feedback",
        "source": 0.1,
        "prior_center": 0.3,
        "values": [0.01, 0.05, 0.1, 0.2, 0.3, 0.5, 0.8],
        "source_anchor": "BGS YAML L72, L226, L366",
    },
    "psi": {
        "family": "capital_utilization_elasticity",
        "source": 0.8,
        "prior_center": 0.5,
        "values": [0.1, 0.3, 0.5, 0.7, 0.8, 0.9, 0.98],
        "source_anchor": "BGS YAML L17, L83, L257, L327",
    },
    "rho_u": {
        "family": "risk_premium_shock_persistence",
        "source": 0.8,
        "prior_center": 0.5,
        "values": [0.1, 0.3, 0.5, 0.7, 0.8, 0.9, 0.98],
        "source_anchor": "BGS YAML L129, L267, L341",
    },
    "rho_cbl": {
        "family": "central_bank_liquidity_shock_persistence",
        "source": 0.5,
        "prior_center": 0.5,
        "values": [0.05, 0.1, 0.3, 0.5, 0.7, 0.9, 0.98],
        "source_anchor": "BGS YAML L133, L204, L274, L344",
    },
    "phi_dy": {
        "family": "taylor_rule_output_growth_response",
        "source": 0.125,
        "prior_center": 0.125,
        "values": [-0.05, 0.0, 0.05, 0.125, 0.2, 0.3],
        "source_anchor": "BGS YAML L139, L260, L331",
    },
    "phi_pi": {
        "family": "taylor_rule_inflation_response",
        "source": 1.7,
        "prior_center": 1.5,
        "values": [1.0, 1.25, 1.5, 1.7, 2.0, 2.5],
        "source_anchor": "BGS YAML L139, L258, L329",
    },
    "zeta_p": {
        "family": "price_stickiness",
        "source": 0.7,
        "prior_center": 0.5,
        "values": [0.1, 0.3, 0.5, 0.7, 0.9, 0.98],
        "source_anchor": "BGS YAML L184, L254, L324",
    },
    "LEV": {
        "family": "bank_leverage_steady_state",
        "source": 2.0,
        "prior_center": 3.0,
        "values": [1.2, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 5.0],
        "source_anchor": "BGS YAML L114, L191-L192, L235, L368",
    },
    "rootb1": {
        "family": "qe_bond_ar_root_1",
        "source": 0.95,
        "prior_center": 0.5,
        "values": [0.1, 0.3, 0.5, 0.7, 0.9, 0.95, 0.98],
        "source_anchor": "BGS YAML L140, L215, L217, L275, L345",
    },
    "rootb2": {
        "family": "qe_bond_ar_root_2",
        "source": 0.55,
        "prior_center": 0.5,
        "values": [0.1, 0.3, 0.5, 0.55, 0.7, 0.9],
        "source_anchor": "BGS YAML L140, L215, L217, L276, L346",
    },
    "rootk1": {
        "family": "qe_capital_ar_root_1",
        "source": 0.95,
        "prior_center": 0.5,
        "values": [0.1, 0.3, 0.5, 0.7, 0.9, 0.95, 0.98],
        "source_anchor": "BGS YAML L141, L216, L218, L277, L347",
    },
    "rootk2": {
        "family": "qe_capital_ar_root_2",
        "source": 0.55,
        "prior_center": 0.5,
        "values": [0.1, 0.3, 0.5, 0.55, 0.7, 0.9],
        "source_anchor": "BGS YAML L141, L216, L218, L278, L348",
    },
    "mean_l": {
        "family": "labor_observation_level",
        "source": 0.0,
        "prior_center": 0.0,
        "values": [-1.5, -1.0, -0.75, -0.5, 0.0, 0.5, 1.0],
        "source_anchor": "BGS YAML L150, L239, L376; D112 labor measurement ambiguity",
    },
}


def rel(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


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


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load {name} from {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def fail_result(result: dict[str, Any], step: str, exc: BaseException) -> None:
    result[f"{step}_status"] = "ERROR"
    result[f"{step}_error_type"] = type(exc).__name__
    result[f"{step}_error"] = str(exc)
    result[f"{step}_traceback_tail"] = traceback.format_exc().splitlines()[-50:]


def unique_values(values: list[float]) -> list[float]:
    out: list[float] = []
    for value in values:
        fvalue = float(value)
        if not any(abs(fvalue - old) <= 1e-10 for old in out):
            out.append(fvalue)
    return out


def setup_model(d91):
    d91.LOCAL_YAML = B5_YAML
    d91.LOCAL_DATA = B5_DATA
    d91.LOCAL_MODE = B5_MODE
    from pydsge import DSGE

    mod, loaded = d91.setup_model(DSGE)
    names = d91.prior_names(mod)
    raw_mode, projection_rows, projection_complete, projection_missing = d91.mode_projection(mod, names)
    if int(getattr(mod, "ndim")) != EXPECTED_NDIM or len(names) != EXPECTED_NDIM:
        raise RuntimeError(f"dimension gate failed: ndim={getattr(mod, 'ndim')} priors={len(names)}")
    if not projection_complete:
        raise RuntimeError(f"mode projection missing {projection_missing}")
    return mod, loaded, names, raw_mode


def apply_b8_overrides(raw_mode: np.ndarray, names: list[str], manifest: dict[str, Any]) -> tuple[np.ndarray, dict[str, Any]]:
    vector = np.array(raw_mode, dtype=float, copy=True)
    applied: dict[str, Any] = {}
    missing: list[str] = []
    for name, entry in manifest.get("overrides", {}).items():
        if name not in names:
            missing.append(name)
            continue
        idx = names.index(name)
        old_value = float(vector[idx])
        new_value = float(entry["new_value"])
        vector[idx] = new_value
        applied[name] = {"index": idx, "old_value": old_value, "new_value": new_value}
    return vector, {"applied": applied, "missing": missing}


def profile_parameter(mod, names: list[str], base_raw: np.ndarray, parameter: str, meta: dict[str, Any], base_lprob: float) -> list[dict[str, Any]]:
    if parameter not in names:
        return [{
            "parameter": parameter,
            "family": meta["family"],
            "value": math.nan,
            "value_role": "missing_active_parameter",
            "status": "ERROR:missing_active_parameter",
            "pydsge_lprob": math.nan,
            "pydsge_lprior": math.nan,
            "pydsge_llike": math.nan,
            "delta_vs_b8_base": math.nan,
            "source_anchor": meta["source_anchor"],
            "error": f"{parameter} not in pydsge prior names",
        }]

    idx = names.index(parameter)
    current = float(base_raw[idx])
    values = unique_values([current, float(meta["source"]), float(meta["prior_center"])] + [float(v) for v in meta["values"]])
    rows: list[dict[str, Any]] = []
    for value in values:
        vector = np.array(base_raw, dtype=float, copy=True)
        vector[idx] = float(value)
        roles: list[str] = []
        if abs(value - current) <= 1e-10:
            roles.append("b8_base_value")
        if abs(value - float(meta["source"])) <= 1e-10:
            roles.append("source_calibration")
        if abs(value - float(meta["prior_center"])) <= 1e-10:
            roles.append("prior_center")
        if not roles:
            roles.append("profile_grid")
        try:
            lprob = float(mod.lprob(vector, linear=True, verbose=False, lprob_seed="set"))
            try:
                lprior = float(mod.lprior(vector))
            except Exception:
                lprior = math.nan
            status = "OK"
            error = ""
        except Exception as exc:  # noqa: BLE001
            lprob = math.nan
            lprior = math.nan
            status = f"ERROR:{type(exc).__name__}"
            error = str(exc)
        rows.append({
            "parameter": parameter,
            "family": meta["family"],
            "value": value,
            "value_role": ",".join(roles),
            "status": status,
            "pydsge_lprob": lprob,
            "pydsge_lprior": lprior,
            "pydsge_llike": lprob - lprior if math.isfinite(lprob) and math.isfinite(lprior) else math.nan,
            "delta_vs_b8_base": lprob - base_lprob if math.isfinite(lprob) and math.isfinite(base_lprob) else math.nan,
            "source_anchor": meta["source_anchor"],
            "error": error,
        })
    return rows


def closest_row(rows: list[dict[str, Any]], target: float) -> dict[str, Any] | None:
    ok = [row for row in rows if row["status"] == "OK" and math.isfinite(float(row["pydsge_lprob"]))]
    if not ok:
        return None
    return min(ok, key=lambda row: abs(float(row["value"]) - float(target)))


def summarize(parameter: str, meta: dict[str, Any], rows: list[dict[str, Any]]) -> dict[str, Any]:
    ok = [row for row in rows if row["status"] == "OK" and math.isfinite(float(row["pydsge_lprob"]))]
    if not ok:
        return {
            "parameter": parameter,
            "family": meta["family"],
            "finite_count": 0,
            "total_count": len(rows),
            "best_value": "NA",
            "best_lprob": "NA",
            "b8_base_lprob": "NA",
            "source_lprob": "NA",
            "prior_center_lprob": "NA",
            "best_minus_b8_base": "NA",
            "best_minus_source": "NA",
            "best_minus_prior_center": "NA",
            "disposition": "runtime_blocked",
            "source_anchor": meta["source_anchor"],
        }
    best = max(ok, key=lambda row: float(row["pydsge_lprob"]))
    base = next((row for row in ok if "b8_base_value" in row["value_role"]), None)
    source = closest_row(ok, float(meta["source"]))
    prior = closest_row(ok, float(meta["prior_center"]))
    if base is None:
        base = ok[0]
    if source is None:
        source = ok[0]
    if prior is None:
        prior = ok[0]
    values = [float(row["value"]) for row in rows if math.isfinite(float(row["value"]))]
    at_boundary = float(best["value"]) in {min(values), max(values)}
    close_to_base = abs(float(best["pydsge_lprob"]) - float(base["pydsge_lprob"])) <= UPDATE_GATE
    source_supported = abs(float(best["pydsge_lprob"]) - float(source["pydsge_lprob"])) <= UPDATE_GATE
    if close_to_base:
        disposition = "b8_base_supported_or_nearly_supported"
    elif source_supported:
        disposition = "source_value_supported_or_nearly_supported"
    elif at_boundary:
        disposition = "boundary_prone_profile"
    else:
        disposition = "profile_wants_candidate_update_or_refit"
    return {
        "parameter": parameter,
        "family": meta["family"],
        "finite_count": len(ok),
        "total_count": len(rows),
        "best_value": float(best["value"]),
        "best_lprob": float(best["pydsge_lprob"]),
        "b8_base_lprob": float(base["pydsge_lprob"]),
        "source_lprob": float(source["pydsge_lprob"]),
        "prior_center_lprob": float(prior["pydsge_lprob"]),
        "best_minus_b8_base": float(best["pydsge_lprob"]) - float(base["pydsge_lprob"]),
        "best_minus_source": float(best["pydsge_lprob"]) - float(source["pydsge_lprob"]),
        "best_minus_prior_center": float(best["pydsge_lprob"]) - float(prior["pydsge_lprob"]),
        "disposition": disposition,
        "source_anchor": meta["source_anchor"],
    }


def main() -> None:
    started = time.time()
    for path in (RUN, NODE_CARDS):
        path.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D115-B10",
        "lane": "Lane B active lamb_cbl / full-54 repair",
        "objective": "source-backed active-geometry profiles around the B8 active-mode base",
        "git_commit": subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False).stdout.strip(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "update_gate_log_kernel": UPDATE_GATE,
        "non_claims": [
            "conditional_profiles_only",
            "b8_active_mode_base_only",
            "no_new_mcmc_runtime",
            "not_an_optimizer",
            "no_posterior_validity",
            "no_final_parameter_default",
            "no_active_lamb_cbl_repair",
            "no_full_54_restoration",
            "no_shock_extraction",
            "no_counterfactual",
            "no_final_bgs_truth",
        ],
    }
    try:
        missing = [str(path) for path in (D91_RUNNER, B5_YAML, B5_DATA, B5_MODE, B8_RESULT, B8_OVERRIDE, B9_RESULT) if not path.exists()]
        if missing:
            result["verdict"] = "D115_B10_BLOCKED_MISSING_INPUTS"
            result["missing"] = missing
            return
        b8 = json.loads(B8_RESULT.read_text(encoding="utf-8"))
        b9 = json.loads(B9_RESULT.read_text(encoding="utf-8"))
        manifest = json.loads(B8_OVERRIDE.read_text(encoding="utf-8"))
        result["b8_verdict"] = b8.get("verdict")
        result["b9_verdict"] = b9.get("verdict")

        d91 = load_module(D91_RUNNER, "d115_b10_d91_runner")
        d91.COMPAT_PATH = RUN / "d115_lane_b10_compatibility.tsv"
        d91.COMPAT_ROWS = []
        d91.install_numba_cache_shim()
        d91.install_compat_shims()
        d91.install_pydsge_symbol_shim()
        mod, loaded, names, raw_mode = setup_model(d91)
        base_raw, applied_override = apply_b8_overrides(raw_mode, names, manifest)
        if applied_override["missing"]:
            result["verdict"] = "D115_B10_BLOCKED_B8_OVERRIDE_MISSING_NAMES"
            result["override_application"] = applied_override
            return

        base_lprob = float(mod.lprob(base_raw, linear=True, verbose=False, lprob_seed="set"))
        try:
            base_lprior = float(mod.lprior(base_raw))
        except Exception:
            base_lprior = math.nan
        setup_row = {
            "yaml": rel(B5_YAML),
            "loaded_rows": int(getattr(loaded, "shape", [0])[0]) if getattr(loaded, "shape", None) else 0,
            "ndim": int(getattr(mod, "ndim")),
            "n_priors": len(names),
            "b8_base_lprob": base_lprob,
            "b8_result_candidate_lprob": b8.get("profile_decision", {}).get("joint_lprob", "NA"),
            "b8_base_lprior": base_lprior,
            "b8_base_llike": base_lprob - base_lprior if math.isfinite(base_lprior) else math.nan,
            "override_json": rel(B8_OVERRIDE),
            "applied_overrides": json.dumps(applied_override, sort_keys=True),
            "prior_names": ",".join(names),
        }
        write_tsv(SETUP_TSV, [setup_row], list(setup_row.keys()))
        result["setup"] = setup_row

        profile_rows: list[dict[str, Any]] = []
        summary_rows: list[dict[str, Any]] = []
        for parameter, meta in ACTIVE_SPECS.items():
            rows = profile_parameter(mod, names, base_raw, parameter, meta, base_lprob)
            profile_rows.extend(rows)
            summary_rows.append(summarize(parameter, meta, rows))

        profile_fields = ["parameter", "family", "value", "value_role", "status", "pydsge_lprob", "pydsge_lprior", "pydsge_llike", "delta_vs_b8_base", "source_anchor", "error"]
        summary_fields = ["parameter", "family", "finite_count", "total_count", "best_value", "best_lprob", "b8_base_lprob", "source_lprob", "prior_center_lprob", "best_minus_b8_base", "best_minus_source", "best_minus_prior_center", "disposition", "source_anchor"]
        write_tsv(PROFILE_TSV, profile_rows, profile_fields)
        write_tsv(SUMMARY_TSV, summary_rows, summary_fields)

        dispositions: dict[str, int] = {}
        nominations: list[dict[str, Any]] = []
        for row in summary_rows:
            disposition = str(row["disposition"])
            dispositions[disposition] = dispositions.get(disposition, 0) + 1
            if disposition in {"profile_wants_candidate_update_or_refit", "boundary_prone_profile"}:
                nominations.append(row)
        result["profile"] = {
            "profile_tsv": rel(PROFILE_TSV),
            "summary_tsv": rel(SUMMARY_TSV),
            "profile_rows": len(profile_rows),
            "summary_rows": len(summary_rows),
            "dispositions": dispositions,
        }
        result["summary_rows"] = summary_rows
        result["nominated_rows"] = nominations
        if dispositions.get("runtime_blocked"):
            result["verdict"] = "D115_B10_ACTIVE_GEOMETRY_PROFILE_PARTLY_RUNTIME_BLOCKED"
            result["next_frontier"] = "LANE_B_EXPAND_NOW_B10_RUNTIME_REPAIR"
        elif nominations:
            result["verdict"] = "D115_B10_ACTIVE_GEOMETRY_NOMINATES_NEXT_CANDIDATE_UPDATE"
            result["next_frontier"] = "D115_B11_JOINT_ACTIVE_GEOMETRY_UPDATE_DIAGNOSTIC"
        else:
            result["verdict"] = "D115_B10_ACTIVE_GEOMETRY_NO_SCALAR_PROFILE_FIX_FOUND"
            result["next_frontier"] = "D115_METHOD_GEOMETRY_OR_PHASE_CLOSE_WITH_BLOCKERS"

        top = sorted(nominations, key=lambda row: float(row.get("best_minus_b8_base", 0.0)), reverse=True)
        NODE_CARD.write_text(
            "# D115 Node B10: B8 Active-Geometry Profiles\n\n"
            f"Verdict: `{result['verdict']}`.\n\n"
            f"B8 base log probability: `{base_lprob}`.\n\n"
            f"Disposition counts: `{json.dumps(dispositions, sort_keys=True)}`.\n\n"
            f"Top nominations: `{', '.join(str(row['parameter']) for row in top[:8])}`.\n\n"
            "This is a conditional source-backed profile around the B8 active-mode "
            "base. It does not certify posterior validity, optimized parameters, "
            "or a final BGS model.\n",
            encoding="utf-8",
        )
    except Exception as exc:  # noqa: BLE001
        fail_result(result, "d115_b10", exc)
        result["verdict"] = "D115_B10_RUNTIME_BLOCKED_WITH_EXACT_REASON"
        result["next_frontier"] = "LANE_B_EXPAND_NOW_B10_REPAIR"
    finally:
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
