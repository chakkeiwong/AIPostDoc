#!/usr/bin/env python3
"""D115-B7 active-block conditional profiles under the B4/B5 shock update."""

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
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
LOCAL = PKG / "local_inputs"
NODE_CARDS = PKG / "node_cards"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

D91 = FOUNDATION / "bgs_d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol_2026_06_26"
D91_RUNNER = D91 / "run/d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol.py"
B5_RESULT = RUN / "d115_lane_b_shock_updated_candidate_dime_diagnostic_result.json"
B6A_RESULT = RUN / "d115_lane_b6a_shock_updated_rhat_localization_result.json"
B6B_RESULT = RUN / "d115_lane_b6b_shock_updated_lamb_cbl_profile_result.json"
B5_YAML = LOCAL / "bgs_rnk_exo_l68a_d75d_d115_b5_sw_prior_center_coupling.yaml"
B5_DATA = LOCAL / "BGS_est_data_d115_lane_b5.csv"
B5_MODE = LOCAL / "d115_lane_b5_d75d_mode.mat"

RESULT_JSON = RUN / "d115_lane_b7_shock_updated_active_block_profiles_result.json"
PROFILE_TSV = RUN / "d115_lane_b7_active_block_profile.tsv"
SUMMARY_TSV = RUN / "d115_lane_b7_active_block_summary.tsv"
SETUP_TSV = RUN / "d115_lane_b7_active_block_setup.tsv"
NODE_CARD = NODE_CARDS / "d115_node_b7_shock_updated_active_block_profiles.md"

EXPECTED_NDIM = 45

ACTIVE_SPECS: dict[str, dict[str, Any]] = {
    "pac": {
        "family": "household_portfolio_adjustment_cost",
        "source": 1.0,
        "prior_center": 2.0,
        "values": [0.001, 0.01, 0.05, 0.1, 0.1588501711669361, 0.5, 1.0, 2.0, 4.0, 8.0],
        "source_anchor": "BGS YAML L34-L35, L244, L367",
    },
    "LEV": {
        "family": "bank_leverage_steady_state",
        "source": 2.0,
        "prior_center": 3.0,
        "values": [1.2, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 5.0],
        "source_anchor": "BGS YAML L114, L235, L368",
    },
    "theta": {
        "family": "banker_survival_old_bank_net_worth",
        "source": 0.95,
        "prior_center": 0.95,
        "values": [0.5, 0.7, 0.8287471166222823, 0.9, 0.95, 0.98, 0.995],
        "source_anchor": "BGS YAML L64-L66, L193, L197, L227, L369",
    },
    "phi_y": {
        "family": "taylor_rule_output_gap_response",
        "source": 0.125,
        "prior_center": 0.125,
        "values": [-0.05, 0.0, 0.01149988253771892, 0.03284, 0.125, 0.2, 0.3],
        "source_anchor": "BGS YAML L139, L259, L330",
    },
    "rho_lk": {
        "family": "liquidity_premium_shock_persistence",
        "source": 0.9,
        "prior_center": 0.5,
        "values": [0.1, 0.5, 0.7, 0.9, 0.95, 0.9706378680002143, 0.99],
        "source_anchor": "BGS YAML L130, L273, L342",
    },
    "rho_p": {
        "family": "price_markup_shock_persistence",
        "source": 0.7,
        "prior_center": 0.5,
        "values": [0.1, 0.5, 0.7, 0.9, 0.9653048753867464, 0.99],
        "source_anchor": "BGS YAML L125, L271, L339",
    },
    "zeta_p": {
        "family": "price_stickiness",
        "source": 0.7,
        "prior_center": 0.5,
        "values": [0.1, 0.3, 0.5, 0.7, 0.9, 0.98],
        "source_anchor": "BGS YAML price Phillips block and zeta_p prior",
    },
    "i_w": {
        "family": "wage_indexation",
        "source": 0.5,
        "prior_center": 0.5,
        "values": [0.05, 0.1, 0.3, 0.5, 0.6540684471344028, 0.8, 0.95],
        "source_anchor": "BGS YAML wage block and i_w prior",
    },
    "mu_w": {
        "family": "wage_markup_ma_component",
        "source": 0.01,
        "prior_center": 0.5,
        "values": [0.001, 0.01, 0.1, 0.3, 0.5, 0.7608358104212718, 0.9, 0.99],
        "source_anchor": "BGS YAML L126, L280, L350",
    },
    "mean_l": {
        "family": "labor_measurement_level",
        "source": 0.0,
        "prior_center": 0.0,
        "values": [-1.5, -1.0, -0.7087637420186682, -0.5, 0.0, 0.5, 1.0, 3.0],
        "source_anchor": "D112 labor measurement ambiguity and BGS prior row",
    },
}

