#!/usr/bin/env python3
"""D309 Appendix I/J/K bounded mode-readiness ladder.

This diagnostic moves D305/D308/D306 finite seeds one bounded step forward by
checking local posterior-kernel regularity around the prior-mean seed. It does
not run MCMC, perform unbounded mode optimization, or reproduce published
appendix tables/figures.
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
NODE_DIR = PKG / "node_cards"

PLAN = ROOT / "docs/plans/bgs_d309_appendix_i_j_k_mode_readiness_ladder_plan_2026_07_02.md"
D91_RUNNER = BASE / "bgs_d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol_2026_06_26/run/d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol.py"
D305_RESULT = BASE / "bgs_d305_appendix_i_endogenous_qe_source_seed_preflight_2026_07_02/run/d305_appendix_i_endogenous_qe_source_seed_result.json"
D306_RESULT = BASE / "bgs_d306_appendix_j_k_sample_variant_seed_preflight_2026_07_02/run/d306_appendix_j_k_sample_variant_seed_result.json"
D308_RESULT = BASE / "bgs_d308_appendix_j_strict_prior_scope_repair_2026_07_02/run/d308_appendix_j_strict_prior_scope_repair_result.json"

I_YAML = BASE / "bgs_d305_appendix_i_endogenous_qe_source_seed_preflight_2026_07_02/local_inputs/bgs_rnk_exo_appendix_i_endogenous_qe_d305_source_seed.yaml"
I_DATA = BASE / "bgs_d305_appendix_i_endogenous_qe_source_seed_preflight_2026_07_02/local_inputs/BGS_est_data_d305_source_copy.csv"
J_Q2_YAML = BASE / "bgs_d308_appendix_j_strict_prior_scope_repair_2026_07_02/local_inputs/bgs_rnk_exo_appendix_j_strict_1983q1_2008q2_d308.yaml"
J_Q2_DATA = BASE / "bgs_d308_appendix_j_strict_prior_scope_repair_2026_07_02/local_inputs/BGS_est_data_appendix_j_1983q1_2008q2_d308.csv"
J_Q3_YAML = BASE / "bgs_d308_appendix_j_strict_prior_scope_repair_2026_07_02/local_inputs/bgs_rnk_exo_appendix_j_strict_1983q1_2008q3_d308.yaml"
J_Q3_DATA = BASE / "bgs_d308_appendix_j_strict_prior_scope_repair_2026_07_02/local_inputs/BGS_est_data_appendix_j_1983q1_2008q3_d308.csv"
K_YAML = BASE / "bgs_d306_appendix_j_k_sample_variant_seed_preflight_2026_07_02/local_inputs/bgs_rnk_exo_appendix_k_extended_1983q1_2019q4_d306.yaml"
K_DATA = BASE / "bgs_d306_appendix_j_k_sample_variant_seed_preflight_2026_07_02/local_inputs/BGS_est_data_appendix_k_1983q1_2019q4_d306.csv"

RESULT_JSON = RUN / "d309_appendix_i_j_k_mode_readiness_result.json"
SEED_TSV = RUN / "d309_seed_mode_readiness_summary.tsv"
PROBE_TSV = RUN / "d309_local_neighborhood_probe_table.tsv"
ROUTE_TSV = RUN / "d309_appendix_i_j_k_mode_readiness_route_matrix.tsv"
MANIFEST_TSV = RUN / "d309_artifact_manifest.tsv"
PHASE_RESULT = PKG / "d309_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d309.md"
NODE_CARD = NODE_DIR / "d309_node_001_appendix_i_j_k_mode_readiness.md"

EXPECTED_IK_OBSERVABLES = [
    "GDP",
    "Cons",
    "Inv",
    "Lab",
    "Infl",
    "Wage",
    "FFR",
    "CB_Bonds_10Y",
    "CBL",
    "CB_Loans",
    "GZSpread",
]
EXPECTED_J_OBSERVABLES = ["GDP", "Cons", "Inv", "Lab", "Infl", "Wage", "FFR", "GZSpread"]

SEEDS = [
    {
        "seed": "appendix_i_endogenous_qe_source_seed",
        "appendix": "I",
        "yaml": I_YAML,
        "data": I_DATA,
        "start": "1998-01-01",
        "end": "2019-10-01",
        "expected_observables": EXPECTED_IK_OBSERVABLES,
        "source_phase": "D305",
    },
    {
        "seed": "appendix_j_strict_1983q1_2008q2",
        "appendix": "J",
        "yaml": J_Q2_YAML,
        "data": J_Q2_DATA,
        "start": "1983-01-01",
        "end": "2008-04-01",
        "expected_observables": EXPECTED_J_OBSERVABLES,
        "source_phase": "D308",
    },
    {
        "seed": "appendix_j_strict_1983q1_2008q3",
        "appendix": "J",
        "yaml": J_Q3_YAML,
        "data": J_Q3_DATA,
        "start": "1983-01-01",
        "end": "2008-07-01",
        "expected_observables": EXPECTED_J_OBSERVABLES,
        "source_phase": "D308",
    },
    {
        "seed": "appendix_k_extended_1983q1_2019q4",
        "appendix": "K",
        "yaml": K_YAML,
        "data": K_DATA,
        "start": "1983-01-01",
        "end": "2019-10-01",
        "expected_observables": EXPECTED_IK_OBSERVABLES,
        "source_phase": "D306",
    },
]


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


def install_pydsge_shims() -> None:
    d91 = load_module(D91_RUNNER, "d309_d91_runner")
    d91.COMPAT_PATH = RUN / "d309_compatibility_shim_report.tsv"
    d91.COMPAT_ROWS = []
    d91.install_numba_cache_shim()
    d91.install_compat_shims()
    d91.install_pydsge_symbol_shim()
    d91.write_compat_report()


def setup_model(seed: dict[str, Any]) -> tuple[Any, pd.DataFrame]:
    install_pydsge_shims()
    from pydsge import DSGE

    mod = DSGE.read(str(seed["yaml"]))
    data = read_bgs_data(seed["data"])
    zlb = float(mod.get_par("elb_level"))
    data = data.copy()
    data["FFR"] = np.maximum(data["FFR"], zlb)
    loaded = mod.load_data(data, start=seed["start"], end=seed["end"])
    mod.prep_estim(N=350, seed=0, verbose=False, linear=True)
    obs_cov = mod.create_obs_cov(1e-1)
    for obs in ["FFR", "CB_Bonds_10Y", "CB_Loans", "CBL"]:
        if obs in mod.observables:
            idx = mod.observables.index(obs)
            obs_cov[idx, idx] /= 1e1
    mod.filter.R = obs_cov
    return mod, loaded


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
    proposed = float(base[idx] + sign * step)
    status = "raw"
    if math.isfinite(lower):
        proposed = max(proposed, lower + 1e-9)
        status = "clipped" if proposed != base[idx] + sign * step else status
    if math.isfinite(upper):
        proposed = min(proposed, upper - 1e-9)
        status = "clipped" if proposed != base[idx] + sign * step else status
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


def probe_seed(seed: dict[str, Any]) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    summary: dict[str, Any] = {
        "seed": seed["seed"],
        "appendix": seed["appendix"],
        "source_phase": seed["source_phase"],
        "yaml": rel(seed["yaml"]),
        "data": rel(seed["data"]),
        "setup_status": "not_run",
        "mode_readiness_status": "not_run",
        "error": "",
        "traceback_tail": [],
    }
    probe_rows: list[dict[str, Any]] = []
    try:
        mod, loaded = setup_model(seed)
        prior_names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
        observables = list(getattr(mod, "observables", []))
        vector, missing = build_test_vector(seed["yaml"], prior_names)
        summary.update(
            {
                "setup_status": "OK",
                "ndim": int(getattr(mod, "ndim", -1)),
                "n_priors": len(prior_names),
                "n_observables": len(observables),
                "observables": ",".join(observables),
                "observable_gate_pass": observables == seed["expected_observables"],
                "loaded_rows": int(loaded.shape[0]) if hasattr(loaded, "shape") else 0,
                "missing_test_vector_priors": ",".join(missing),
                "test_vector_complete": not missing and bool(np.isfinite(vector).all()),
            }
        )
        if hasattr(loaded, "index") and len(loaded.index) > 0:
            summary["loaded_start_quarter"] = quarter_label(pd.Timestamp(loaded.index.min()))
            summary["loaded_end_quarter"] = quarter_label(pd.Timestamp(loaded.index.max()))
        if missing or not np.isfinite(vector).all():
            summary["mode_readiness_status"] = "blocked_missing_seed_vector"
            return summary, probe_rows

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
            return summary, probe_rows

        bounds = bounds_for(mod, len(prior_names))
        finite_probe_count = 0
        total_probe_count = 0
        dimension_with_finite_side = 0
        failing_dimensions: list[str] = []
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
                        "seed": seed["seed"],
                        "appendix": seed["appendix"],
                        "parameter_index": idx,
                        "parameter": name,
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
                        "error": comp["error"],
                    }
                )
            if dim_finite:
                dimension_with_finite_side += 1
            else:
                failing_dimensions.append(name)

        finite_rate = finite_probe_count / total_probe_count if total_probe_count else 0.0
        dimension_rate = dimension_with_finite_side / len(prior_names) if prior_names else 0.0
        if finite_rate >= 0.95 and dimension_rate == 1.0 and summary["observable_gate_pass"]:
            status = "mode_ready_candidate"
        elif finite_rate > 0.0 and dimension_rate > 0.0:
            status = "local_geometry_partial"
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
                "first_failing_dimensions": ",".join(failing_dimensions[:10]),
                "failing_dimension_count": len(failing_dimensions),
                "best_lprob": best_lprob,
                "best_lprob_minus_base": best_lprob - float(base["lprob"]),
                "best_dimension": best_dimension,
                "best_direction": best_direction,
                "mode_readiness_status": status,
            }
        )
    except Exception as exc:  # noqa: BLE001
        summary["setup_status"] = "ERROR"
        summary["mode_readiness_status"] = "blocked_setup_error"
        summary["error"] = f"{type(exc).__name__}: {exc}"
        summary["traceback_tail"] = traceback.format_exc().splitlines()[-80:]
    return summary, probe_rows


def build_route_rows(summaries: list[dict[str, Any]]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for row in summaries:
        status = row.get("mode_readiness_status", "unknown")
        rows.append(
            {
                "gate": row["seed"],
                "status": status,
                "evidence": (
                    f"setup={row.get('setup_status')} observables={row.get('observable_gate_pass')} "
                    f"base_finite={row.get('base_components_all_finite')} "
                    f"finite_probe_rate={row.get('finite_probe_rate')} "
                    f"dimension_rate={row.get('dimension_finite_side_rate')} "
                    f"failing_dims={row.get('first_failing_dimensions', '')} "
                    f"error={row.get('error', '') or row.get('base_error', '')}"
                ),
                "committee_effect": "supports later bounded mode/posterior frontier" if status == "mode_ready_candidate" else "preserve exact blocker before mode/posterior frontier",
                "nonclaim": "not posterior, not mode convergence, not table/figure replication",
                "next_action": "later bounded mode/posterior plan only if committee target needs this appendix object",
            }
        )
    return rows


def write_markdown(verdict: str, summaries: list[dict[str, Any]], routes: list[dict[str, Any]]) -> None:
    summary_lines = "\n".join(
        f"- `{row['seed']}`: `{row.get('mode_readiness_status')}`, base lprob `{row.get('base_lprob')}`, finite probes `{row.get('finite_probe_count')}/{row.get('probe_count')}`, first failing dimensions `{row.get('first_failing_dimensions', '') or 'none'}`."
        for row in summaries
    )
    route_lines = "\n".join(
        f"| {row['gate']} | {row['status']} | {row['evidence']} | {row['committee_effect']} | {row['nonclaim']} |"
        for row in routes
    )
    PHASE_RESULT.write_text(
        f"""# D309 Phase Result: Appendix I/J/K Bounded Mode-Readiness Ladder

