#!/usr/bin/env python3
"""D115-B2 conditional lamb_cbl profile.

Lane B runtime diagnostic. This script evaluates a bounded package-local
conditional pydsge log-kernel profile over calibrated ``lamb_cbl`` values while
holding the D75-D 45-dimensional active vector fixed. It does not restore active
``lamb_cbl`` estimation, does not edit source files, and does not claim a full
54-row BGS model.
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
LOGS = RUN / "logs"
NODE_CARDS = PKG / "node_cards"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

D76 = FOUNDATION / "bgs_d76_d75d_parameter_mapping_and_objective_accounting_2026_06_23"
D91 = FOUNDATION / "bgs_d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol_2026_06_26"
D110 = FOUNDATION / "bgs_d110_d107_confirmatory_longer_protocol_2026_06_26"
D75 = FOUNDATION / "bgs_d75_remaining_blocker_resolution_2026_06_23"

D76_YAML = D76 / "local_inputs/bgs_rnk_exo_l68a_d75d_restricted.yaml"
D76_DATA = D76 / "local_inputs/BGS_est_data_d76_copy.csv"
D76_MODE = D76 / "local_inputs/d76_d75d_mode.mat"
D91_RUNNER = D91 / "run/d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol.py"
D110_RUNNER = D110 / "run/d110_d107_confirmatory_longer_protocol.py"
D75_ACTIVE_SUMMARY = D75 / "run/d75a_calibrated_h_lcbl_active_summary.json"
D75_ACTIVE_HESSIAN = D75 / "run/d75a_calibrated_h_lcbl_active_hessian_rowcol.tsv"

LOCAL_DATA = LOCAL / "BGS_est_data_d115_lane_b.csv"
LOCAL_MODE = LOCAL / "d115_lane_b_d75d_mode.mat"
RESULT_JSON = RUN / "d115_lane_b_lamb_cbl_conditional_profile_result.json"
PROFILE_TSV = RUN / "d115_lane_b_lamb_cbl_conditional_profile.tsv"
SETUP_TSV = RUN / "d115_lane_b_lamb_cbl_profile_setup.tsv"
NODE_CARD = NODE_CARDS / "d115_node_b2_lamb_cbl_conditional_profile.md"

EXPECTED_NDIM = 45
FIXED_LOW = 0.149
PROFILE_VALUES = [
    1e-6,
    1e-5,
    1e-4,
    1e-3,
    0.01,
    0.05,
    0.149,
    0.3,
    0.5,
    1.0,
    2.0,
    3.0,
    6.0,
    10.0,
    20.0,
]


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


def patch_capital_shock_convention(text: str) -> tuple[str, int]:
    old = "(1+betabar*gamma)*k_1*gamma^2*phiss*eps_i"
    new = "k_1*gamma^2*phiss*eps_i"
    count = text.count(old)
    if count < 2:
        raise RuntimeError(f"expected at least two capital-shock convention terms, found {count}")
    return text.replace(old, new), count


def write_profile_yaml(value: float) -> Path:
    LOCAL.mkdir(parents=True, exist_ok=True)
    text = D76_YAML.read_text(encoding="utf-8")
    text, convention_count = patch_capital_shock_convention(text)
    value_text = f"{value:.12f}".rstrip("0").rstrip(".")
    if "." not in value_text:
        value_text = f"{value_text}.0"
    text, n = re.subn(r"(?m)^(\s*lamb_cbl\s*:\s*)([-+0-9.eE]+)\s*$", rf"\g<1>{value_text}", text, count=1)
    if n != 1:
        raise RuntimeError("could not patch calibrated lamb_cbl parameter in YAML")
    safe_value = value_text.replace(".", "p")
    out = LOCAL / f"bgs_rnk_exo_l68a_d75d_d115_lamb_cbl_{safe_value}.yaml"
    out.write_text(text, encoding="utf-8")
    return out


def gamma_mean_sd_logpdf(x: float, mean: float = 3.0, sd: float = 3.0) -> float:
    if x <= 0 or not math.isfinite(x):
        return -math.inf
    shape = (mean / sd) ** 2
    scale = (sd ** 2) / mean
    return float((shape - 1.0) * math.log(x) - x / scale - math.lgamma(shape) - shape * math.log(scale))


def setup_logprob_for_yaml(d91, yaml_path: Path) -> tuple[dict[str, Any], float, float, list[str]]:
    d91.LOCAL_YAML = yaml_path
    d91.LOCAL_DATA = LOCAL_DATA
    d91.LOCAL_MODE = LOCAL_MODE
    from pydsge import DSGE

    mod, loaded = d91.setup_model(DSGE)
    names = d91.prior_names(mod)
    raw_mode, projection_rows, projection_complete, projection_missing = d91.mode_projection(mod, names)
    if int(getattr(mod, "ndim")) != EXPECTED_NDIM or len(names) != EXPECTED_NDIM:
        raise RuntimeError(f"dimension gate failed for {yaml_path.name}: ndim={getattr(mod, 'ndim')} priors={len(names)}")
    if not projection_complete:
        raise RuntimeError(f"mode projection missing {projection_missing} for {yaml_path.name}")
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
        "prior_names": ",".join(names),
    }
    return setup, lprob, lprior, names


def main() -> None:
    started = time.time()
    for path in (RUN, LOCAL, LOGS, NODE_CARDS):
        path.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D115-B2",
        "lane": "Lane B active lamb_cbl / full-54 repair",
        "objective": "conditional pydsge log-kernel profile over calibrated lamb_cbl values",
        "git_commit": subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False).stdout.strip(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "profile_values": PROFILE_VALUES,
        "non_claims": [
            "conditional_profile_only",
            "no_active_lamb_cbl_estimation_repair",
            "no_full_54_restoration",
            "no_posterior_validity",
            "no_shock_extraction",
            "no_counterfactual",
            "no_final_bgs_truth",
        ],
    }
    try:
        missing = [str(path) for path in (D76_YAML, D76_DATA, D76_MODE, D91_RUNNER, D110_RUNNER, D75_ACTIVE_SUMMARY, D75_ACTIVE_HESSIAN) if not path.exists()]
        if missing:
            result["verdict"] = "D115_B2_BLOCKED_MISSING_INPUTS"
            result["missing"] = missing
            RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
            return
        shutil.copy2(D76_DATA, LOCAL_DATA)
        shutil.copy2(D76_MODE, LOCAL_MODE)

        d91 = load_module(D91_RUNNER, "d115_b2_d91_runner")
        d91.COMPAT_PATH = RUN / "d115_lane_b_lamb_cbl_profile_compatibility.tsv"
        d91.COMPAT_ROWS = []
        d91.install_numba_cache_shim()
        d91.install_compat_shims()
        d91.install_pydsge_symbol_shim()

        rows: list[dict[str, Any]] = []
        setup_rows: list[dict[str, Any]] = []
        prior_names: list[str] | None = None
        for value in PROFILE_VALUES:
            yaml_path = write_profile_yaml(value)
            try:
                setup, lprob, lprior45, names = setup_logprob_for_yaml(d91, yaml_path)
                prior_names = names
                source_lamb_prior = gamma_mean_sd_logpdf(value)
                rows.append(
                    {
                        "lamb_cbl": value,
                        "status": "OK",
                        "pydsge_lprob_45fixed": lprob,
                        "pydsge_lprior_45fixed": lprior45,
                        "pydsge_llike_45fixed": lprob - lprior45,
                        "source_gamma_prior_logpdf_explanatory": source_lamb_prior,
                        "profile_plus_source_lamb_prior_explanatory": lprob + source_lamb_prior,
                        "yaml": rel(yaml_path),
                        "error": "",
                    }
                )
                setup_rows.append(setup)
            except Exception as exc:  # noqa: BLE001
                rows.append(
                    {
                        "lamb_cbl": value,
                        "status": f"ERROR:{type(exc).__name__}",
                        "pydsge_lprob_45fixed": math.nan,
                        "pydsge_lprior_45fixed": math.nan,
                        "pydsge_llike_45fixed": math.nan,
                        "source_gamma_prior_logpdf_explanatory": gamma_mean_sd_logpdf(value),
                        "profile_plus_source_lamb_prior_explanatory": math.nan,
                        "yaml": rel(yaml_path),
                        "error": str(exc),
                    }
                )
        write_tsv(PROFILE_TSV, rows, ["lamb_cbl", "status", "pydsge_lprob_45fixed", "pydsge_lprior_45fixed", "pydsge_llike_45fixed", "source_gamma_prior_logpdf_explanatory", "profile_plus_source_lamb_prior_explanatory", "yaml", "error"])
        if setup_rows:
            write_tsv(SETUP_TSV, setup_rows, list(setup_rows[0].keys()))

        ok_rows = [row for row in rows if row["status"] == "OK" and math.isfinite(float(row["pydsge_lprob_45fixed"]))]
        result["profile"] = {
            "ok_count": len(ok_rows),
            "total_count": len(rows),
            "prior_names": prior_names,
            "profile_tsv": rel(PROFILE_TSV),
        }
        if not ok_rows:
            result["verdict"] = "D115_B2_BLOCKED_NO_FINITE_PROFILE_POINTS"
            result["next_frontier"] = "LANE_B_RUNTIME_REPAIR_OR_DYNARE_PROFILE"
        else:
            best = max(ok_rows, key=lambda row: float(row["pydsge_lprob_45fixed"]))
            fixed = min(ok_rows, key=lambda row: abs(float(row["lamb_cbl"]) - FIXED_LOW))
            boundary = min(ok_rows, key=lambda row: float(row["lamb_cbl"]))
            center = min(ok_rows, key=lambda row: abs(float(row["lamb_cbl"]) - 3.0))
            best_lamb = float(best["lamb_cbl"])
            fixed_delta = float(best["pydsge_lprob_45fixed"]) - float(fixed["pydsge_lprob_45fixed"])
            boundary_delta = float(best["pydsge_lprob_45fixed"]) - float(boundary["pydsge_lprob_45fixed"])
            center_delta = float(best["pydsge_lprob_45fixed"]) - float(center["pydsge_lprob_45fixed"])
            result["decision"] = {
                "best_lamb_cbl": best_lamb,
                "best_lprob": float(best["pydsge_lprob_45fixed"]),
                "fixed_low_lprob": float(fixed["pydsge_lprob_45fixed"]),
                "boundary_lprob": float(boundary["pydsge_lprob_45fixed"]),
                "prior_center_lprob": float(center["pydsge_lprob_45fixed"]),
                "best_minus_fixed_low": fixed_delta,
                "best_minus_boundary": boundary_delta,
                "best_minus_prior_center": center_delta,
            }
            interior = 0.05 <= best_lamb <= 10.0
            materially_better_than_fixed = fixed_delta > 1.0
            materially_better_than_boundary = boundary_delta > 1.0
            if interior and materially_better_than_fixed and materially_better_than_boundary:
                result["verdict"] = "D115_B2_LAMBCBL_PROFILE_NOMINATES_INTERIOR_RESTORATION_NODE"
                result["next_frontier"] = "D115_B3_ACTIVE_LAMBCBL_LOCAL_RESTORATION_RUNTIME"
            else:
                result["verdict"] = "D115_B2_LAMBCBL_PROFILE_SUPPORTS_FIXED_OR_BOUNDARY_NONIDENTIFICATION"
                result["next_frontier"] = "D115_B3_FULL54_REMAINING_ROWS_OR_REPORT_LAMBCBL_NONIDENTIFICATION"

        NODE_CARD.write_text(
            "# D115 Node B2: Conditional `lamb_cbl` Profile\n\n"
            f"Verdict: `{result['verdict']}`.\n\n"
            f"Profile artifact: `{rel(PROFILE_TSV)}`.\n\n"
            "This node evaluates package-local conditional pydsge log-kernel "
            "values while holding the D75-D active vector fixed and varying "
            "`lamb_cbl` as a calibrated parameter. It does not repair active "
            "`lamb_cbl` estimation and does not restore the full 54-row model.\n",
            encoding="utf-8",
        )
    except Exception as exc:  # noqa: BLE001
        fail_result(result, "d115_b2", exc)
        result["verdict"] = "D115_B2_RUNTIME_BLOCKED_WITH_EXACT_REASON"
        result["next_frontier"] = "LANE_B_EXPAND_NOW_B2_REPAIR"

    result["wall_seconds"] = round(time.time() - started, 6)
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
