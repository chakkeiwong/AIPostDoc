#!/usr/bin/env python3
"""D112 current-best consolidation and mean_l normalization preflight."""

from __future__ import annotations

import csv
import hashlib
import importlib.util
import json
import math
import os
import platform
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
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28"
MODEL = FOUNDATION / "08_foundation_model"

D91 = MODEL / "bgs_d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol_2026_06_26"
D110 = MODEL / "bgs_d110_d107_confirmatory_longer_protocol_2026_06_26"
D111 = MODEL / "bgs_d111_nominal_policy_labor_residual_source_audit_2026_06_26"

D91_RUNNER = D91 / "run/d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol.py"
D110_RESULT = D110 / "run/d110_d107_confirmatory_longer_protocol_result.json"
D110_YAML = D110 / "local_inputs/bgs_rnk_exo_l68a_d75d_restricted_copy.yaml"
D110_DATA = D110 / "local_inputs/BGS_est_data_d110_copy.csv"
D110_MODE = D110 / "local_inputs/d110_d75d_mode.mat"
D110_RHAT = D110 / "run/d110_smoke_rhat.tsv"
D111_RESULT = D111 / "run/d111_nominal_policy_labor_residual_source_audit_result.json"
D111_DATA_AUDIT = D111 / "run/d111_labor_data_measurement_audit.tsv"

LOCAL_YAML = LOCAL / "bgs_rnk_exo_l68a_d75d_restricted_copy.yaml"
LOCAL_DATA = LOCAL / "BGS_est_data_d112_copy.csv"
LOCAL_MODE = LOCAL / "d112_d75d_mode.mat"

RESULT_JSON = RUN / "d112_current_best_consolidation_mean_l_preflight_result.json"
SOURCE_AUDIT = RUN / "d112_source_artifact_audit.tsv"
COMPAT_PATH = RUN / "d112_compatibility_shim_report.tsv"
SETUP_TSV = RUN / "d112_setup_summary.tsv"
PROFILE_TSV = RUN / "d112_mean_l_profile.tsv"
DECISION_TSV = RUN / "d112_decision.tsv"
NODE_CARD = NODE_CARDS / "d112_node_001_mean_l_normalization_preflight.md"

EXPECTED_NDIM = 45
PROFILE_VALUES = [-2.0, -1.5, -1.0, -0.7970421298061325, -0.5, 0.0, 0.5, 1.0, 1.5, 2.0]