Date: 2026-07-02

Verdict: `{verdict}`

D309 starts from the already finite source-backed Appendix I, strict Appendix J,
and Appendix K seeds and asks a narrower question than posterior replication:
is the local pydsge posterior kernel around the prior-mean seed regular enough
to justify a later bounded mode or posterior frontier?

## Seed Results

{summary_lines}

## Route Matrix

| seed | status | evidence | committee effect | nonclaim |
| --- | --- | --- | --- | --- |
{route_lines}

This diagnostic does not run MCMC or reproduce Appendix I/J/K tables, figures,
or posterior summaries. It only upgrades or preserves the Appendix I/J/K
same-object route blocker at the mechanical mode-readiness layer.
""",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        f"""# Senior-PI Readout: D309 Appendix I/J/K Mode-Readiness

D309 verdict: `{verdict}`.

The useful committee distinction is mechanical. A `mode_ready_candidate` row
means the appendix seed survived bounded local-neighborhood checks and can be
considered for a later explicitly planned mode/posterior frontier. A partial or
blocked row remains a concrete pre-posterior blocker and should not be called
replication evidence.
""",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        f"""# D309 Node 001: Appendix I/J/K Mode-Readiness

- Node type: bounded local-geometry diagnostic.
- Verdict: `{verdict}`.
- Inputs: D305 Appendix I seed, D308 strict Appendix J seeds, D306 Appendix K seed.
- Nonclaim: no posterior, table, figure, OBC, structural effect-size, paper-error,
  or final full-BGS claim.
