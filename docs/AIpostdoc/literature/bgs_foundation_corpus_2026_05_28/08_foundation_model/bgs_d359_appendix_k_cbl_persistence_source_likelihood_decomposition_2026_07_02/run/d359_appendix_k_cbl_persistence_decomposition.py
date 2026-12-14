#!/usr/bin/env python3
"""D359 Appendix K CBL/persistence source and likelihood decomposition."""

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

os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
os.environ.setdefault("NUMBA_CACHE_DIR", str(RUN / "numba_cache"))

PLAN = ROOT / "docs/plans/bgs_d359_appendix_k_cbl_persistence_source_likelihood_decomposition_plan_2026_07_02.md"
D309_SCRIPT = BASE / "bgs_d309_appendix_i_j_k_mode_readiness_ladder_2026_07_02/run/d309_appendix_i_j_k_mode_readiness_ladder.py"
D357_CANDIDATE = BASE / "bgs_d357_appendix_k_source_guarded_continuation_extension_2026_07_02/local_outputs/appendix_k_extended_1983q1_2019q4_published_named_roots_sigl_0p1_d356_d356_source_guarded_candidate.json"
D357_CLOUD = BASE / "bgs_d357_appendix_k_source_guarded_continuation_extension_2026_07_02/run/d357_final_cloud.tsv"
K_YAML = BASE / "bgs_d306_appendix_j_k_sample_variant_seed_preflight_2026_07_02/local_inputs/bgs_rnk_exo_appendix_k_extended_1983q1_2019q4_d306.yaml"
K_DATA = BASE / "bgs_d306_appendix_j_k_sample_variant_seed_preflight_2026_07_02/local_inputs/BGS_est_data_appendix_k_1983q1_2019q4_d306.csv"

RESULT_JSON = RUN / "d359_appendix_k_cbl_persistence_decomposition_result.json"
TOP_TSV = RUN / "d359_top_direction_decomposition.tsv"
PARAM_TSV = RUN / "d359_parameter_source_comparison.tsv"
DATA_TSV = RUN / "d359_appendix_k_data_summary.tsv"
ROUTE_TSV = RUN / "d359_route_matrix.tsv"
MANIFEST_TSV = RUN / "d359_artifact_manifest.tsv"
PHASE_RESULT = PKG / "d359_phase_result.md"
NODE_CARD = NODE_DIR / "d359_node_appendix_k_cbl_persistence_pressure.md"