def rel(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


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


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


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


def fail_result(result: dict[str, Any], step: str, exc: BaseException) -> None:
    result[f"{step}_status"] = "ERROR"
    result[f"{step}_error_type"] = type(exc).__name__
    result[f"{step}_error"] = str(exc)
    result[f"{step}_traceback_tail"] = traceback.format_exc().splitlines()[-50:]


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load {name} from {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def source_artifact_audit() -> dict[str, Any]:
    artifacts = [
        ("d91_runner", D91_RUNNER),
        ("d110_result", D110_RESULT),
        ("d110_yaml", D110_YAML),
        ("d110_data", D110_DATA),
        ("d110_mode", D110_MODE),
        ("d110_rhat", D110_RHAT),
        ("d111_result", D111_RESULT),
        ("d111_data_audit", D111_DATA_AUDIT),
    ]
    rows = [
        {"role": role, "path": rel(path), "exists": path.exists(), "sha256": sha256(path) if path.exists() else ""}
        for role, path in artifacts
    ]
    write_tsv(SOURCE_AUDIT, rows, ["role", "path", "exists", "sha256"])
    missing = [row["role"] for row in rows if not row["exists"]]
    return {"status": "OK" if not missing else "MISSING", "missing": missing, "rows": rows}


def copy_inputs() -> dict[str, Any]:
    LOCAL.mkdir(parents=True, exist_ok=True)
    shutil.copy2(D110_YAML, LOCAL_YAML)
    shutil.copy2(D110_DATA, LOCAL_DATA)
    shutil.copy2(D110_MODE, LOCAL_MODE)
    return {
        "yaml": rel(LOCAL_YAML),
        "data": rel(LOCAL_DATA),
        "mode": rel(LOCAL_MODE),
        "yaml_sha256": sha256(LOCAL_YAML),
        "data_sha256": sha256(LOCAL_DATA),
        "mode_sha256": sha256(LOCAL_MODE),
    }


def components(mod, vector: np.ndarray, names: list[str]) -> dict[str, Any]:
    lprob = float(mod.lprob(vector, linear=True, verbose=False, lprob_seed="set"))
    try:
        llike = float(mod.llike(vector, mod.par_fix.copy(), True, False, mod.fdict["seed"]))
    except Exception:
        llike = math.nan
    try:
        lprior = float(mod.lprior(vector))
    except Exception:
        lprior = lprob - llike if math.isfinite(lprob) and math.isfinite(llike) else math.nan
    return {
        "lprob": lprob,
        "llike": llike,
        "lprior": lprior,
        "all_finite": math.isfinite(lprob) and math.isfinite(lprior) and (math.isfinite(llike) or math.isnan(llike)),
    }


def main() -> None:
    started = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    NODE_CARDS.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D112",
        "objective": "current-best consolidation and mean_l normalization preflight",
        "git_commit": subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False).stdout.strip(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "non_claims": [
            "deterministic_profile_only",
            "no_sampler_runtime",
            "no_source_yaml_or_model_edit",
            "no_posterior_convergence",
            "no_posterior_validity",
            "no_final_bgs_truth",
            "no_final_code_doc_gate_pass",
        ],
    }
    try:
        audit = source_artifact_audit()
        result["source_artifact_audit"] = audit
        if audit["missing"]:
            result["verdict"] = "D112_BLOCKED_SETUP_OR_NONFINITE_BASELINE"
            result["blocker"] = f"missing artifacts: {audit['missing']}"
            RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
            return
        d110 = read_json(D110_RESULT)
        d111 = read_json(D111_RESULT)
        result["d110_verdict"] = d110.get("verdict")
        result["d111_verdict"] = d111.get("verdict")
        if d110.get("verdict") != "D110_D107_CANDIDATE_STABLE_CURRENT_BEST_MECHANICS_SURFACE":
            raise RuntimeError(f"unexpected D110 verdict {d110.get('verdict')}")
        if d111.get("verdict") != "D111_MEAN_L_MEASUREMENT_CONTRACT_NODE_NOMINATED":
            raise RuntimeError(f"unexpected D111 verdict {d111.get('verdict')}")
        result["local_input_copy"] = copy_inputs()

        d91 = load_module(D91_RUNNER, "d112_d91_runner")
        d91.LOCAL_YAML = LOCAL_YAML
        d91.LOCAL_DATA = LOCAL_DATA
        d91.LOCAL_MODE = LOCAL_MODE
        d91.COMPAT_PATH = COMPAT_PATH
        d91.install_numba_cache_shim()
        d91.install_compat_shims()
        d91.install_pydsge_symbol_shim()
        write_tsv(COMPAT_PATH, d91.COMPAT_ROWS, ["shim", "status", "reason"])

        from pydsge import DSGE

        mod, loaded = d91.setup_model(DSGE)
        names = d91.prior_names(mod)
        vector, projection_rows, projection_complete, projection_missing = d91.mode_projection(mod, names)
        if not projection_complete:
            raise RuntimeError(f"missing projection values: {projection_missing}")
        if int(getattr(mod, "ndim")) != EXPECTED_NDIM or len(names) != EXPECTED_NDIM:
            raise RuntimeError(f"unexpected dimensions ndim={getattr(mod, 'ndim')} names={len(names)}")
        mean_l_idx = names.index("mean_l")
        baseline = components(mod, vector, names)
        setup_row = {
            "loaded_rows": int(getattr(loaded, "shape", [0])[0]) if getattr(loaded, "shape", None) else 0,
            "ndim": int(getattr(mod, "ndim")),
            "n_priors": len(names),
            "projection_complete": projection_complete,
            "projection_missing": ",".join(projection_missing),
            "mode_mean_l": float(vector[mean_l_idx]),
            "baseline_lprob": baseline["lprob"],
            "baseline_llike": baseline["llike"],
            "baseline_lprior": baseline["lprior"],
            "baseline_all_finite": baseline["all_finite"],
        }
        write_tsv(SETUP_TSV, [setup_row], list(setup_row.keys()))
        result["setup"] = setup_row
        if not baseline["all_finite"]:
            result["verdict"] = "D112_BLOCKED_SETUP_OR_NONFINITE_BASELINE"
            result["blocker"] = "baseline components nonfinite"
            result["wall_seconds"] = round(time.time() - started, 6)
            RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
            return

        profile_rows: list[dict[str, Any]] = []
        for value in sorted(set(PROFILE_VALUES + [float(vector[mean_l_idx])])):
            trial = vector.copy()
            trial[mean_l_idx] = value
            comp = components(mod, trial, names)
            profile_rows.append({
                "mean_l": value,
                "delta_from_mode_mean_l": value - float(vector[mean_l_idx]),
                "lprob": comp["lprob"],
                "llike": comp["llike"],
                "lprior": comp["lprior"],
                "delta_lprob_vs_mode": comp["lprob"] - baseline["lprob"],
                "delta_llike_vs_mode": comp["llike"] - baseline["llike"] if math.isfinite(comp["llike"]) and math.isfinite(baseline["llike"]) else math.nan,
                "delta_lprior_vs_mode": comp["lprior"] - baseline["lprior"],
                "all_finite": comp["all_finite"],
            })
        write_tsv(PROFILE_TSV, profile_rows, ["mean_l", "delta_from_mode_mean_l", "lprob", "llike", "lprior", "delta_lprob_vs_mode", "delta_llike_vs_mode", "delta_lprior_vs_mode", "all_finite"])
        zero_row = min(profile_rows, key=lambda row: abs(row["mean_l"]))
        best_row = max(profile_rows, key=lambda row: row["lprob"] if math.isfinite(row["lprob"]) else -math.inf)
        zero_delta = float(zero_row["delta_lprob_vs_mode"])
        if zero_delta >= -1.0:
            verdict = "D112_MEAN_L_ZERO_PROFILE_SUPPORTED_FOR_RUNTIME_SENSITIVITY"
            next_frontier = "D113_MEAN_L_ZERO_RUNTIME_SENSITIVITY_OR_CONSOLIDATION"
        elif best_row["mean_l"] != float(vector[mean_l_idx]) and best_row["lprob"] > baseline["lprob"] + 1.0:
            verdict = "D112_MEAN_L_PROFILE_INCONCLUSIVE_KEEP_WATCHED"
            next_frontier = "D113_MEAN_L_PROFILE_CURVATURE_LOCALIZATION"
        else:
            verdict = "D112_MEAN_L_ACTIVE_VALUE_SOURCE_REQUIRED_NO_FREEZE"
            next_frontier = "D113_NOMINAL_POLICY_OR_CURRENT_BEST_REPORT_CONSOLIDATION"
        decision = {
            "verdict": verdict,
            "next_frontier": next_frontier,
            "mode_mean_l": float(vector[mean_l_idx]),
            "zero_lprob": zero_row["lprob"],
            "zero_delta_lprob_vs_mode": zero_delta,
            "best_grid_mean_l": best_row["mean_l"],
            "best_grid_delta_lprob_vs_mode": best_row["delta_lprob_vs_mode"],
            "interpretation": "profile only; does not authorize source edit or final fixed-mean_l model",
        }
        write_tsv(DECISION_TSV, [decision], list(decision.keys()))
        result["profile"] = profile_rows
        result["decision"] = decision
        result["verdict"] = verdict
        result["next_frontier"] = next_frontier
        NODE_CARD.write_text(
            "# D112 Node 001: Mean-L Normalization Preflight\n\n"
            f"Verdict: `{verdict}`.\n\n"
            f"The D76/D110 projected mode has `mean_l={float(vector[mean_l_idx])}`. "
            f"The deterministic profile gives `mean_l=0` a log-probability delta "
            f"of `{zero_delta}` relative to the mode value. This is a preflight only: "
            "it can nominate a package-local runtime sensitivity, but it does not "
            "claim posterior validity or a final fixed-mean_l model.\n",
            encoding="utf-8",
        )
    except Exception as exc:  # noqa: BLE001
        fail_result(result, "d112", exc)
        result["verdict"] = "D112_BLOCKED_SETUP_OR_NONFINITE_BASELINE"
        result["next_frontier"] = "D112_REPAIR_BEFORE_NEXT_NODE"

    result["wall_seconds"] = round(time.time() - started, 6)
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
