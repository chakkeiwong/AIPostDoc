#!/usr/bin/env python3
"""D404 bounded mode-readiness diagnostic for the Appendix L source-preferred candidate.

This script continues from D403. It checks the posterior-kernel components at
the prior-mean vector and probes one-step local perturbations for every
estimated parameter. It does not run an optimizer, posterior sampler, MCMC, or
published-table/figure replication.
"""

from __future__ import annotations

import csv
import hashlib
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
import pandas as pd


ROOT = Path(__file__).resolve().parents[7]
BASE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
LOCAL = PKG / "local_inputs"
NODE_DIR = PKG / "node_cards"

PLAN = ROOT / "docs/plans/bgs_d404_appendix_l_source_preferred_mode_readiness_plan_2026_07_04.md"
D91_RUNNER = BASE / "bgs_d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol_2026_06_26/run/d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol.py"
D403 = BASE / "bgs_d403_appendix_l_source_preferred_robustness_2026_07_04"
D403_RESULT = D403 / "run/d403_appendix_l_source_preferred_robustness_result.json"
D403_SELECTED = D403 / "local_inputs/d403_selected_d401_v2_forward_rp_qp.yaml"
D403_DATA = D403 / "local_inputs/BGS_est_data_d403.csv"

SELECTED_YAML = LOCAL / "d404_selected_d401_v2_forward_rp_qp.yaml"
DATA_PATH = LOCAL / "BGS_est_data_d404.csv"

RESULT_JSON = RUN / "d404_appendix_l_source_preferred_mode_readiness_result.json"
SUMMARY_TSV = RUN / "d404_mode_readiness_summary.tsv"
PROBE_TSV = RUN / "d404_local_prior_mean_probe_table.tsv"
APPENDIX_L_TSV = RUN / "d404_appendix_l_parameter_slice.tsv"
STOP_AUDIT_TSV = RUN / "d404_stop_audit.tsv"
MANIFEST_TSV = RUN / "d404_artifact_manifest.tsv"
COMPAT_TSV = RUN / "d404_compatibility_shim_report.tsv"
PHASE_RESULT = PKG / "d404_phase_result.md"
READOUT = PKG / "senior_pi_readout_d404.md"
NODE_CARD = NODE_DIR / "d404_node_001_source_preferred_mode_readiness.md"

APPENDIX_L_PARAMS = ["ppremium", "chi"]