REMOVED_SPECS: dict[str, dict[str, Any]] = {
    "mean_term_spread": {
        "family": "long_bond_spread_steady_state",
        "source": 0.1975,
        "prior_center": 0.5,
        "values": [0.001, 0.05, 0.1, 0.1975, 0.5, 0.9464064583282948, 1.0, 2.0],
        "source_anchor": "BGS YAML L170, L237, L372; D59 robust spread interaction",
    }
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


def numeric_text(value: float) -> str:
    out = f"{value:.12f}".rstrip("0").rstrip(".")
    if out in {"", "-0"}:
        out = "0"
    if "." not in out and "e" not in out.lower():
        out = f"{out}.0"
    return out


def safe_value(value: float) -> str:
    return numeric_text(value).replace("-", "m").replace(".", "p")


def patch_yaml_parameter(base_yaml: Path, parameter: str, value: float) -> Path:
    text = base_yaml.read_text(encoding="utf-8")
    value_text = numeric_text(value)
    pattern = rf"(?m)^(\s*{re.escape(parameter)}\s*:\s*)([-+0-9.eE]+)(\s*(?:#.*)?)$"
    text, n = re.subn(pattern, rf"\g<1>{value_text}\g<3>", text, count=1)
    if n != 1:
        raise RuntimeError(f"could not patch calibrated {parameter} parameter in YAML")
    out = LOCAL / f"bgs_rnk_exo_l68a_d75d_d115_b7_{parameter}_{safe_value(value)}.yaml"
    out.write_text(text, encoding="utf-8")
    return out


def unique_values(values: list[float]) -> list[float]:
    out: list[float] = []
    for value in values:
        if not any(abs(float(value) - old) <= 1e-10 for old in out):
            out.append(float(value))
    return out


def setup_model(d91, yaml_path: Path):
    d91.LOCAL_YAML = yaml_path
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


def active_profile_rows(mod, names: list[str], raw_mode: np.ndarray, parameter: str, meta: dict[str, Any]) -> list[dict[str, Any]]:
    if parameter not in names:
        return [{
            "profile_type": "active_raw_vector",
            "parameter": parameter,
            "family": meta["family"],
            "value": math.nan,
            "value_role": "missing_active_parameter",
            "status": "ERROR:missing_active_parameter",
            "pydsge_lprob": math.nan,
            "pydsge_lprior": math.nan,
            "pydsge_llike": math.nan,
            "delta_vs_current": math.nan,
            "source_anchor": meta["source_anchor"],
            "error": f"{parameter} not in pydsge prior names",
        }]
    idx = names.index(parameter)
    current = float(raw_mode[idx])
    current_lprob = float(mod.lprob(raw_mode, linear=True, verbose=False, lprob_seed="set"))
    values = unique_values([current, float(meta["source"]), float(meta["prior_center"])] + [float(v) for v in meta["values"]])
    rows: list[dict[str, Any]] = []
    for value in values:
        vector = np.array(raw_mode, dtype=float, copy=True)
        vector[idx] = float(value)
        roles = []
        if abs(value - current) <= 1e-10:
            roles.append("current_projected_mode")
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
            "profile_type": "active_raw_vector",
            "parameter": parameter,
            "family": meta["family"],
            "value": value,
            "value_role": ",".join(roles),
            "status": status,
            "pydsge_lprob": lprob,
            "pydsge_lprior": lprior,
            "pydsge_llike": lprob - lprior if math.isfinite(lprob) and math.isfinite(lprior) else math.nan,
            "delta_vs_current": lprob - current_lprob if math.isfinite(lprob) and math.isfinite(current_lprob) else math.nan,
            "source_anchor": meta["source_anchor"],
            "error": error,
        })
    return rows


