#!/usr/bin/env python3
"""D115-B4 joint shock-process conditional profile.

Lane B bounded diagnostic. This tests named package-local hypotheses for the
BGS/SW-style shock block ``z = rho_z*z(-1)+e_z`` and
``g = rho_g*g(-1)+e_g+rho_gz*e_z`` while holding the D75-D restricted active
vector fixed. It is a conditional profile only, not full active restoration.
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
B3_RUNNER = RUN / "d115_lane_b_remaining_removed_rows_profile.py"

LOCAL_DATA = LOCAL / "BGS_est_data_d115_lane_b4.csv"
LOCAL_MODE = LOCAL / "d115_lane_b4_d75d_mode.mat"

RESULT_JSON = RUN / "d115_lane_b_joint_shock_block_profile_result.json"
PROFILE_TSV = RUN / "d115_lane_b_joint_shock_block_profile.tsv"
SETUP_TSV = RUN / "d115_lane_b_joint_shock_block_setup.tsv"
NODE_CARD = NODE_CARDS / "d115_node_b4_joint_shock_block_profile.md"

POINTS = [
    {
        "label": "bgs_source_fixed",
        "rho_g": 0.8,
        "rho_z": 0.7,
        "rho_gz": 0.01,
        "rationale": "BGS YAML calibration lines 266, 268, 282",
    },
    {
        "label": "b3_separate_best",
        "rho_g": 0.99,
        "rho_z": 0.99,
        "rho_gz": 0.25,
        "rationale": "D115-B3 separate profiles: rho_g/rho_z high boundary and rho_gz interior best",
    },
    {
        "label": "high_persistence_source_gz",
        "rho_g": 0.99,
        "rho_z": 0.99,
        "rho_gz": 0.01,
        "rationale": "B3 high-persistence direction while preserving BGS source rho_gz",
    },
    {
        "label": "d59_repaired_rhog_source_gz",
        "rho_g": 0.9241167056794368,
        "rho_z": 0.9297700344169766,
        "rho_gz": 0.01,
        "rationale": "D59 active-rho_g repaired mode with source-fixed rho_gz",
    },
    {
        "label": "sw_calibration_analog",
        "rho_g": 0.9957,
        "rho_z": 0.9977,
        "rho_gz": 0.51,
        "rationale": "SW2007 executable calibration crhog=0.9957, crhoa=0.9977, cgy=0.51",
    },
    {
        "label": "sw_estimated_start_analog",
        "rho_g": 0.9930,
        "rho_z": 0.9676,
        "rho_gz": 0.05,
        "rationale": "SW2007 estimated_params start crhog=.9930, crhoa=.9676, cgy=.05",
    },
    {
        "label": "sw_prior_center_coupling",
        "rho_g": 0.9930,
        "rho_z": 0.9676,
        "rho_gz": 0.5,
        "rationale": "SW high persistence plus BGS/SW normal prior center for technology feedback",
    },
    {
        "label": "rhog_high_only",
        "rho_g": 0.99,
        "rho_z": 0.7,
        "rho_gz": 0.01,
        "rationale": "B3 rho_g boundary effect alone with BGS source rho_z/rho_gz",
    },
    {
        "label": "rhoz_high_only",
        "rho_g": 0.8,
        "rho_z": 0.99,
        "rho_gz": 0.01,
        "rationale": "B3 rho_z boundary effect alone with BGS source rho_g/rho_gz",
    },
    {
        "label": "rhogz_refit_only",
        "rho_g": 0.8,
        "rho_z": 0.7,
        "rho_gz": 0.25,
        "rationale": "B3 rho_gz interior refit alone with BGS source persistence",
    },
    {
        "label": "near_d59_with_b3_gz",
        "rho_g": 0.9241167056794368,
        "rho_z": 0.9297700344169766,
        "rho_gz": 0.25,
        "rationale": "D59 repaired persistence with B3 rho_gz refit candidate",
    },
    {
        "label": "near_d59_mid_gz",
        "rho_g": 0.9241167056794368,
        "rho_z": 0.9297700344169766,
        "rho_gz": 0.10,
        "rationale": "D59 repaired persistence with conservative rho_gz lift",
    },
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


def numeric_text(value: float) -> str:
    out = f"{value:.12f}".rstrip("0").rstrip(".")
    if out in {"", "-0"}:
        out = "0"
    if "." not in out and "e" not in out.lower():
        out = f"{out}.0"
    return out


def safe_value(value: float) -> str:
    return numeric_text(value).replace("-", "m").replace(".", "p")


def patch_capital_shock_convention(text: str) -> str:
    old = "(1+betabar*gamma)*k_1*gamma^2*phiss*eps_i"
    new = "k_1*gamma^2*phiss*eps_i"
    count = text.count(old)
    if count < 2:
        raise RuntimeError(f"expected at least two capital-shock terms, found {count}")
    return text.replace(old, new)


def write_profile_yaml(point: dict[str, Any]) -> Path:
    text = patch_capital_shock_convention(D76_YAML.read_text(encoding="utf-8"))
    for parameter in ("rho_g", "rho_z", "rho_gz"):
        value_text = numeric_text(float(point[parameter]))
        pattern = rf"(?m)^(\s*{re.escape(parameter)}\s*:\s*)([-+0-9.eE]+)(\s*(?:#.*)?)$"
        text, count = re.subn(pattern, rf"\g<1>{value_text}\g<3>", text, count=1)
        if count != 1:
            raise RuntimeError(f"could not patch calibration row for {parameter}")
    label = re.sub(r"[^A-Za-z0-9_]+", "_", str(point["label"]))
    suffix = f"rg{safe_value(float(point['rho_g']))}_rz{safe_value(float(point['rho_z']))}_gz{safe_value(float(point['rho_gz']))}"
    out = LOCAL / f"bgs_rnk_exo_l68a_d75d_d115_b4_{label}_{suffix}.yaml"
    out.write_text(text, encoding="utf-8")
    return out


def classify(ok_rows: list[dict[str, Any]]) -> dict[str, Any]:
    if not ok_rows:
        return {
            "best_label": "NA",
            "best_minus_source": "NA",
            "verdict": "D115_B4_SHOCK_BLOCK_RUNTIME_BLOCKED",
            "next_frontier": "LANE_B_REPAIR_B4_RUNTIME_OR_DYNARE_FALLBACK",
        }
    source = next((row for row in ok_rows if row["label"] == "bgs_source_fixed"), None)
    best = max(ok_rows, key=lambda row: float(row["pydsge_lprob_45fixed"]))
    if source is None:
        return {
            "best_label": best["label"],
            "best_minus_source": "NA",
            "verdict": "D115_B4_SHOCK_BLOCK_SOURCE_POINT_MISSING",
            "next_frontier": "LANE_B_REPAIR_B4_SOURCE_POINT",
        }
    best_delta = float(best["pydsge_lprob_45fixed"]) - float(source["pydsge_lprob_45fixed"])
    if best["label"] == "bgs_source_fixed" or best_delta <= 1.0:
        verdict = "D115_B4_SHOCK_BLOCK_SOURCE_FIXED_SUPPORTED"
        next_frontier = "D115_LANE_B_CLOSE_OR_NEXT_NON_SHOCK_BLOCKER"
    elif str(best["label"]).startswith("sw_") or "d59" in str(best["label"]) or "b3" in str(best["label"]):
        verdict = "D115_B4_SHOCK_BLOCK_NOMINATES_SOURCE_COMPARATOR_UPDATE"
        next_frontier = "D115_B5_PACKAGE_LOCAL_SHOCK_BLOCK_UPDATED_CANDIDATE_DIAGNOSTIC"
    else:
        verdict = "D115_B4_SHOCK_BLOCK_NOMINATES_LOCAL_REFIT_NODE"
        next_frontier = "D115_B5_PACKAGE_LOCAL_SHOCK_BLOCK_REFIT_DIAGNOSTIC"
    return {
        "best_label": best["label"],
        "best_minus_source": best_delta,
        "verdict": verdict,
        "next_frontier": next_frontier,
    }


def main() -> None:
    started = time.time()
    for path in (RUN, LOCAL, NODE_CARDS):
        path.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D115-B4",
        "lane": "Lane B active lamb_cbl / full-54 repair",
        "objective": "joint conditional profile for BGS/SW shock-process block",
        "git_commit": subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False).stdout.strip(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "non_claims": [
            "conditional_profile_only",
            "no_active_54_row_restoration",
            "no_posterior_validity",
            "no_shock_extraction",
            "no_counterfactual",
            "no_final_bgs_truth",
        ],
    }
    try:
        missing = [str(path) for path in (D76_YAML, D76_DATA, D76_MODE, D91_RUNNER, B3_RUNNER) if not path.exists()]
        if missing:
            result["verdict"] = "D115_B4_BLOCKED_MISSING_INPUTS"
            result["missing"] = missing
            RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
            return
        shutil.copy2(D76_DATA, LOCAL_DATA)
        shutil.copy2(D76_MODE, LOCAL_MODE)
        b3 = load_module(B3_RUNNER, "d115_b4_b3_helpers")
        b3.LOCAL_DATA = LOCAL_DATA
        b3.LOCAL_MODE = LOCAL_MODE
        d91 = load_module(D91_RUNNER, "d115_b4_d91_runner")
        d91.COMPAT_PATH = RUN / "d115_lane_b_joint_shock_block_compatibility.tsv"
        d91.COMPAT_ROWS = []
        d91.install_numba_cache_shim()
        d91.install_compat_shims()
        d91.install_pydsge_symbol_shim()

        profile_rows: list[dict[str, Any]] = []
        setup_rows: list[dict[str, Any]] = []
        prior_names: list[str] | None = None
        for point in POINTS:
            yaml_path = write_profile_yaml(point)
            try:
                setup, lprob, lprior, names = b3.setup_lprob(d91, yaml_path)
                prior_names = names
                out = {
                    "label": point["label"],
                    "rho_g": float(point["rho_g"]),
                    "rho_z": float(point["rho_z"]),
                    "rho_gz": float(point["rho_gz"]),
                    "rationale": point["rationale"],
                    "status": "OK",
                    "pydsge_lprob_45fixed": lprob,
                    "pydsge_lprior_45fixed": lprior,
                    "pydsge_llike_45fixed": lprob - lprior if math.isfinite(lprior) else math.nan,
                    "yaml": rel(yaml_path),
                    "error": "",
                }
                setup["label"] = point["label"]
                setup["rho_g"] = float(point["rho_g"])
                setup["rho_z"] = float(point["rho_z"])
                setup["rho_gz"] = float(point["rho_gz"])
                setup_rows.append(setup)
            except Exception as exc:  # noqa: BLE001
                out = {
                    "label": point["label"],
                    "rho_g": float(point["rho_g"]),
                    "rho_z": float(point["rho_z"]),
                    "rho_gz": float(point["rho_gz"]),
                    "rationale": point["rationale"],
                    "status": f"ERROR:{type(exc).__name__}",
                    "pydsge_lprob_45fixed": math.nan,
                    "pydsge_lprior_45fixed": math.nan,
                    "pydsge_llike_45fixed": math.nan,
                    "yaml": rel(yaml_path),
                    "error": str(exc),
                }
            profile_rows.append(out)

        ok_rows = [row for row in profile_rows if row["status"] == "OK" and math.isfinite(float(row["pydsge_lprob_45fixed"]))]
        source = next((row for row in ok_rows if row["label"] == "bgs_source_fixed"), None)
        for row in profile_rows:
            if source is not None and row["status"] == "OK":
                row["delta_vs_source_lprob"] = float(row["pydsge_lprob_45fixed"]) - float(source["pydsge_lprob_45fixed"])
            else:
                row["delta_vs_source_lprob"] = math.nan

        write_tsv(PROFILE_TSV, profile_rows, ["label", "rho_g", "rho_z", "rho_gz", "rationale", "status", "pydsge_lprob_45fixed", "pydsge_lprior_45fixed", "pydsge_llike_45fixed", "delta_vs_source_lprob", "yaml", "error"])
        if setup_rows:
            write_tsv(SETUP_TSV, setup_rows, ["label", "rho_g", "rho_z", "rho_gz", "yaml", "loaded_rows", "ndim", "n_priors", "projection_complete", "projection_missing", "observables"])

        classification = classify(ok_rows)
        result.update(classification)
        result["profile"] = {
            "profile_tsv": rel(PROFILE_TSV),
            "setup_tsv": rel(SETUP_TSV) if setup_rows else "",
            "prior_names": prior_names,
            "total_profile_points": len(profile_rows),
            "finite_profile_points": len(ok_rows),
        }
        result["profile_rows"] = profile_rows

        NODE_CARD.write_text(
            "# D115 Node B4: Joint Shock-Process Block Profile\n\n"
            f"Verdict: `{result['verdict']}`.\n\n"
            f"Best point: `{result['best_label']}`; best-minus-source log kernel: "
            f"`{result['best_minus_source']}`.\n\n"
            f"Profile artifact: `{rel(PROFILE_TSV)}`.\n\n"
            "This bounded profile tests source/comparator-backed shock-block "
            "hypotheses only. It does not restore the full 54-row model or "
            "certify posterior validity.\n",
            encoding="utf-8",
        )
    except Exception as exc:  # noqa: BLE001
        fail_result(result, "d115_b4", exc)
        result["verdict"] = "D115_B4_RUNTIME_BLOCKED_WITH_EXACT_REASON"
        result["next_frontier"] = "LANE_B_EXPAND_NOW_B4_REPAIR"

    result["wall_seconds"] = round(time.time() - started, 6)
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
