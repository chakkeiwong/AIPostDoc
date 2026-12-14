#!/usr/bin/env python3
"""D115-B3 conditional profiles for remaining removed full-54 rows.

Lane B bounded diagnostic. For each D76 removed row except ``lamb_cbl`` already
handled in B2, evaluate a package-local conditional pydsge log-kernel profile
while holding the D75-D active vector fixed.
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
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
LOCAL = PKG / "local_inputs"
NODE_CARDS = PKG / "node_cards"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

D76 = FOUNDATION / "bgs_d76_d75d_parameter_mapping_and_objective_accounting_2026_06_23"
D91 = FOUNDATION / "bgs_d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol_2026_06_26"

D76_YAML = D76 / "local_inputs/bgs_rnk_exo_l68a_d75d_restricted.yaml"
D76_DATA = D76 / "local_inputs/BGS_est_data_d76_copy.csv"
D76_MODE = D76 / "local_inputs/d76_d75d_mode.mat"
D91_RUNNER = D91 / "run/d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol.py"

LOCAL_DATA = LOCAL / "BGS_est_data_d115_lane_b3.csv"
LOCAL_MODE = LOCAL / "d115_lane_b3_d75d_mode.mat"

RESULT_JSON = RUN / "d115_lane_b_remaining_removed_rows_profile_result.json"
PROFILE_TSV = RUN / "d115_lane_b_remaining_removed_rows_profile.tsv"
SUMMARY_TSV = RUN / "d115_lane_b_remaining_removed_rows_summary.tsv"
SETUP_TSV = RUN / "d115_lane_b_remaining_removed_rows_setup.tsv"
NODE_CARD = NODE_CARDS / "d115_node_b3_remaining_removed_rows_profile.md"

EXPECTED_NDIM = 45
ROWS = {
    "zeta_w": {
        "fixed": 0.7,
        "prior_center": 0.5,
        "values": [0.05, 0.1, 0.3, 0.5, 0.7, 0.9, 0.98],
        "family": "wage_stickiness",
    },
    "rho_g": {
        "fixed": 0.8,
        "prior_center": 0.5,
        "values": [0.01, 0.1, 0.3, 0.5, 0.8, 0.9, 0.99],
        "family": "government_spending_persistence",
    },
    "rho_i": {
        "fixed": 0.5,
        "prior_center": 0.5,
        "values": [0.01, 0.1, 0.3, 0.5, 0.7, 0.9, 0.99],
        "family": "investment_shock_persistence",
    },
    "rho_z": {
        "fixed": 0.7,
        "prior_center": 0.5,
        "values": [0.01, 0.1, 0.3, 0.5, 0.7, 0.9, 0.99],
        "family": "technology_persistence",
    },
    "rho_w": {
        "fixed": 0.7,
        "prior_center": 0.5,
        "values": [0.01, 0.1, 0.3, 0.5, 0.7, 0.9, 0.99],
        "family": "wage_markup_persistence",
    },
    "rho_gz": {
        "fixed": 0.01,
        "prior_center": 0.5,
        "values": [-0.5, -0.1, 0.0, 0.01, 0.25, 0.5, 0.75, 1.0],
        "family": "government_technology_shock_loading",
    },
    "mean_term_spread": {
        "fixed": 0.1975,
        "prior_center": 0.5,
        "values": [0.001, 0.05, 0.1, 0.1975, 0.5, 1.0, 2.0],
        "family": "long_bond_spread_steady_state",
    },
    "mean_spread": {
        "fixed": 0.5739,
        "prior_center": 0.5,
        "values": [-0.5, 0.0, 0.26458149717847146, 0.5, 0.5739, 1.0, 2.0],
        "family": "loan_spread_measurement_steady_state",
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


def numeric_text(value: float) -> str:
    out = f"{value:.12f}".rstrip("0").rstrip(".")
    if out in {"", "-0"}:
        out = "0"
    if "." not in out and "e" not in out.lower():
        out = f"{out}.0"
    return out


def patch_capital_shock_convention(text: str) -> str:
    old = "(1+betabar*gamma)*k_1*gamma^2*phiss*eps_i"
    new = "k_1*gamma^2*phiss*eps_i"
    count = text.count(old)
    if count < 2:
        raise RuntimeError(f"expected at least two capital-shock terms, found {count}")
    return text.replace(old, new)


def write_profile_yaml(parameter: str, value: float) -> Path:
    text = patch_capital_shock_convention(D76_YAML.read_text(encoding="utf-8"))
    value_text = numeric_text(value)
    pattern = rf"(?m)^(\s*{re.escape(parameter)}\s*:\s*)([-+0-9.eE]+)(\s*(?:#.*)?)$"
    text, count = re.subn(pattern, rf"\g<1>{value_text}\g<3>", text, count=1)
    if count != 1:
        raise RuntimeError(f"could not patch calibration row for {parameter}")
    safe = value_text.replace("-", "m").replace(".", "p")
    out = LOCAL / f"bgs_rnk_exo_l68a_d75d_d115_b3_{parameter}_{safe}.yaml"
    out.write_text(text, encoding="utf-8")
    return out


def setup_lprob(d91, yaml_path: Path) -> tuple[dict[str, Any], float, float, list[str]]:
    d91.LOCAL_YAML = yaml_path
    d91.LOCAL_DATA = LOCAL_DATA
    d91.LOCAL_MODE = LOCAL_MODE
    from pydsge import DSGE

    mod, loaded = d91.setup_model(DSGE)
    names = d91.prior_names(mod)
    raw_mode, projection_rows, projection_complete, projection_missing = d91.mode_projection(mod, names)
    if int(getattr(mod, "ndim")) != EXPECTED_NDIM or len(names) != EXPECTED_NDIM:
        raise RuntimeError(f"dimension gate failed: ndim={getattr(mod, 'ndim')} priors={len(names)}")
    if not projection_complete:
        raise RuntimeError(f"mode projection missing {projection_missing}")
    lprob = float(mod.lprob(raw_mode, linear=True, verbose=False, lprob_seed="set"))
    try:
        lprior = float(mod.lprior(raw_mode))
    except Exception:
        lprior = math.nan
    setup = {
        "yaml": rel(yaml_path),
        "loaded_rows": int(getattr(loaded, "shape", [0])[0]) if getattr(loaded, "shape", None) else 0,
        "ndim": int(getattr(mod, "ndim")),
        "n_priors": len(names),
        "projection_complete": projection_complete,
        "projection_missing": ",".join(projection_missing),
        "observables": ",".join(list(getattr(mod, "observables", []))),
    }
    return setup, lprob, lprior, names


def classify(parameter: str, ok_rows: list[dict[str, Any]], meta: dict[str, Any]) -> dict[str, Any]:
    if not ok_rows:
        return {
            "parameter": parameter,
            "family": meta["family"],
            "fixed_value": meta["fixed"],
            "prior_center": meta["prior_center"],
            "finite_count": 0,
            "total_count": len(meta["values"]),
            "best_value": "NA",
            "best_lprob": "NA",
            "fixed_lprob": "NA",
            "prior_center_lprob": "NA",
            "best_minus_fixed": "NA",
            "best_minus_prior_center": "NA",
            "disposition": "runtime_blocked",
        }
    best = max(ok_rows, key=lambda row: float(row["pydsge_lprob_45fixed"]))
    fixed = min(ok_rows, key=lambda row: abs(float(row["value"]) - float(meta["fixed"])))
    center = min(ok_rows, key=lambda row: abs(float(row["value"]) - float(meta["prior_center"])))
    best_value = float(best["value"])
    fixed_delta = float(best["pydsge_lprob_45fixed"]) - float(fixed["pydsge_lprob_45fixed"])
    center_delta = float(best["pydsge_lprob_45fixed"]) - float(center["pydsge_lprob_45fixed"])
    values = [float(v) for v in meta["values"]]
    at_boundary = best_value in {min(values), max(values)}
    close_to_fixed = abs(best_value - float(meta["fixed"])) <= max(1e-8, 0.02 * max(1.0, abs(float(meta["fixed"]))))
    if fixed_delta <= 1.0 or close_to_fixed:
        disposition = "source_fixed_supported_or_nearly_supported"
    elif at_boundary:
        disposition = "boundary_prone_profile"
    else:
        disposition = "profile_wants_restoration_or_refit"
    return {
        "parameter": parameter,
        "family": meta["family"],
        "fixed_value": meta["fixed"],
        "prior_center": meta["prior_center"],
        "finite_count": len(ok_rows),
        "total_count": len(meta["values"]),
        "best_value": best_value,
        "best_lprob": float(best["pydsge_lprob_45fixed"]),
        "fixed_lprob": float(fixed["pydsge_lprob_45fixed"]),
        "prior_center_lprob": float(center["pydsge_lprob_45fixed"]),
        "best_minus_fixed": fixed_delta,
        "best_minus_prior_center": center_delta,
        "disposition": disposition,
    }


def main() -> None:
    started = time.time()
    for path in (RUN, LOCAL, NODE_CARDS):
        path.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D115-B3",
        "lane": "Lane B active lamb_cbl / full-54 repair",
        "objective": "conditional profiles for remaining D76 removed rows",
        "git_commit": subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False).stdout.strip(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "non_claims": [
            "conditional_profiles_only",
            "no_active_54_row_restoration",
            "no_posterior_validity",
            "no_shock_extraction",
            "no_counterfactual",
            "no_final_bgs_truth",
        ],
    }
    try:
        missing = [str(path) for path in (D76_YAML, D76_DATA, D76_MODE, D91_RUNNER) if not path.exists()]
        if missing:
            result["verdict"] = "D115_B3_BLOCKED_MISSING_INPUTS"
            result["missing"] = missing
            RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
            return
        shutil.copy2(D76_DATA, LOCAL_DATA)
        shutil.copy2(D76_MODE, LOCAL_MODE)
        d91 = load_module(D91_RUNNER, "d115_b3_d91_runner")
        d91.COMPAT_PATH = RUN / "d115_lane_b_remaining_removed_rows_compatibility.tsv"
        d91.COMPAT_ROWS = []
        d91.install_numba_cache_shim()
        d91.install_compat_shims()
        d91.install_pydsge_symbol_shim()

        profile_rows: list[dict[str, Any]] = []
        setup_rows: list[dict[str, Any]] = []
        summary_rows: list[dict[str, Any]] = []
        prior_names: list[str] | None = None
        for parameter, meta in ROWS.items():
            row_results: list[dict[str, Any]] = []
            for value in meta["values"]:
                yaml_path = write_profile_yaml(parameter, float(value))
                try:
                    setup, lprob, lprior, names = setup_lprob(d91, yaml_path)
                    prior_names = names
                    out = {
                        "parameter": parameter,
                        "family": meta["family"],
                        "value": float(value),
                        "fixed_value": meta["fixed"],
                        "prior_center": meta["prior_center"],
                        "status": "OK",
                        "pydsge_lprob_45fixed": lprob,
                        "pydsge_lprior_45fixed": lprior,
                        "pydsge_llike_45fixed": lprob - lprior if math.isfinite(lprior) else math.nan,
                        "yaml": rel(yaml_path),
                        "error": "",
                    }
                    row_results.append(out)
                    setup["parameter"] = parameter
                    setup["value"] = float(value)
                    setup_rows.append(setup)
                except Exception as exc:  # noqa: BLE001
                    out = {
                        "parameter": parameter,
                        "family": meta["family"],
                        "value": float(value),
                        "fixed_value": meta["fixed"],
                        "prior_center": meta["prior_center"],
                        "status": f"ERROR:{type(exc).__name__}",
                        "pydsge_lprob_45fixed": math.nan,
                        "pydsge_lprior_45fixed": math.nan,
                        "pydsge_llike_45fixed": math.nan,
                        "yaml": rel(yaml_path),
                        "error": str(exc),
                    }
                profile_rows.append(out)
            ok_rows = [row for row in row_results if row["status"] == "OK" and math.isfinite(float(row["pydsge_lprob_45fixed"]))]
            summary_rows.append(classify(parameter, ok_rows, meta))

        write_tsv(PROFILE_TSV, profile_rows, ["parameter", "family", "value", "fixed_value", "prior_center", "status", "pydsge_lprob_45fixed", "pydsge_lprior_45fixed", "pydsge_llike_45fixed", "yaml", "error"])
        write_tsv(SUMMARY_TSV, summary_rows, ["parameter", "family", "fixed_value", "prior_center", "finite_count", "total_count", "best_value", "best_lprob", "fixed_lprob", "prior_center_lprob", "best_minus_fixed", "best_minus_prior_center", "disposition"])
        if setup_rows:
            write_tsv(SETUP_TSV, setup_rows, ["parameter", "value", "yaml", "loaded_rows", "ndim", "n_priors", "projection_complete", "projection_missing", "observables"])

        dispositions = {}
        for row in summary_rows:
            dispositions[row["disposition"]] = dispositions.get(row["disposition"], 0) + 1
        result["profile"] = {
            "profile_tsv": rel(PROFILE_TSV),
            "summary_tsv": rel(SUMMARY_TSV),
            "setup_tsv": rel(SETUP_TSV) if setup_rows else "",
            "prior_names": prior_names,
            "total_profile_points": len(profile_rows),
            "finite_profile_points": sum(1 for row in profile_rows if row["status"] == "OK"),
            "dispositions": dispositions,
        }
        result["summary_rows"] = summary_rows
        if dispositions.get("runtime_blocked"):
            result["verdict"] = "D115_B3_REMAINING_ROWS_PROFILE_PARTLY_RUNTIME_BLOCKED"
            result["next_frontier"] = "LANE_B_REPAIR_PROFILE_BLOCKED_ROWS_OR_DYNARE_FALLBACK"
        elif dispositions.get("profile_wants_restoration_or_refit"):
            result["verdict"] = "D115_B3_REMAINING_ROWS_NOMINATE_RESTORATION_OR_REFIT_NODES"
            result["next_frontier"] = "D115_B4_SOURCE_BACKED_RESTORATION_FOR_PROFILE_WINNERS"
        elif dispositions.get("boundary_prone_profile"):
            result["verdict"] = "D115_B3_REMAINING_ROWS_INCLUDE_BOUNDARY_PRONE_BLOCKERS"
            result["next_frontier"] = "D115_B4_BOUNDARY_BLOCKER_REPORT_OR_TARGETED_RUNTIME"
        else:
            result["verdict"] = "D115_B3_REMAINING_ROWS_SOURCE_FIXED_SUPPORTED_DIAGNOSTICALLY"
            result["next_frontier"] = "D115_CLOSE_DUAL_LANE_REPORT"

        NODE_CARD.write_text(
            "# D115 Node B3: Remaining Removed-Row Conditional Profiles\n\n"
            f"Verdict: `{result['verdict']}`.\n\n"
            f"Summary artifact: `{rel(SUMMARY_TSV)}`.\n\n"
            "This node classifies the remaining eight D76 removed rows using "
            "bounded package-local conditional profiles. It does not restore "
            "the full 54-row model or certify posterior validity.\n",
            encoding="utf-8",
        )
    except Exception as exc:  # noqa: BLE001
        fail_result(result, "d115_b3", exc)
        result["verdict"] = "D115_B3_RUNTIME_BLOCKED_WITH_EXACT_REASON"
        result["next_frontier"] = "LANE_B_EXPAND_NOW_B3_REPAIR"

    result["wall_seconds"] = round(time.time() - started, 6)
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