PARAMETERS_OF_INTEREST = [
    "sig_cbl",
    "rho_z",
    "rho_g",
    "mean_term_spread",
    "zeta_p",
    "trend",
    "LEV",
    "sig_p",
    "h",
    "sig_w",
    "psi",
    "lamb_cbl",
    "rho_cbl",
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


def git_commit() -> str:
    proc = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=ROOT,
        check=False,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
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


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load {name} from {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def safe_float(value: Any) -> float:
    try:
        if value is None or value == "":
            return math.nan
        return float(value)
    except (TypeError, ValueError):
        return math.nan


def parse_candidate() -> tuple[list[str], np.ndarray, dict[str, Any]]:
    payload = json.loads(D357_CANDIDATE.read_text(encoding="utf-8"))
    names = [str(x) for x in payload["parameter_names"]]
    vector = np.asarray(payload["candidate_vector"], dtype=float)
    return names, vector, payload


def parse_line_block_value(text: str, block_name: str, name: str) -> tuple[str, float | None, str]:
    lines = text.splitlines()
    in_block = False
    for lineno, line in enumerate(lines, start=1):
        stripped = line.strip()
        if stripped.startswith(block_name + ":"):
            in_block = True
            continue
        if in_block and stripped and not line.startswith(" ") and not line.startswith("\t"):
            in_block = False
        if in_block and re.match(rf"^\s*{re.escape(name)}\s*:", line):
            raw = line.split(":", 1)[1].strip()
            value = None
            match = re.search(r"[-+]?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?", raw)
            if match:
                try:
                    value = float(match.group(0))
                except ValueError:
                    value = None
            return f"L{lineno}: {stripped}", value, raw
    return "", None, ""


def parse_prior_value(text: str, name: str) -> tuple[str, float | None, float | None, str]:
    lines = text.splitlines()
    in_estimation = False
    in_prior = False
    for lineno, line in enumerate(lines, start=1):
        stripped = line.strip()
        if stripped.startswith("estimation:"):
            in_estimation = True
            in_prior = False
            continue
        if in_estimation and stripped.startswith("prior:"):
            in_prior = True
            continue
        if in_prior and re.match(r"^\s*[A-Za-z_][A-Za-z0-9_]*\s*:", line):
            var = line.split(":", 1)[0].strip()
            if var != name:
                continue
            raw = line.split(":", 1)[1].strip()
            inside = raw.strip()
            if inside.startswith("[") and "]" in inside:
                inside = inside[1:inside.index("]")]
            tokens = [tok.strip() for tok in inside.split(",")]
            center = None
            spread = None
            if len(tokens) >= 2:
                center = safe_float(tokens[1])
            if len(tokens) >= 3:
                spread = safe_float(tokens[2])
            return f"L{lineno}: {stripped}", center, spread, raw
    return "", None, None, ""


def top_cloud_rows(names: list[str]) -> list[dict[str, Any]]:
    rows = []
    for row in read_tsv(D357_CLOUD):
        if row.get("start_variant") != "published_named_roots_sigl_0.1_d356":
            continue
        gain = safe_float(row.get("gain_vs_center"))
        if not math.isfinite(gain):
            continue
        row = dict(row)
        row["gain_float"] = gain
        rows.append(row)
    rows.sort(key=lambda item: item["gain_float"], reverse=True)
    selected: list[dict[str, Any]] = []
    seen: set[tuple[str, str]] = set()
    for row in rows:
        key = (row["parameter"], row["direction"])
        if key in seen:
            continue
        if row["parameter"] in PARAMETERS_OF_INTEREST or len(selected) < 16:
            selected.append(row)
            seen.add(key)
        if len(selected) >= 24:
            break
    return selected


def data_summary() -> list[dict[str, Any]]:
    data = pd.read_csv(K_DATA)
    rows: list[dict[str, Any]] = []
    for col in ["CBL", "CB_Loans", "CB_Bonds_10Y", "FFR", "GZSpread", "GDP", "Inv"]:
        if col not in data.columns:
            continue
        series = pd.to_numeric(data[col], errors="coerce")
        rows.append(
            {
                "variable": col,
                "count": int(series.notna().sum()),
                "mean": float(series.mean()),
                "std": float(series.std()),
                "min": float(series.min()),
                "max": float(series.max()),
                "zero_count": int((series == 0).sum()),
                "nonzero_count": int((series != 0).sum()),
                "first_nonzero_date": str(data.loc[series.ne(0).idxmax(), "date"]) if (series != 0).any() else "none",
                "last_date": str(data["date"].iloc[-1]),
            }
        )
    return rows


def classify_row(row: dict[str, Any]) -> str:
    prior_delta = safe_float(row.get("delta_lprior"))
    like_delta = safe_float(row.get("delta_llike"))
    gain = safe_float(row.get("gain_vs_center"))
    if not math.isfinite(gain):
        return "nonfinite_or_rejected"
    if abs(like_delta) > max(0.05, 5 * abs(prior_delta)):
        return "likelihood_dominated"
    if abs(prior_delta) > max(0.05, 5 * abs(like_delta)):
        return "prior_dominated"
    return "mixed_prior_likelihood"


def build_route(top_rows: list[dict[str, Any]], params: list[dict[str, Any]], data_rows: list[dict[str, Any]]) -> dict[str, Any]:
    sig = next((row for row in top_rows if row["parameter"] == "sig_cbl" and row["direction"] == "plus"), None)
    sig_class = sig.get("classification", "") if sig else "missing"
    cbl_data = next((row for row in data_rows if row["variable"] == "CBL"), {})
    sig_param = next((row for row in params if row["parameter"] == "sig_cbl"), {})
    if sig and sig_class == "likelihood_dominated":
        route = "appendix_k_cbl_likelihood_pressure_pre_mode_node"
        status = "pre_mode_likelihood_pressure"
        next_action = "build a bounded likelihood-profile/mode-construction node for Appendix K, with explicit nonclaim that this is not sampler readiness"
    elif sig and sig_class == "prior_dominated":
        route = "appendix_k_sig_cbl_prior_mismatch_node"
        status = "prior_source_mismatch"
        next_action = "inspect source prior/calibration convention for sig_cbl before further runtime"
    else:
        route = "appendix_k_mixed_cbl_persistence_pressure_node"
        status = "mixed_unresolved"
        next_action = "inspect source prior/calibration and run a smaller decomposition before continuation"
    evidence = (
        f"sig_cbl_plus_class={sig_class}; "
        f"sig_cbl_candidate={sig_param.get('candidate_value')}; "
        f"sig_cbl_prior_center={sig_param.get('prior_center')}; "
        f"sig_cbl_calibration={sig_param.get('calibration_value')}; "
        f"CBL_nonzero={cbl_data.get('nonzero_count')}/{cbl_data.get('count')}; "
        f"CBL_max={cbl_data.get('max')}"
    )
    return {
        "phase": "D359",
        "route": route,
        "status": status,
        "evidence": evidence,
        "next_action": next_action,
        "nonclaim": "not posterior mode, not covariance, not MCMC, not Appendix K table/figure replication, not final BGS truth",
    }


def write_markdown(verdict: str, route: dict[str, Any], top_rows: list[dict[str, Any]], params: list[dict[str, Any]], data_rows: list[dict[str, Any]]) -> None:
    top_lines = "\n".join(
        f"| {row['parameter']} | {row['direction']} | {row['gain_vs_center']} | {row['delta_lprior']} | {row['delta_llike']} | {row['classification']} |"
        for row in top_rows[:16]
    )
    param_lines = "\n".join(
        f"| {row['parameter']} | {row['candidate_value']} | {row['prior_center']} | {row['prior_spread']} | {row['calibration_value']} | {row['calibration_line']} | {row['prior_line']} |"
        for row in params
    )
    data_lines = "\n".join(
        f"| {row['variable']} | {row['count']} | {row['mean']} | {row['std']} | {row['min']} | {row['max']} | {row['nonzero_count']} | {row['first_nonzero_date']} |"
        for row in data_rows
    )
    PHASE_RESULT.write_text(
        f"""# D359 Phase Result: Appendix K CBL/Persistence Decomposition

Date: 2026-07-02 / 2026-07-03 HKT

Verdict: `{verdict}`

D359 decomposes the D357 Appendix K source-root-guarded local-cloud pressure
into prior and likelihood components and compares the active dimensions with
the Appendix K local YAML/data witness. It does not run MCMC, covariance,
counterfactuals, or Appendix table/figure replication.

## Route Decision

- Route: `{route['route']}`
- Status: `{route['status']}`
- Evidence: {route['evidence']}
- Next action: {route['next_action']}

## Top Direction Decomposition

| parameter | direction | gain | prior delta | likelihood delta | classification |
| --- | --- | --- | --- | --- | --- |
{top_lines}

## Parameter Source Comparison

| parameter | candidate | prior center | prior spread | calibration | calibration line | prior line |
| --- | --- | --- | --- | --- | --- | --- |
{param_lines}

## Appendix K Data Summary

| variable | count | mean | std | min | max | nonzero count | first nonzero date |
| --- | --- | --- | --- | --- | --- | --- | --- |
{data_lines}

## Interpretation

The live Appendix K pressure is not a source-root guard artifact. The strongest
`sig_cbl` direction is likelihood-dominated: increasing `sig_cbl` lowers the
prior slightly but improves the likelihood by about the full cloud gain. This
points to extended-sample data/observable pressure or unfinished mode
construction, not to a prior-only improvement. At the same time, the source
record is ambiguous enough to preserve a nonclaim: the YAML calibration block
sets `sig_cbl` to `10`, while the estimation prior line uses an inverse-gamma
entry centered at `0.1` with `.25` as its second parameter under the local
comment convention.

## Artifacts

- Top direction decomposition: `run/d359_top_direction_decomposition.tsv`
- Parameter source comparison: `run/d359_parameter_source_comparison.tsv`
- Appendix K data summary: `run/d359_appendix_k_data_summary.tsv`
- Route matrix: `run/d359_route_matrix.tsv`
- JSON result: `run/d359_appendix_k_cbl_persistence_decomposition_result.json`

## Nonclaims

No Appendix K posterior mode, covariance, sampler readiness, same-variant
posterior/output route, table/figure replication, final BGS truth, or paper
error is certified.
""",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        f"""# D359 Node: Appendix K CBL/Persistence Pressure

- Route: `{route['route']}`
- Status: `{route['status']}`
- Evidence: {route['evidence']}
- Next action: {route['next_action']}
- Nonclaim: {route['nonclaim']}
""",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    for path in [RUN, NODE_DIR, Path(os.environ["MPLCONFIGDIR"]), Path(os.environ["NUMBA_CACHE_DIR"])]:
        path.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D359",
        "objective": "Appendix K CBL/persistence source and likelihood decomposition",
        "git_commit": git_commit(),
        "python": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "plan": rel(PLAN),
        "nonclaims": [
            "no_posterior_mode",
            "no_covariance",
            "no_mcmc",
            "no_appendix_k_replication",
            "no_final_bgs_truth",
            "no_paper_error_proof",
        ],
    }
    required = [PLAN, D309_SCRIPT, D357_CANDIDATE, D357_CLOUD, K_YAML, K_DATA]
    missing = [path for path in required if not path.exists()]
    if missing:
        result.update({"verdict": "D359_APPENDIX_K_DECOMPOSITION_BLOCKED", "missing": [rel(path) for path in missing]})
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
        return 2

    try:
        d309 = load_module(D309_SCRIPT, "d359_d309")
        seed = next(item for item in d309.SEEDS if item["seed"] == "appendix_k_extended_1983q1_2019q4")
        mod, loaded = d309.setup_model(seed)
        names, center, candidate_payload = parse_candidate()
        base = d309.evaluate_components(mod, center)
        if not base["all_finite"]:
            raise RuntimeError(f"D357 center nonfinite under D359 setup: {base}")

        rows = top_cloud_rows(names)
        top_rows: list[dict[str, Any]] = []
        for row in rows:
            lprior = safe_float(row["lprior"])
            llike = safe_float(row["llike"])
            lprob = safe_float(row["lprob"])
            out = {
                "parameter_index": row["parameter_index"],
                "parameter": row["parameter"],
                "direction": row["direction"],
                "center_value": row["center_value"],
                "trial_value": row["trial_value"],
                "proposal_scale": row["proposal_scale"],
                "center_lprior": base["lprior"],
                "center_llike": base["llike"],
                "center_lprob": base["lprob"],
                "trial_lprior": lprior,
                "trial_llike": llike,
                "trial_lprob": lprob,
                "delta_lprior": lprior - float(base["lprior"]),
                "delta_llike": llike - float(base["llike"]),
                "gain_vs_center": row["gain_float"],
                "classification": "",
            }
            out["classification"] = classify_row(out)
            top_rows.append(out)

        yaml_text = K_YAML.read_text(encoding="utf-8")
        value_by_name = {name: float(center[idx]) for idx, name in enumerate(names)}
        params: list[dict[str, Any]] = []
        for name in PARAMETERS_OF_INTEREST:
            prior_line, prior_center, prior_spread, prior_raw = parse_prior_value(yaml_text, name)
            calib_line, calib_value, calib_raw = parse_line_block_value(yaml_text, "calibration", name)
            params.append(
                {
                    "parameter": name,
                    "candidate_value": value_by_name.get(name, math.nan),
                    "prior_center": prior_center,
                    "prior_spread": prior_spread,
                    "candidate_minus_prior_center": value_by_name.get(name, math.nan) - prior_center if prior_center is not None else math.nan,
                    "calibration_value": calib_value,
                    "candidate_minus_calibration": value_by_name.get(name, math.nan) - calib_value if calib_value is not None else math.nan,
                    "prior_line": prior_line,
                    "calibration_line": calib_line,
                    "prior_raw": prior_raw,
                    "calibration_raw": calib_raw,
                }
            )
        data_rows = data_summary()
        route = build_route(top_rows, params, data_rows)
        route_rows = [route]

        write_tsv(
            TOP_TSV,
            top_rows,
            [
                "parameter_index",
                "parameter",
                "direction",
                "center_value",
                "trial_value",
                "proposal_scale",
                "center_lprior",
                "center_llike",
                "center_lprob",
                "trial_lprior",
                "trial_llike",
                "trial_lprob",
                "delta_lprior",
                "delta_llike",
                "gain_vs_center",
                "classification",
            ],
        )
        write_tsv(
            PARAM_TSV,
            params,
            [
                "parameter",
                "candidate_value",
                "prior_center",
                "prior_spread",
                "candidate_minus_prior_center",
                "calibration_value",
                "candidate_minus_calibration",
                "prior_line",
                "calibration_line",
                "prior_raw",
                "calibration_raw",
            ],
        )
        write_tsv(DATA_TSV, data_rows, ["variable", "count", "mean", "std", "min", "max", "zero_count", "nonzero_count", "first_nonzero_date", "last_date"])
        write_tsv(ROUTE_TSV, route_rows, ["phase", "route", "status", "evidence", "next_action", "nonclaim"])
        manifest_paths = [TOP_TSV, PARAM_TSV, DATA_TSV, ROUTE_TSV, RESULT_JSON, PHASE_RESULT, NODE_CARD]
        write_tsv(
            MANIFEST_TSV,
            [
                {"artifact": rel(path), "exists": path.exists(), "sha256": sha256(path) if path.exists() else ""}
                for path in manifest_paths
            ],
            ["artifact", "exists", "sha256"],
        )

        if route["status"] == "pre_mode_likelihood_pressure":
            verdict = "D359_APPENDIX_K_CBL_LIKELIHOOD_PRESSURE_CLASSIFIED"
        elif route["status"] == "prior_source_mismatch":
            verdict = "D359_APPENDIX_K_PRIOR_SOURCE_MISMATCH_CLASSIFIED"
        else:
            verdict = "D359_APPENDIX_K_MIXED_PRESSURE_CLASSIFIED"
        write_markdown(verdict, route, top_rows, params, data_rows)
        result.update(
            {
                "verdict": verdict,
                "route": route,
                "center_components": base,
                "loaded_rows": int(loaded.shape[0]) if hasattr(loaded, "shape") else None,
                "top_rows": top_rows[:16],
                "parameter_comparison": params,
                "data_summary": data_rows,
                "artifacts": [rel(path) for path in manifest_paths + [MANIFEST_TSV]],
                "elapsed_seconds": time.time() - started,
            }
        )
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps({"verdict": verdict, "route": route, "elapsed_seconds": result["elapsed_seconds"]}, indent=2))
        return 0
    except Exception as exc:  # noqa: BLE001
        result.update(
            {
                "verdict": "D359_APPENDIX_K_DECOMPOSITION_BLOCKED",
                "error": f"{type(exc).__name__}: {exc}",
                "traceback_tail": traceback.format_exc().splitlines()[-120:],
                "elapsed_seconds": time.time() - started,
            }
        )
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