def removed_profile_rows(d91, base_yaml: Path, parameter: str, meta: dict[str, Any], current_lprob: float) -> list[dict[str, Any]]:
    values = unique_values([float(meta["source"]), float(meta["prior_center"])] + [float(v) for v in meta["values"]])
    rows: list[dict[str, Any]] = []
    for value in values:
        yaml_path = patch_yaml_parameter(base_yaml, parameter, value)
        roles = []
        if abs(value - float(meta["source"])) <= 1e-10:
            roles.append("source_calibration")
        if abs(value - float(meta["prior_center"])) <= 1e-10:
            roles.append("prior_center")
        if not roles:
            roles.append("profile_grid")
        try:
            mod, loaded, names, raw_mode = setup_model(d91, yaml_path)
            lprob = float(mod.lprob(raw_mode, linear=True, verbose=False, lprob_seed="set"))
            try:
                lprior = float(mod.lprior(raw_mode))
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
            "profile_type": "removed_yaml_calibration",
            "parameter": parameter,
            "family": meta["family"],
            "value": value,
            "value_role": ",".join(roles),
            "status": status,
            "pydsge_lprob": lprob,
            "pydsge_lprior": lprior,
            "pydsge_llike": lprob - lprior if math.isfinite(lprob) and math.isfinite(lprior) else math.nan,
            "delta_vs_current": lprob - current_lprob if math.isfinite(lprob) and math.isfinite(current_lprob) else math.nan,
            "source_anchor": meta["source_anchor"],
            "error": error,
        })
    return rows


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
            "current_lprob": "NA",
            "source_lprob": "NA",
            "prior_center_lprob": "NA",
            "best_minus_current": "NA",
            "best_minus_source": "NA",
            "best_minus_prior_center": "NA",
            "disposition": "runtime_blocked",
            "source_anchor": meta["source_anchor"],
        }
    best = max(ok, key=lambda row: float(row["pydsge_lprob"]))
    current = next((row for row in ok if "current_projected_mode" in row["value_role"]), None)
    if current is None:
        current = min(ok, key=lambda row: abs(float(row["value"]) - float(meta["source"])))
    source = min(ok, key=lambda row: abs(float(row["value"]) - float(meta["source"])))
    prior = min(ok, key=lambda row: abs(float(row["value"]) - float(meta["prior_center"])))
    values = [float(row["value"]) for row in rows if math.isfinite(float(row["value"]))]
    at_boundary = float(best["value"]) in {min(values), max(values)}
    close_to_current = abs(float(best["pydsge_lprob"]) - float(current["pydsge_lprob"])) <= 1.0
    source_supported = abs(float(best["pydsge_lprob"]) - float(source["pydsge_lprob"])) <= 1.0
    if close_to_current:
        disposition = "current_mode_supported_or_nearly_supported"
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
        "current_lprob": float(current["pydsge_lprob"]),
        "source_lprob": float(source["pydsge_lprob"]),
        "prior_center_lprob": float(prior["pydsge_lprob"]),
        "best_minus_current": float(best["pydsge_lprob"]) - float(current["pydsge_lprob"]),
        "best_minus_source": float(best["pydsge_lprob"]) - float(source["pydsge_lprob"]),
        "best_minus_prior_center": float(best["pydsge_lprob"]) - float(prior["pydsge_lprob"]),
        "disposition": disposition,
        "source_anchor": meta["source_anchor"],
    }