""",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D309",
        "objective": "Appendix I/J/K bounded mode-readiness ladder",
        "git_commit": git_commit(),
        "python": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "plan": rel(PLAN),
        "nonclaims": [
            "no_appendix_i_j_k_posterior",
            "no_appendix_i_j_k_table_replication",
            "no_appendix_i_j_k_figure_replication",
            "no_mcmc",
            "no_unbounded_optimization",
            "no_publication_grade_mode",
            "no_obc_validation",
            "no_structural_effect_size_validation",
            "no_paper_error_claim",
        ],
    }
    required = [PLAN, D91_RUNNER, D305_RESULT, D306_RESULT, D308_RESULT]
    for seed in SEEDS:
        required.extend([seed["yaml"], seed["data"]])
    missing = [path for path in required if not path.exists()]
    if missing:
        result.update({"verdict": "D309_APPENDIX_I_J_K_MODE_READINESS_BLOCKED", "blocker": "missing_required_inputs", "missing": [rel(path) for path in missing]})
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
        return 1

    summaries: list[dict[str, Any]] = []
    probes: list[dict[str, Any]] = []
    for seed in SEEDS:
        summary, probe_rows = probe_seed(seed)
        summaries.append(summary)
        probes.extend(probe_rows)
    routes = build_route_rows(summaries)
    ready_count = sum(1 for row in summaries if row.get("mode_readiness_status") == "mode_ready_candidate")
    if ready_count == len(summaries):
        verdict = "D309_APPENDIX_I_J_K_MODE_READINESS_PASS"
    elif ready_count > 0:
        verdict = "D309_APPENDIX_I_J_K_MODE_READINESS_PARTIAL"
    else:
        verdict = "D309_APPENDIX_I_J_K_MODE_READINESS_BLOCKED"

    write_tsv(
        SEED_TSV,
        summaries,
        [
            "seed",
            "appendix",
            "source_phase",
            "setup_status",
            "mode_readiness_status",
            "ndim",
            "n_priors",
            "n_observables",
            "observable_gate_pass",
            "loaded_rows",
            "loaded_start_quarter",
            "loaded_end_quarter",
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
            "best_lprob",
            "best_lprob_minus_base",
            "best_dimension",
            "best_direction",
            "error",
            "base_error",
        ],
    )
    write_tsv(
        PROBE_TSV,
        probes,
        [
            "seed",
            "appendix",
            "parameter_index",
            "parameter",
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
            "error",
        ],
    )
    write_tsv(ROUTE_TSV, routes, ["gate", "status", "evidence", "committee_effect", "nonclaim", "next_action"])
    write_markdown(verdict, summaries, routes)

    artifact_paths = [PLAN, D305_RESULT, D306_RESULT, D308_RESULT, SEED_TSV, PROBE_TSV, ROUTE_TSV, PHASE_RESULT, SENIOR_READOUT, NODE_CARD]
    artifact_paths.extend([seed["yaml"] for seed in SEEDS])
    artifact_paths.extend([seed["data"] for seed in SEEDS])
    manifest = [
        {"artifact": path.name, "path": rel(path), "exists": path.exists(), "sha256": sha256(path) if path.exists() else "", "bytes": path.stat().st_size if path.exists() else 0}
        for path in artifact_paths
    ]
    write_tsv(MANIFEST_TSV, manifest, ["artifact", "path", "exists", "sha256", "bytes"])
    result.update(
        {
            "verdict": verdict,
            "ready_count": ready_count,
            "seed_count": len(summaries),
            "seed_summaries": summaries,
            "route_matrix": rel(ROUTE_TSV),
            "seed_summary": rel(SEED_TSV),
            "probe_table": rel(PROBE_TSV),
            "artifact_manifest": rel(MANIFEST_TSV),
            "phase_result": rel(PHASE_RESULT),
            "senior_readout": rel(SENIOR_READOUT),
            "wall_time_seconds": round(time.time() - started, 6),
        }
    )
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
    return 0 if ready_count else 2


if __name__ == "__main__":
    raise SystemExit(main())
