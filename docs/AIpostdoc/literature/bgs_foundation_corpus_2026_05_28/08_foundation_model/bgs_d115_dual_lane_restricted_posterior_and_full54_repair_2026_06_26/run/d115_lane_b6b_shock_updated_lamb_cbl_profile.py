#!/usr/bin/env python3
"""D115-B6b conditional lamb_cbl profile under the B4/B5 shock update."""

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
B2_RESULT = RUN / "d115_lane_b_lamb_cbl_conditional_profile_result.json"
B5_RESULT = RUN / "d115_lane_b_shock_updated_candidate_dime_diagnostic_result.json"

LOCAL_DATA = LOCAL / "BGS_est_data_d115_lane_b6b.csv"
LOCAL_MODE = LOCAL / "d115_lane_b6b_d75d_mode.mat"
RESULT_JSON = RUN / "d115_lane_b6b_shock_updated_lamb_cbl_profile_result.json"
PROFILE_TSV = RUN / "d115_lane_b6b_shock_updated_lamb_cbl_profile.tsv"
SETUP_TSV = RUN / "d115_lane_b6b_shock_updated_lamb_cbl_setup.tsv"
NODE_CARD = NODE_CARDS / "d115_node_b6b_shock_updated_lamb_cbl_profile.md"

EXPECTED_NDIM = 45
FIXED_LOW = 0.149
SHOCK_BLOCK = {"rho_g": 0.993, "rho_z": 0.9676, "rho_gz": 0.5}
PROFILE_VALUES = [1e-6, 1e-5, 1e-4, 1e-3, 0.01, 0.05, 0.149, 0.3, 0.5, 1.0, 2.0, 3.0, 6.0, 10.0, 20.0]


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


def write_profile_yaml(value: float) -> Path:
    text = patch_capital_shock_convention(D76_YAML.read_text(encoding="utf-8"))
    patches = dict(SHOCK_BLOCK)
    patches["lamb_cbl"] = float(value)
    for parameter, patch_value in patches.items():
        value_text = numeric_text(float(patch_value))
        pattern = rf"(?m)^(\s*{re.escape(parameter)}\s*:\s*)([-+0-9.eE]+)(\s*(?:#.*)?)$"
        text, n = re.subn(pattern, rf"\g<1>{value_text}\g<3>", text, count=1)
        if n != 1:
            raise RuntimeError(f"could not patch calibrated {parameter} parameter in YAML")
    safe_value = numeric_text(value).replace("-", "m").replace(".", "p")
    out = LOCAL / f"bgs_rnk_exo_l68a_d75d_d115_b6b_shock_lamb_cbl_{safe_value}.yaml"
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
    for path in (RUN, LOCAL, NODE_CARDS):
        path.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D115-B6b",
        "lane": "Lane B active lamb_cbl / full-54 repair",
        "objective": "conditional lamb_cbl profile under B4/B5 shock-updated restricted candidate",
        "git_commit": subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False).stdout.strip(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "shock_block": SHOCK_BLOCK,
        "profile_values": PROFILE_VALUES,
        "non_claims": [
            "conditional_profile_only",
            "shock_updated_restricted_candidate_only",
            "no_active_lamb_cbl_estimation_repair",
            "no_full_54_restoration",
            "no_posterior_validity",
            "no_shock_extraction",
            "no_counterfactual",
            "no_final_bgs_truth",
        ],
    }
    try:
        missing = [str(path) for path in (D76_YAML, D76_DATA, D76_MODE, D91_RUNNER, B2_RESULT, B5_RESULT) if not path.exists()]
        if missing:
            result["verdict"] = "D115_B6B_BLOCKED_MISSING_INPUTS"
            result["missing"] = missing
            return
        result["b2_verdict"] = json.loads(B2_RESULT.read_text(encoding="utf-8")).get("verdict")
        b5 = json.loads(B5_RESULT.read_text(encoding="utf-8"))
        result["b5_verdict"] = b5.get("verdict")
        result["b5_setup_raw_mode_logprob"] = b5.get("setup", {}).get("raw_mode_logprob")

        shutil.copy2(D76_DATA, LOCAL_DATA)
        shutil.copy2(D76_MODE, LOCAL_MODE)
        d91 = load_module(D91_RUNNER, "d115_b6b_d91_runner")
        d91.COMPAT_PATH = RUN / "d115_lane_b6b_lamb_cbl_profile_compatibility.tsv"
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
        result["profile"] = {"ok_count": len(ok_rows), "total_count": len(rows), "prior_names": prior_names, "profile_tsv": rel(PROFILE_TSV)}
        if not ok_rows:
            result["verdict"] = "D115_B6B_BLOCKED_NO_FINITE_PROFILE_POINTS"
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
                "shock_update_minus_b2_fixed_low_approx": float(fixed["pydsge_lprob_45fixed"]) - (-1073.940336411267),
            }
            interior = 0.05 <= best_lamb <= 10.0
            materially_better_than_fixed = fixed_delta > 1.0
            materially_better_than_boundary = boundary_delta > 1.0
            if interior and materially_better_than_fixed and materially_better_than_boundary:
                result["verdict"] = "D115_B6B_SHOCK_UPDATE_NOMINATES_INTERIOR_LAMBCBL_RESTORATION_NODE"
                result["next_frontier"] = "D115_B7_ACTIVE_LAMBCBL_LOCAL_RESTORATION_RUNTIME_UNDER_SHOCK_UPDATE"
            else:
                result["verdict"] = "D115_B6B_LAMBCBL_REMAINS_FIXED_OR_BOUNDARY_NONIDENTIFIED_UNDER_SHOCK_UPDATE"
                result["next_frontier"] = "D115_CLOSE_OR_NEXT_FULL54_ACTIVE_INTERACTION_NODE"

        NODE_CARD.write_text(
            "# D115 Node B6b: Shock-Updated Conditional `lamb_cbl` Profile\n\n"
            f"Verdict: `{result['verdict']}`.\n\n"
            f"Profile artifact: `{rel(PROFILE_TSV)}`.\n\n"
            "This node evaluates package-local conditional pydsge log-kernel values "
            "under the B4/B5 shock update while varying `lamb_cbl` as a calibrated "
            "parameter. It does not repair active `lamb_cbl` estimation or restore "
            "the full 54-row model.\n",
            encoding="utf-8",
        )
    except Exception as exc:  # noqa: BLE001
        fail_result(result, "d115_b6b", exc)
        result["verdict"] = "D115_B6B_RUNTIME_BLOCKED_WITH_EXACT_REASON"
        result["next_frontier"] = "LANE_B_EXPAND_NOW_B6B_REPAIR"
    finally:
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