def main() -> None:
    started = time.time()
    for path in (RUN, LOCAL, NODE_CARDS):
        path.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D115-B7",
        "lane": "Lane B active lamb_cbl / full-54 repair",
        "objective": "active-block conditional profiles under the B4/B5 shock-updated candidate",
        "git_commit": subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False).stdout.strip(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "non_claims": [
            "conditional_profiles_only",
            "shock_updated_restricted_candidate_only",
            "no_active_lamb_cbl_repair",
            "no_full_54_restoration",
            "no_posterior_validity",
            "no_final_parameter_default",
            "no_shock_extraction",
            "no_counterfactual",
            "no_final_bgs_truth",
        ],
    }
    try:
        missing = [str(path) for path in (D91_RUNNER, B5_RESULT, B6A_RESULT, B6B_RESULT, B5_YAML, B5_DATA, B5_MODE) if not path.exists()]
        if missing:
            result["verdict"] = "D115_B7_BLOCKED_MISSING_INPUTS"
            result["missing"] = missing
            return
        result["b5_verdict"] = json.loads(B5_RESULT.read_text(encoding="utf-8")).get("verdict")
        result["b6a_verdict"] = json.loads(B6A_RESULT.read_text(encoding="utf-8")).get("verdict")
        result["b6b_verdict"] = json.loads(B6B_RESULT.read_text(encoding="utf-8")).get("verdict")

        d91 = load_module(D91_RUNNER, "d115_b7_d91_runner")
        d91.COMPAT_PATH = RUN / "d115_lane_b7_compatibility.tsv"
        d91.COMPAT_ROWS = []
        d91.install_numba_cache_shim()
        d91.install_compat_shims()
        d91.install_pydsge_symbol_shim()
        mod, loaded, names, raw_mode = setup_model(d91, B5_YAML)
        current_lprob = float(mod.lprob(raw_mode, linear=True, verbose=False, lprob_seed="set"))
        setup_row = {
            "yaml": rel(B5_YAML),
            "loaded_rows": int(getattr(loaded, "shape", [0])[0]) if getattr(loaded, "shape", None) else 0,
            "ndim": int(getattr(mod, "ndim")),
            "n_priors": len(names),
            "current_lprob": current_lprob,
            "prior_names": ",".join(names),
        }
        write_tsv(SETUP_TSV, [setup_row], list(setup_row.keys()))
        result["setup"] = setup_row

        profile_rows: list[dict[str, Any]] = []
        summary_rows: list[dict[str, Any]] = []
        for parameter, meta in ACTIVE_SPECS.items():
            rows = active_profile_rows(mod, names, raw_mode, parameter, meta)
            profile_rows.extend(rows)
            summary_rows.append(summarize(parameter, meta, rows))
        for parameter, meta in REMOVED_SPECS.items():
            rows = removed_profile_rows(d91, B5_YAML, parameter, meta, current_lprob)
            profile_rows.extend(rows)
            summary_rows.append(summarize(parameter, meta, rows))

        profile_fields = ["profile_type", "parameter", "family", "value", "value_role", "status", "pydsge_lprob", "pydsge_lprior", "pydsge_llike", "delta_vs_current", "source_anchor", "error"]
        summary_fields = ["parameter", "family", "finite_count", "total_count", "best_value", "best_lprob", "current_lprob", "source_lprob", "prior_center_lprob", "best_minus_current", "best_minus_source", "best_minus_prior_center", "disposition", "source_anchor"]
        write_tsv(PROFILE_TSV, profile_rows, profile_fields)
        write_tsv(SUMMARY_TSV, summary_rows, summary_fields)

        dispositions: dict[str, int] = {}
        for row in summary_rows:
            dispositions[str(row["disposition"])] = dispositions.get(str(row["disposition"]), 0) + 1
        result["profile"] = {
            "profile_tsv": rel(PROFILE_TSV),
            "summary_tsv": rel(SUMMARY_TSV),
            "profile_rows": len(profile_rows),
            "summary_rows": len(summary_rows),
            "dispositions": dispositions,
        }
        result["summary_rows"] = summary_rows
        if dispositions.get("runtime_blocked"):
            result["verdict"] = "D115_B7_ACTIVE_BLOCK_PROFILES_PARTLY_RUNTIME_BLOCKED"
            result["next_frontier"] = "LANE_B_REPAIR_B7_RUNTIME_OR_DYNARE_FALLBACK"
        elif dispositions.get("profile_wants_candidate_update_or_refit"):
            result["verdict"] = "D115_B7_ACTIVE_BLOCK_NOMINATES_CANDIDATE_UPDATE_OR_REFIT_NODES"
            result["next_frontier"] = "D115_B8_SOURCE_BACKED_ACTIVE_BLOCK_UPDATE_DIAGNOSTIC"
        elif dispositions.get("boundary_prone_profile"):
            result["verdict"] = "D115_B7_ACTIVE_BLOCK_HAS_BOUNDARY_PRONE_PROFILES"
            result["next_frontier"] = "D115_B8_BOUNDARY_AWARE_ACTIVE_BLOCK_DECISION_OR_PROFILE"
        else:
            result["verdict"] = "D115_B7_ACTIVE_BLOCK_CURRENT_OR_SOURCE_SUPPORTED_DIAGNOSTICALLY"
            result["next_frontier"] = "D115_CLOSE_OR_POSTERIOR_GEOMETRY_METHOD_NODE"

        NODE_CARD.write_text(
            "# D115 Node B7: Shock-Updated Active-Block Conditional Profiles\n\n"
            f"Verdict: `{result['verdict']}`.\n\n"
            f"Summary artifact: `{rel(SUMMARY_TSV)}`.\n\n"
            "This bounded profile tests active blocker families under the B4/B5 "
            "shock update. It does not establish posterior validity or a final "
            "full-54 BGS model.\n",
            encoding="utf-8",
        )
    except Exception as exc:  # noqa: BLE001
        fail_result(result, "d115_b7", exc)
        result["verdict"] = "D115_B7_RUNTIME_BLOCKED_WITH_EXACT_REASON"
        result["next_frontier"] = "LANE_B_EXPAND_NOW_B7_REPAIR"
    finally:
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