def rel(path: Path | None) -> str:
    if path is None:
        return "none"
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


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load {name} from {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def git_commit() -> str:
    proc = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=str(ROOT),
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    return proc.stdout.strip() or "UNKNOWN"


def install_pydsge_shims() -> None:
    d91 = load_module(D91_RUNNER, "d404_d91_runner")
    d91.COMPAT_PATH = COMPAT_TSV
    d91.COMPAT_ROWS = []
    d91.install_numba_cache_shim()
    d91.install_compat_shims()
    d91.install_pydsge_symbol_shim()
    d91.write_compat_report()


def read_bgs_data(path: Path) -> pd.DataFrame:
    raw = pd.read_csv(path, sep=None, engine="python")
    raw_date = raw["date"].astype(str).str.strip()
    parsed = pd.to_datetime(raw_date, errors="coerce", dayfirst=True)
    quarter_mask = raw_date.str.fullmatch(r"\d{4}Q[1-4]", na=False)
    if quarter_mask.any():
        parsed.loc[quarter_mask] = pd.PeriodIndex(raw_date.loc[quarter_mask], freq="Q").to_timestamp(how="start")
    if parsed.isna().any():
        fallback = pd.to_datetime(raw_date, errors="coerce", dayfirst=False)
        parsed = parsed.fillna(fallback)
    future_mask = parsed.dt.year > 2026
    if future_mask.any():
        parsed.loc[future_mask] = parsed.loc[future_mask] - pd.DateOffset(years=100)
    if parsed.isna().any():
        raise RuntimeError(f"unparsed dates in {path}: {raw_date[parsed.isna()].head(5).tolist()}")
    raw = raw.copy()
    raw.index = pd.PeriodIndex(parsed.dt.to_period("Q"), freq="Q").to_timestamp(how="start")
    raw.index.name = "date"
    return raw.drop(columns=["date"])


def quarter_label(ts: pd.Timestamp) -> str:
    return f"{ts.year}Q{((ts.month - 1) // 3) + 1}"


def prior_block(text: str) -> str:
    return text.split("estimation:", 1)[1] if "estimation:" in text else ""


def parse_prior_means(text: str) -> dict[str, float]:
    means: dict[str, float] = {}
    for match in re.finditer(r"^\s*([A-Za-z_][A-Za-z0-9_]*)\s*:\s*\[([^\]]+)\]", prior_block(text), re.M):
        tokens = [token.strip() for token in match.group(2).split(",")]
        if len(tokens) >= 2:
            try:
                means[match.group(1)] = float(tokens[1])
            except ValueError:
                continue
    return means


def setup_model(yaml_path: Path, data_path: Path) -> tuple[Any, pd.DataFrame, np.ndarray]:
    install_pydsge_shims()
    from pydsge import DSGE

    mod = DSGE.read(str(yaml_path))
    data = read_bgs_data(data_path)
    zlb = float(mod.get_par("elb_level"))
    data = data.copy()
    data["FFR"] = np.maximum(data["FFR"], zlb)
    loaded = mod.load_data(data, start="1998Q1")
    mod.prep_estim(N=350, seed=0, verbose=False, linear=True)
    obs_cov = mod.create_obs_cov(1e-1)
    for obs in ["FFR", "CB_Bonds_10Y", "CB_Loans", "CBL"]:
        if obs in mod.observables:
            idx = mod.observables.index(obs)
            obs_cov[idx, idx] /= 1e1
    mod.filter.R = obs_cov
    return mod, loaded, obs_cov


def build_test_vector(yaml_path: Path, prior_names: list[str]) -> tuple[np.ndarray, list[str]]:
    means = parse_prior_means(yaml_path.read_text(encoding="utf-8"))
    missing = [name for name in prior_names if name not in means]
    vector = np.asarray([means.get(name, math.nan) for name in prior_names], dtype=float)
    return vector, missing


def bounds_for(mod: Any, ndim: int) -> list[tuple[float, float]]:
    raw = getattr(mod, "fdict", {}).get("prior_bounds", None)
    if raw is None:
        return [(-math.inf, math.inf)] * ndim
    arr = np.asarray(raw, dtype=float)
    if arr.shape == (2, ndim):
        return [(float(arr[0, i]), float(arr[1, i])) for i in range(ndim)]
    if arr.shape == (ndim, 2):
        return [(float(arr[i, 0]), float(arr[i, 1])) for i in range(ndim)]
    return [(-math.inf, math.inf)] * ndim


def local_step(value: float, lower: float, upper: float) -> float:
    if math.isfinite(lower) and math.isfinite(upper) and upper > lower:
        return max(1e-6, min(0.02 * (upper - lower), 0.25 * max(abs(value), 1.0)))
    return max(1e-4, 0.02 * max(abs(value), 1.0))


def clipped_perturb(base: np.ndarray, idx: int, sign: int, step: float, lower: float, upper: float) -> tuple[np.ndarray, float, str]:
    trial = base.copy()
    raw = float(base[idx] + sign * step)
    proposed = raw
    status = "raw"
    if math.isfinite(lower):
        proposed = max(proposed, lower + 1e-9)
    if math.isfinite(upper):
        proposed = min(proposed, upper - 1e-9)
    if proposed != raw:
        status = "clipped"
    if proposed == base[idx]:
        status = "no_movement_after_clipping"
    trial[idx] = proposed
    return trial, proposed, status


def evaluate_components(mod: Any, vector: np.ndarray) -> dict[str, Any]:
    out: dict[str, Any] = {"lprior": math.nan, "llike": math.nan, "lprob": math.nan, "all_finite": False, "error": ""}
    try:
        out["lprior"] = float(mod.lprior(vector))
    except Exception as exc:  # noqa: BLE001
        out["error"] += f"lprior {type(exc).__name__}: {exc}; "
    try:
        out["llike"] = float(mod.llike(vector, mod.par_fix.copy(), True, False, mod.fdict["seed"]))
    except Exception as exc:  # noqa: BLE001
        out["error"] += f"llike {type(exc).__name__}: {exc}; "
    try:
        out["lprob"] = float(mod.lprob(vector, linear=True, verbose=False, lprob_seed="set"))
    except Exception as exc:  # noqa: BLE001
        out["error"] += f"lprob {type(exc).__name__}: {exc}; "
    out["all_finite"] = bool(np.isfinite([out["lprior"], out["llike"], out["lprob"]]).all())
    return out


def probe_selected_candidate() -> tuple[dict[str, Any], list[dict[str, Any]], list[dict[str, Any]]]:
    summary: dict[str, Any] = {
        "candidate": "d401_v2_forward_rp_qp",
        "yaml": rel(SELECTED_YAML),
        "data": rel(DATA_PATH),
        "setup_status": "not_run",
        "mode_readiness_status": "not_run",
        "error": "",
        "traceback_tail": "",
    }
    probe_rows: list[dict[str, Any]] = []
    try:
        mod, loaded, obs_cov = setup_model(SELECTED_YAML, DATA_PATH)
        prior_names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
        observables = list(getattr(mod, "observables", []))
        vector, missing = build_test_vector(SELECTED_YAML, prior_names)
        eigvals = np.linalg.eigvalsh(np.asarray(obs_cov, dtype=float))
        summary.update(
            {
                "setup_status": "OK",
                "ndim": int(getattr(mod, "ndim", -1)),
                "n_priors": len(prior_names),
                "n_observables": len(observables),
                "observables": ",".join(observables),
                "loaded_rows": int(loaded.shape[0]) if hasattr(loaded, "shape") else 0,
                "missing_test_vector_priors": ",".join(missing),
                "test_vector_complete": not missing and bool(np.isfinite(vector).all()),
                "obs_cov_min_eig": float(np.min(eigvals)),
                "obs_cov_finite_positive": bool(np.all(np.isfinite(eigvals)) and np.min(eigvals) > 0),
            }
        )
        if hasattr(loaded, "index") and len(loaded.index) > 0:
            summary["loaded_start_quarter"] = quarter_label(pd.Timestamp(loaded.index.min()))
            summary["loaded_end_quarter"] = quarter_label(pd.Timestamp(loaded.index.max()))
        if missing or not np.isfinite(vector).all():
            summary["mode_readiness_status"] = "blocked_missing_seed_vector"
            return summary, probe_rows, []

        base = evaluate_components(mod, vector)
        summary.update(
            {
                "base_lprior": base["lprior"],
                "base_llike": base["llike"],
                "base_lprob": base["lprob"],
                "base_components_all_finite": base["all_finite"],
                "base_error": base["error"],
            }
        )
        if not base["all_finite"]:
            summary["mode_readiness_status"] = "blocked_nonfinite_base_kernel"
            return summary, probe_rows, []

        bounds = bounds_for(mod, len(prior_names))
        finite_probe_count = 0
        total_probe_count = 0
        dimension_with_finite_side = 0
        failing_dimensions: list[str] = []
        appendix_l_missing = [name for name in APPENDIX_L_PARAMS if name not in prior_names]
        best_lprob = float(base["lprob"])
        best_dimension = "base"
        best_direction = "base"
        for idx, name in enumerate(prior_names):
            lower, upper = bounds[idx]
            step = local_step(float(vector[idx]), lower, upper)
            dim_finite = False
            for direction, sign in [("minus", -1), ("plus", 1)]:
                trial, trial_value, move_status = clipped_perturb(vector, idx, sign, step, lower, upper)
                comp = evaluate_components(mod, trial)
                total_probe_count += 1
                if comp["all_finite"]:
                    finite_probe_count += 1
                    dim_finite = True
                    if comp["lprob"] > best_lprob:
                        best_lprob = float(comp["lprob"])
                        best_dimension = name
                        best_direction = direction
                probe_rows.append(
                    {
                        "candidate": "d401_v2_forward_rp_qp",
                        "parameter_index": idx,
                        "parameter": name,
                        "is_appendix_l_parameter": name in APPENDIX_L_PARAMS,
                        "direction": direction,
                        "base_value": float(vector[idx]),
                        "trial_value": trial_value,
                        "step": step,
                        "lower_bound": lower,
                        "upper_bound": upper,
                        "move_status": move_status,
                        "lprior": comp["lprior"],
                        "llike": comp["llike"],
                        "lprob": comp["lprob"],
                        "all_finite": comp["all_finite"],
                        "lprob_minus_base": float(comp["lprob"]) - float(base["lprob"]) if comp["all_finite"] else "",
                        "error": comp["error"],
                    }
                )
            if dim_finite:
                dimension_with_finite_side += 1
            else:
                failing_dimensions.append(name)

        finite_rate = finite_probe_count / total_probe_count if total_probe_count else 0.0
        dimension_rate = dimension_with_finite_side / len(prior_names) if prior_names else 0.0
        appendix_l_rows = [row for row in probe_rows if row["parameter"] in APPENDIX_L_PARAMS]
        appendix_l_failing = []
        for name in APPENDIX_L_PARAMS:
            rows = [row for row in appendix_l_rows if row["parameter"] == name]
            if not rows or not any(bool(row["all_finite"]) for row in rows):
                appendix_l_failing.append(name)

        if appendix_l_missing or appendix_l_failing:
            status = "blocked_appendix_l_local_geometry"
        elif dimension_rate == 1.0 and finite_rate >= 0.95:
            status = "mode_frontier_ready_candidate"
        elif dimension_rate == 1.0:
            status = "directionally_partial_mode_frontier_candidate"
        elif finite_rate > 0.0:
            status = "local_geometry_partial_repair_required"
        else:
            status = "blocked_local_geometry"

        summary.update(
            {
                "probe_count": total_probe_count,
                "finite_probe_count": finite_probe_count,
                "finite_probe_rate": finite_rate,
                "dimension_with_finite_side": dimension_with_finite_side,
                "dimension_count": len(prior_names),
                "dimension_finite_side_rate": dimension_rate,
                "first_failing_dimensions": ",".join(failing_dimensions[:20]),
                "failing_dimension_count": len(failing_dimensions),
                "appendix_l_missing": ",".join(appendix_l_missing),
                "appendix_l_failing": ",".join(appendix_l_failing),
                "appendix_l_finite_probe_count": sum(1 for row in appendix_l_rows if bool(row["all_finite"])),
                "appendix_l_probe_count": len(appendix_l_rows),
                "best_lprob": best_lprob,
                "best_lprob_minus_base": best_lprob - float(base["lprob"]),
                "best_dimension": best_dimension,
                "best_direction": best_direction,
                "mode_readiness_status": status,
            }
        )
        return summary, probe_rows, appendix_l_rows
    except Exception as exc:  # noqa: BLE001
        summary["setup_status"] = "ERROR"
        summary["mode_readiness_status"] = "blocked_setup_error"
        summary["error"] = f"{type(exc).__name__}: {exc}"
        summary["traceback_tail"] = "\n".join(traceback.format_exc().splitlines()[-80:])
        return summary, probe_rows, []


def determine_verdict(summary: dict[str, Any]) -> tuple[str, str]:
    status = str(summary.get("mode_readiness_status", "unknown"))
    if status == "mode_frontier_ready_candidate":
        return (
            "D404_APPENDIX_L_SOURCE_PREFERRED_MODE_READINESS_PASS_D405_NOMINATED",
            "D405 bounded source-preferred mode-candidate construction plan for Appendix L candidate",
        )
    if status == "directionally_partial_mode_frontier_candidate":
        return (
            "D404_APPENDIX_L_SOURCE_PREFERRED_DIRECTIONAL_PARTIAL_D405_REPAIR_NOMINATED",
            "D405 localize directional finite failures before any mode-candidate construction",
        )
    if status in {"local_geometry_partial_repair_required", "blocked_appendix_l_local_geometry"}:
        return (
            "D404_APPENDIX_L_SOURCE_PREFERRED_MODE_READINESS_PARTIAL_REPAIR_REQUIRED",
            "D405 source-backed local geometry repair for failing prior dimensions before mode work",
        )
    return (
        "D404_APPENDIX_L_SOURCE_PREFERRED_MODE_READINESS_BLOCKED",
        "D405 setup/base-kernel repair before any mode/readiness frontier",
    )


def build_stop_audit(next_frontier: str) -> list[dict[str, Any]]:
    return [
        {
            "audit_question": "active_goal_final_gates_pass",
            "answer": "no",
            "evidence": "D404 is bounded mode-readiness only; final code/report gates are not passed",
        },
        {
            "audit_question": "declared_time_or_budget_frontier_exhausted",
            "answer": "no",
            "evidence": "D404 is a short bounded diagnostic within the active multi-phase goal",
        },
        {
            "audit_question": "every_safe_next_frontier_has_true_blocker_certificate",
            "answer": "no",
            "evidence": next_frontier,
        },
        {
            "audit_question": "senior_pi_decision_or_permission_boundary_crossed",
            "answer": "no",
            "evidence": "D405 can at least patch/review a bounded next subplan before any optimizer/posterior boundary",
        },
        {
            "audit_question": "environment_prevents_all_independent_safe_work",
            "answer": "no",
            "evidence": "D404 package-local pydsge diagnostic ran or localized a concrete setup blocker",
        },
    ]


def write_markdown(result: dict[str, Any], summary: dict[str, Any], next_frontier: str) -> None:
    verdict = str(result["verdict"])
    PHASE_RESULT.write_text(
        f"""# D404 Appendix L Source-Preferred Mode/Readiness Result

Date: 2026-07-04 HKT

Verdict:

```text
{verdict}
```

D404 evaluated the D402/D403 source-preferred Appendix L candidate
`d401_v2_forward_rp_qp` at the prior-mean vector and ran bounded one-sided
local perturbations for every estimated parameter.

Primary numerical status:

```text
mode_readiness_status = {summary.get("mode_readiness_status")}
base_lprior = {summary.get("base_lprior")}
base_llike = {summary.get("base_llike")}
base_lprob = {summary.get("base_lprob")}
finite_probe_count = {summary.get("finite_probe_count")}/{summary.get("probe_count")}
dimension_with_finite_side = {summary.get("dimension_with_finite_side")}/{summary.get("dimension_count")}
appendix_l_finite_probe_count = {summary.get("appendix_l_finite_probe_count")}/{summary.get("appendix_l_probe_count")}
best_dimension = {summary.get("best_dimension")}
best_direction = {summary.get("best_direction")}
best_lprob_minus_base = {summary.get("best_lprob_minus_base")}
first_failing_dimensions = {summary.get("first_failing_dimensions") or "none"}
```

Primary diagnostics:

```text
run/d404_mode_readiness_summary.tsv
run/d404_local_prior_mean_probe_table.tsv
run/d404_appendix_l_parameter_slice.tsv
run/d404_stop_audit.tsv
run/d404_appendix_l_source_preferred_mode_readiness_result.json
```

Next frontier: {next_frontier}.

Stop audit: D404 is not overall BGS committee-submission completion. The active
goal final gates are not passed, and a safe next frontier is named.

Nonclaims: D404 does not establish posterior convergence, a mode estimate,
MCMC readiness, exact Appendix L author implementation, Table L.8 replication,
Figure L.16--L.17 replication, paper error, or final BGS committee-submission
completion.
""",
        encoding="utf-8",
    )
    READOUT.write_text(
        f"""# Senior-PI Readout: D404 Appendix L

Verdict: `{verdict}`.

D404 is useful because it asks whether the source-preferred Appendix L candidate
has finite local posterior-kernel mechanics around the prior-mean vector before
we spend effort on a reviewed mode or sampler frontier. It remains a
pre-posterior diagnostic.

Next scientifically legitimate step: {next_frontier}.

This is a phase result, not overall BGS goal completion.
""",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        f"""# D404 Node 001: Source-Preferred Appendix L Mode Readiness

Hypothesis: the D402/D403 source-preferred Appendix L candidate can survive a
bounded full-prior local-neighborhood probe at the prior-mean vector.

Result: `{verdict}`.

Evidence: `run/d404_mode_readiness_summary.tsv`,
`run/d404_local_prior_mean_probe_table.tsv`, and
`run/d404_appendix_l_parameter_slice.tsv`.

Next frontier: {next_frontier}.
""",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    LOCAL.mkdir(parents=True, exist_ok=True)
    NODE_DIR.mkdir(parents=True, exist_ok=True)

    result: dict[str, Any] = {
        "phase": "D404",
        "objective": "Appendix L source-preferred bounded mode/readiness diagnostic",
        "git_commit": git_commit(),
        "python": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "plan": rel(PLAN),
        "source_preferred_candidate": "d401_v2_forward_rp_qp",
        "nonclaims": [
            "no_posterior_convergence",
            "no_mode_estimate",
            "no_mcmc",
            "no_table_l8_replication",
            "no_figure_l16_l17_replication",
            "no_exact_author_code_claim",
            "no_paper_error_claim",
            "no_final_bgs_committee_submission_completion",
        ],
    }
    required = [PLAN, D91_RUNNER, D403_RESULT, D403_SELECTED, D403_DATA]
    missing = [path for path in required if not path.exists()]
    if missing:
        next_frontier = "D405 missing-input repair before mode/readiness work"
        result.update(
            {
                "verdict": "D404_APPENDIX_L_SOURCE_PREFERRED_MODE_READINESS_BLOCKED_MISSING_INPUTS",
                "blocker": "missing_required_inputs",
                "missing": [rel(path) for path in missing],
                "next_frontier": next_frontier,
                "wall_time_seconds": round(time.time() - started, 6),
            }
        )
        write_tsv(STOP_AUDIT_TSV, build_stop_audit(next_frontier), ["audit_question", "answer", "evidence"])
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
        return 1

    shutil.copy2(D403_SELECTED, SELECTED_YAML)
    shutil.copy2(D403_DATA, DATA_PATH)

    summary, probes, appendix_l_rows = probe_selected_candidate()
    verdict, next_frontier = determine_verdict(summary)
    stop_rows = build_stop_audit(next_frontier)

    write_tsv(
        SUMMARY_TSV,
        [summary],
        [
            "candidate",
            "setup_status",
            "mode_readiness_status",
            "ndim",
            "n_priors",
            "n_observables",
            "observables",
            "loaded_rows",
            "loaded_start_quarter",
            "loaded_end_quarter",
            "missing_test_vector_priors",
            "test_vector_complete",
            "obs_cov_min_eig",
            "obs_cov_finite_positive",
            "base_lprior",
            "base_llike",
            "base_lprob",
            "base_components_all_finite",
            "probe_count",
            "finite_probe_count",
            "finite_probe_rate",
            "dimension_with_finite_side",
            "dimension_count",
            "dimension_finite_side_rate",
            "failing_dimension_count",
            "first_failing_dimensions",
            "appendix_l_missing",
            "appendix_l_failing",
            "appendix_l_finite_probe_count",
            "appendix_l_probe_count",
            "best_lprob",
            "best_lprob_minus_base",
            "best_dimension",
            "best_direction",
            "error",
            "base_error",
            "yaml",
            "data",
        ],
    )
    write_tsv(
        PROBE_TSV,
        probes,
        [
            "candidate",
            "parameter_index",
            "parameter",
            "is_appendix_l_parameter",
            "direction",
            "base_value",
            "trial_value",
            "step",
            "lower_bound",
            "upper_bound",
            "move_status",
            "lprior",
            "llike",
            "lprob",
            "all_finite",
            "lprob_minus_base",
            "error",
        ],
    )
    write_tsv(
        APPENDIX_L_TSV,
        appendix_l_rows,
        [
            "candidate",
            "parameter_index",
            "parameter",
            "is_appendix_l_parameter",
            "direction",
            "base_value",
            "trial_value",
            "step",
            "lower_bound",
            "upper_bound",
            "move_status",
            "lprior",
            "llike",
            "lprob",
            "all_finite",
            "lprob_minus_base",
            "error",
        ],
    )
    write_tsv(STOP_AUDIT_TSV, stop_rows, ["audit_question", "answer", "evidence"])

    artifact_paths = [
        PLAN,
        D403_RESULT,
        D403_SELECTED,
        D403_DATA,
        SELECTED_YAML,
        DATA_PATH,
        SUMMARY_TSV,
        PROBE_TSV,
        APPENDIX_L_TSV,
        STOP_AUDIT_TSV,
        COMPAT_TSV,
        RESULT_JSON,
        PHASE_RESULT,
        READOUT,
        NODE_CARD,
    ]
    manifest = [
        {
            "artifact": path.name,
            "path": rel(path),
            "exists": path.exists(),
            "sha256": sha256(path) if path.exists() else "",
            "bytes": path.stat().st_size if path.exists() else 0,
        }
        for path in artifact_paths
    ]
    write_tsv(MANIFEST_TSV, manifest, ["artifact", "path", "exists", "sha256", "bytes"])

    result.update(
        {
            "verdict": verdict,
            "summary": summary,
            "summary_table": rel(SUMMARY_TSV),
            "probe_table": rel(PROBE_TSV),
            "appendix_l_table": rel(APPENDIX_L_TSV),
            "stop_audit": rel(STOP_AUDIT_TSV),
            "artifact_manifest": rel(MANIFEST_TSV),
            "phase_result": rel(PHASE_RESULT),
            "senior_readout": rel(READOUT),
            "next_frontier": next_frontier,
            "wall_time_seconds": round(time.time() - started, 6),
        }
    )
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    write_markdown(result, summary, next_frontier)
    print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
    return 0 if str(summary.get("mode_readiness_status", "")).endswith("candidate") else 2


if __name__ == "__main__":
    raise SystemExit(main())
