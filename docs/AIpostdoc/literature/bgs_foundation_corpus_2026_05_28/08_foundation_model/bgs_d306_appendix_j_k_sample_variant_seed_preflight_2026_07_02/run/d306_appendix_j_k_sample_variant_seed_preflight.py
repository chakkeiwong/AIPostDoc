#!/usr/bin/env python3
"""D306 Appendix J/K sample-variant seed preflight.

This bounded diagnostic builds package-local Appendix J and K pydsge seeds and
tests parse/setup/data-window/finite-probability mechanics only.

No MCMC, posterior mode optimization, table replication, figure replication,
OBC validation, structural effect-size validation, or paper-error claim is
made here.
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
CODE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources"
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
LOCAL = PKG / "local_inputs"
LOGS = RUN / "logs"
NODE_DIR = PKG / "node_cards"

PLAN = ROOT / "docs/plans/bgs_d306_appendix_j_k_sample_variant_seed_preflight_plan_2026_07_02.md"
D91_RUNNER = BASE / "bgs_d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol_2026_06_26/run/d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol.py"
D304_MATRIX = BASE / "bgs_d304_appendix_i_l_same_object_constructibility_2026_07_02/run/d304_appendix_i_l_constructibility_matrix.tsv"
D305_RESULT = BASE / "bgs_d305_appendix_i_endogenous_qe_source_seed_preflight_2026_07_02/run/d305_appendix_i_endogenous_qe_source_seed_result.json"
SOURCE_YAML = CODE / "bgs_rnk_exo.yaml"
SOURCE_DATA = CODE / "BGS_est_data.csv"
APPENDIX_TEXT = BASE / "bgs_d266_published_results_graph_table_replication_dossier_2026_06_30/extracted_official_text/res_appendix_published_text.txt"

J_Q2_YAML = LOCAL / "bgs_rnk_exo_appendix_j_precrisis_1983q1_2008q2_d306.yaml"
J_Q2_DATA = LOCAL / "BGS_est_data_appendix_j_1983q1_2008q2_d306.csv"
J_Q3_YAML = LOCAL / "bgs_rnk_exo_appendix_j_precrisis_1983q1_2008q3_d306.yaml"
J_Q3_DATA = LOCAL / "BGS_est_data_appendix_j_1983q1_2008q3_d306.csv"
K_YAML = LOCAL / "bgs_rnk_exo_appendix_k_extended_1983q1_2019q4_d306.yaml"
K_DATA = LOCAL / "BGS_est_data_appendix_k_1983q1_2019q4_d306.csv"

RESULT_JSON = RUN / "d306_appendix_j_k_sample_variant_seed_result.json"
ROUTE_MATRIX = RUN / "d306_appendix_j_k_seed_route_matrix.tsv"
SEED_SUMMARY = RUN / "d306_seed_summary.tsv"
PATCH_TSV = RUN / "d306_appendix_j_k_patch_matrix.tsv"
MANIFEST_TSV = RUN / "d306_artifact_manifest.tsv"
PHASE_RESULT = PKG / "d306_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d306.md"
NODE_CARD = NODE_DIR / "d306_node_001_appendix_j_k_seed_preflight.md"

EXPECTED_J_OBSERVABLES = ["GDP", "Cons", "Inv", "Lab", "Infl", "Wage", "FFR", "GZSpread"]
EXPECTED_K_OBSERVABLES = [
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


def window_data(source: Path, out: Path, start: str, end: str, drop_columns: list[str]) -> dict[str, Any]:
    data = read_bgs_data(source)
    q = data.index.to_period("Q")
    selected = data.loc[(q >= pd.Period(start)) & (q <= pd.Period(end))].copy()
    dropped = [col for col in drop_columns if col in selected.columns]
    selected = selected.drop(columns=dropped)
    selected_out = selected.copy()
    selected_out.insert(0, "date", [quarter_label(pd.Timestamp(idx)) for idx in selected.index])
    selected_out.to_csv(out, index=False)
    return {
        "path": rel(out),
        "sha256": sha256(out),
        "rows": int(selected.shape[0]),
        "start": str(selected.index.min().to_period("Q")) if len(selected) else "none",
        "end": str(selected.index.max().to_period("Q")) if len(selected) else "none",
        "dropped_columns": dropped,
    }


def prior_block(text: str) -> str:
    if "estimation:" not in text:
        return ""
    return text.split("estimation:", 1)[1]


def parse_prior_means(text: str) -> dict[str, float]:
    means: dict[str, float] = {}
    for match in re.finditer(r"^\s*([A-Za-z_][A-Za-z0-9_]*)\s*:\s*\[([^\]]+)\]", prior_block(text), re.M):
        name = match.group(1)
        tokens = [token.strip() for token in match.group(2).split(",")]
        if len(tokens) >= 2:
            try:
                means[name] = float(tokens[1])
            except ValueError:
                continue
    return means


def replace_exact(text: str, old: str, new: str, label: str, rows: list[dict[str, Any]], seed: str) -> str:
    count = text.count(old)
    if count != 1:
        raise RuntimeError(f"{seed}: {label}: expected exactly one occurrence, found {count}")
    rows.append({"seed": seed, "object": label, "action": "replace", "old": old.strip(), "new": new.strip(), "status": "patched"})
    return text.replace(old, new)


def set_parameter(text: str, name: str, value: str, rows: list[dict[str, Any]], seed: str, reason: str) -> str:
    pattern = re.compile(rf"^(\s*{re.escape(name)}\s*:\s*)([-+0-9.eE]+)(.*)$", re.M)
    match = pattern.search(text)
    if match is None:
        raise RuntimeError(f"{seed}: missing parameter line {name}")
    old = match.group(0)
    new = f"{match.group(1)}{value}{match.group(3)}"
    rows.append({"seed": seed, "object": f"parameter:{name}", "action": "set", "old": old.strip(), "new": new.strip(), "status": reason})
    return text[: match.start()] + new + text[match.end() :]


def remove_yaml_lines(text: str, patterns: list[tuple[str, str]], rows: list[dict[str, Any]], seed: str, scope: str) -> str:
    lines = text.splitlines()
    kept: list[str] = []
    in_estimation_prior = False
    for line in lines:
        if re.match(r"^estimation:\s*$", line):
            in_estimation_prior = False
        elif re.match(r"^\s*prior:\s*$", line) and kept and any(prev.startswith("estimation:") for prev in kept[-3:]):
            in_estimation_prior = True
        elif in_estimation_prior and re.match(r"^\S", line):
            in_estimation_prior = False

        removed = False
        for label, pattern in patterns:
            if scope == "prior_only" and not in_estimation_prior:
                continue
            if re.match(pattern, line):
                rows.append({"seed": seed, "object": label, "action": "remove_line", "old": line.strip(), "new": "", "status": f"patched_{scope}"})
                removed = True
                break
        if not removed:
            kept.append(line)
    return "\n".join(kept) + "\n"


def patch_appendix_j_yaml(text: str, seed: str) -> tuple[str, list[dict[str, Any]]]:
    rows: list[dict[str, Any]] = []
    text = replace_exact(
        text,
        "    ~ (LAMB_K-NU_K)*KB_Y*(q+kb) - KB_Y*nu_k*NU_K + KB_Y*LAMB_K*lamb_k = QB*BB_Y*((NU_B-lamb_b)*(qb + bb) + nu_b*NU_B) + NU_N*N_Y*(nu_n +n) + (lamb_cbl+NU_CBL)*cbl",
        "    ~ (LAMB_K-NU_K)*KB_Y*(q+kb) - KB_Y*nu_k*NU_K + KB_Y*LAMB_K*lamb_k = QB*BB_Y*((NU_B-lamb_b)*(qb + bb) + nu_b*NU_B) + NU_N*N_Y*(nu_n +n) # D306 Appendix J: no central-bank liquidity provision",
        "equation:cbl_incentive_term",
        rows,
        seed,
    )
    text = replace_exact(
        text,
        "    ~ n*N_Y = theta/gamma*(RK*KB_Y*rk +(RK-R)*KB_Y*(q(-1) + kb(-1)) + RB*QB*BB_Y*rb + (RB-R)*QB*BB_Y*(qb(-1) + bb(-1)) + (R-RCBL)/Y*cbl(-1) - R*D_Y*rd(-1)+ n(-1)*R*N_Y) + nn*N_N",
        "    ~ n*N_Y = theta/gamma*(RK*KB_Y*rk +(RK-R)*KB_Y*(q(-1) + kb(-1)) + RB*QB*BB_Y*rb + (RB-R)*QB*BB_Y*(qb(-1) + bb(-1)) - R*D_Y*rd(-1)+ n(-1)*R*N_Y) + nn*N_N # D306 Appendix J: no lagged CBL cashflow",
        "equation:cbl_cashflow_term",
        rows,
        seed,
    )
    text = replace_exact(
        text,
        "    ~ cbl          = rho_cbl*cbl(-1) + e_cbl # central bank liquidity injection",
        "    ~ cbl          = 0 # D306 Appendix J: central-bank liquidity provision not considered",
        "equation:cbl_state",
        rows,
        seed,
    )
    text = replace_exact(
        text,
        "    ~ qe_all    = eps_qe_b_GDP + eps_qe_k_GDP + cbl",
        "    ~ qe_all    = eps_qe_b_GDP + eps_qe_k_GDP # D306 Appendix J: no CBL component",
        "equation:qe_all",
        rows,
        seed,
    )
    text = replace_exact(
        text,
        "    NU_CBL  : betabar*theta*rho_cbl*(MU*lamb_cbl+OM*R)/(1-betabar*theta*rho_cbl*(1+MU)) #shadow value of central bank liquidities ",
        "    NU_CBL  : 0 # D306 Appendix J: no central-bank liquidity provision",
        "parafunc:NU_CBL",
        rows,
        seed,
    )
    for name, value, reason in [
        ("lamb_cbl", "0", "Appendix J excludes lambda_cbl from estimation"),
        ("rho_cbl", "0", "Appendix J no CBL process"),
        ("sig_cbl", "0", "Appendix J no CBL shock"),
        ("rootb1", "0.95", "Appendix J fixed purchase root1"),
        ("rootb2", "0.85", "Appendix J fixed purchase root2"),
        ("rootk1", "0.95", "Appendix J fixed purchase root1"),
        ("rootk2", "0.85", "Appendix J fixed purchase root2"),
    ]:
        text = set_parameter(text, name, value, rows, seed, reason)

    observable_patterns = [
        ("observable:CB_Bonds_10Y", r"^\s*CB_Bonds_10Y\s*:"),
        ("observable:CBL", r"^\s*CBL\s*:"),
        ("observable:CB_Loans", r"^\s*CB_Loans\s*:"),
    ]
    text = remove_yaml_lines(text, observable_patterns, rows, seed, "all_sections")

    prior_patterns = [
        ("prior:rho_cbl", r"^\s*rho_cbl\s*:"),
        ("prior:rootb1", r"^\s*rootb1\s*:"),
        ("prior:rootb2", r"^\s*rootb2\s*:"),
        ("prior:rootk1", r"^\s*rootk1\s*:"),
        ("prior:rootk2", r"^\s*rootk2\s*:"),
        ("prior:sig_cbl", r"^\s*sig_cbl\s*:"),
        ("prior:sig_qe_b", r"^\s*sig_qe_b\s*:"),
        ("prior:sig_qe_k", r"^\s*sig_qe_k\s*:"),
        ("prior:lamb_cbl", r"^\s*lamb_cbl\s*:"),
    ]
    text = remove_yaml_lines(text, prior_patterns, rows, seed, "prior_only")
    covariance_patterns = [("covariance:e_cbl", r"^\s*e_cbl\s*:")]
    text = remove_yaml_lines(text, covariance_patterns, rows, seed, "all_sections")
    return text, rows


def prepare_inputs() -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    LOCAL.mkdir(parents=True, exist_ok=True)
    patch_rows: list[dict[str, Any]] = []
    data_rows: list[dict[str, Any]] = []
    source_text = SOURCE_YAML.read_text(encoding="utf-8")

    j_text, rows = patch_appendix_j_yaml(source_text, "appendix_j_1983q1_2008q2")
    patch_rows.extend(rows)
    J_Q2_YAML.write_text(j_text, encoding="utf-8")
    shutil.copy2(J_Q2_YAML, J_Q3_YAML)
    patch_rows.extend({**row, "seed": "appendix_j_1983q1_2008q3"} for row in rows)

    data_rows.append({"seed": "appendix_j_1983q1_2008q2", **window_data(SOURCE_DATA, J_Q2_DATA, "1983Q1", "2008Q2", ["CB_Bonds_10Y", "CBL", "CB_Loans"])})
    data_rows.append({"seed": "appendix_j_1983q1_2008q3", **window_data(SOURCE_DATA, J_Q3_DATA, "1983Q1", "2008Q3", ["CB_Bonds_10Y", "CBL", "CB_Loans"])})

    shutil.copy2(SOURCE_YAML, K_YAML)
    data_rows.append({"seed": "appendix_k_1983q1_2019q4", **window_data(SOURCE_DATA, K_DATA, "1983Q1", "2019Q4", [])})
    return patch_rows, data_rows


def install_pydsge_shims() -> None:
    d91 = load_module(D91_RUNNER, "d306_d91_runner")
    d91.COMPAT_PATH = RUN / "d306_compatibility_shim_report.tsv"
    d91.COMPAT_ROWS = []
    d91.install_numba_cache_shim()
    d91.install_compat_shims()
    d91.install_pydsge_symbol_shim()
    d91.write_compat_report()


def setup_model(yaml_path: Path, data_path: Path, start: str, end: str) -> tuple[Any, pd.DataFrame]:
    install_pydsge_shims()
    from pydsge import DSGE

    mod = DSGE.read(str(yaml_path))
    data = read_bgs_data(data_path)
    zlb = float(mod.get_par("elb_level"))
    data = data.copy()
    data["FFR"] = np.maximum(data["FFR"], zlb)
    loaded = mod.load_data(data, start=start, end=end)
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


def evaluate_seed(seed: str, yaml_path: Path, data_path: Path, start_ts: str, end_ts: str, expected_observables: list[str]) -> dict[str, Any]:
    out: dict[str, Any] = {
        "seed": seed,
        "yaml": rel(yaml_path),
        "data": rel(data_path),
        "setup_status": "not_run",
        "finite_status": "not_run",
        "error": "",
        "traceback_tail": [],
    }
    try:
        mod, loaded = setup_model(yaml_path, data_path, start_ts, end_ts)
        prior_names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
        out.update(
            {
                "setup_status": "OK",
                "ndim": int(getattr(mod, "ndim", -1)),
                "n_priors": len(prior_names),
                "prior_names": prior_names,
                "observables": list(getattr(mod, "observables", [])),
                "n_observables": len(getattr(mod, "observables", [])),
                "observable_gate_pass": list(getattr(mod, "observables", [])) == expected_observables,
                "loaded_rows": int(loaded.shape[0]) if hasattr(loaded, "shape") else 0,
            }
        )
        if hasattr(loaded, "index") and len(loaded.index) > 0:
            out["loaded_start_quarter"] = quarter_label(pd.Timestamp(loaded.index.min()))
            out["loaded_end_quarter"] = quarter_label(pd.Timestamp(loaded.index.max()))
        vector, missing = build_test_vector(yaml_path, prior_names)
        out["missing_test_vector_priors"] = missing
        out["test_vector_complete"] = not missing and bool(np.isfinite(vector).all())
        if out["test_vector_complete"]:
            out["lprior"] = float(mod.lprior(vector))
            out["llike"] = float(mod.llike(vector, mod.par_fix.copy(), True, False, mod.fdict["seed"]))
            out["lprob"] = float(mod.lprob(vector, linear=True, verbose=False, lprob_seed="set"))
            out["components_all_finite"] = bool(np.isfinite([out["lprior"], out["llike"], out["lprob"]]).all())
            out["finite_status"] = "OK" if out["components_all_finite"] else "NONFINITE"
        else:
            out["finite_status"] = "BLOCKED_MISSING_TEST_VECTOR_PRIORS"
            out["components_all_finite"] = False
    except Exception as exc:  # noqa: BLE001
        out["setup_status"] = "ERROR"
        out["finite_status"] = "not_run"
        out["error"] = f"{type(exc).__name__}: {exc}"
        out["traceback_tail"] = traceback.format_exc().splitlines()[-60:]
    return out


def appendix_source_anchors() -> dict[str, Any]:
    text = APPENDIX_TEXT.read_text(encoding="utf-8", errors="replace") if APPENDIX_TEXT.exists() else ""
    return {
        "appendix_text_exists": APPENDIX_TEXT.exists(),
        "appendix_text_sha256": sha256(APPENDIX_TEXT) if APPENDIX_TEXT.exists() else "",
        "has_appendix_j": "Appendix J" in text,
        "has_appendix_k": "Appendix K" in text,
        "has_j_tables": "Table J.4" in text and "Table J.5" in text,
        "has_k_tables": "Table K.6" in text and "Table K.7" in text,
        "has_j_2008q3_prose": "2008:III" in text,
        "has_j_2008q2_table_label": "1983:I to 2008:II" in text,
        "has_k_1983_2019": "1983:I to 2019:IV" in text,
        "has_j_balance_sheet_removal_text": "remove the three shock processes" in text and "observables from the estimation" in text,
    }


def build_route_rows(results: list[dict[str, Any]], source: dict[str, Any]) -> list[dict[str, Any]]:
    by_seed = {row["seed"]: row for row in results}
    rows = [
        {
            "gate": "official_appendix_j_k_source_anchor",
            "status": "pass" if source["has_appendix_j"] and source["has_appendix_k"] and source["has_j_tables"] and source["has_k_tables"] else "blocked",
            "evidence": "official appendix text contains Appendix J/K prose, table anchors, and sample windows",
            "nonclaim": "source anchors do not provide posterior/output objects",
            "next_action": "use source anchors only to justify local seed construction",
        },
        {
            "gate": "appendix_j_2008q2_seed",
            "status": by_seed["appendix_j_1983q1_2008q2"].get("finite_status") if by_seed["appendix_j_1983q1_2008q2"].get("setup_status") == "OK" else by_seed["appendix_j_1983q1_2008q2"].get("setup_status"),
            "evidence": f"rows={by_seed['appendix_j_1983q1_2008q2'].get('loaded_rows')} priors={by_seed['appendix_j_1983q1_2008q2'].get('n_priors')} lprob={by_seed['appendix_j_1983q1_2008q2'].get('lprob')} error={by_seed['appendix_j_1983q1_2008q2'].get('error', '')}",
            "nonclaim": "finite setup is not Appendix J posterior/table/figure replication",
            "next_action": "if accepted, preserve as table-label endpoint seed before posterior frontier",
        },
        {
            "gate": "appendix_j_2008q3_seed",
            "status": by_seed["appendix_j_1983q1_2008q3"].get("finite_status") if by_seed["appendix_j_1983q1_2008q3"].get("setup_status") == "OK" else by_seed["appendix_j_1983q1_2008q3"].get("setup_status"),
            "evidence": f"rows={by_seed['appendix_j_1983q1_2008q3'].get('loaded_rows')} priors={by_seed['appendix_j_1983q1_2008q3'].get('n_priors')} lprob={by_seed['appendix_j_1983q1_2008q3'].get('lprob')} error={by_seed['appendix_j_1983q1_2008q3'].get('error', '')}",
            "nonclaim": "finite setup is not Appendix J posterior/table/figure replication",
            "next_action": "if accepted, preserve as prose endpoint seed before posterior frontier",
        },
        {
            "gate": "appendix_k_extended_seed",
            "status": by_seed["appendix_k_1983q1_2019q4"].get("finite_status") if by_seed["appendix_k_1983q1_2019q4"].get("setup_status") == "OK" else by_seed["appendix_k_1983q1_2019q4"].get("setup_status"),
            "evidence": f"rows={by_seed['appendix_k_1983q1_2019q4'].get('loaded_rows')} priors={by_seed['appendix_k_1983q1_2019q4'].get('n_priors')} lprob={by_seed['appendix_k_1983q1_2019q4'].get('lprob')} error={by_seed['appendix_k_1983q1_2019q4'].get('error', '')}",
            "nonclaim": "finite setup is not Appendix K posterior/table/figure replication",
            "next_action": "if accepted, plan bounded mode/posterior frontier separately",
        },
    ]
    return rows


def write_markdown(verdict: str, results: list[dict[str, Any]], route: list[dict[str, Any]], data_rows: list[dict[str, Any]]) -> None:
    route_lines = "\n".join(
        f"| {row['gate']} | {row['status']} | {row['evidence']} | {row['nonclaim']} | {row['next_action']} |"
        for row in route
    )
    summary_lines = "\n".join(
        f"- `{row['seed']}`: setup `{row.get('setup_status')}`, finite `{row.get('finite_status')}`, rows `{row.get('loaded_rows')}`, priors `{row.get('n_priors')}`, observables `{','.join(row.get('observables', []))}`."
        for row in results
    )
    data_lines = "\n".join(
        f"- `{row['seed']}` data: `{row['start']}`--`{row['end']}`, rows `{row['rows']}`, dropped columns `{','.join(row.get('dropped_columns', [])) or 'none'}`."
        for row in data_rows
    )
    PHASE_RESULT.write_text(
        f"""# D306 Phase Result: Appendix J/K Sample-Variant Seeds

Date: 2026-07-02

Verdict: `{verdict}`

D306 tests the next locally constructible Appendix I--L routes after Appendix
I's endogenous-QE source seed. Appendix J is treated as a stricter source
variant than the older no-CBL robustness branch: the official appendix says the
Fed balance-sheet shock processes and their observables are removed from the
estimation, while the purchase-process roots are fixed for later IRF work.
The pre-crisis end-date ambiguity is preserved by testing both the table-label
endpoint, 1983Q1--2008Q2, and the prose endpoint, 1983Q1--2008Q3. Appendix K
is tested as the benchmark model on the extended 1983Q1--2019Q4 sample.

## Seed Results

{summary_lines}

## Data Windows

{data_lines}

## Route Matrix

| gate | status | evidence | nonclaim | next action |
| --- | --- | --- | --- | --- |
{route_lines}

These are not posterior results. They do not reproduce Appendix J/K parameter
tables, IRFs, or counterfactual figures. They only determine whether the J/K
routes have package-local pydsge seeds that can support a later bounded
mode/posterior plan.
""",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        f"""# Senior-PI Readout: D306 Appendix J/K Seeds

D306 verdict: `{verdict}`.

The Appendix I--L blocker is now sharper. Appendix I has a finite
endogenous-QE seed from D305. D306 tests whether Appendix J's pre-crisis
no-balance-sheet-observable estimation route and Appendix K's extended-sample
benchmark route can also be made into finite package-local pydsge seeds.

Even if all D306 seeds pass, the committee claim remains conservative: no
Appendix J/K posterior, table, IRF, counterfactual, or same-object published
output route has been reproduced.
""",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        f"""# D306 Node 001: Appendix J/K Seed Preflight

- Node type: source-backed sample/variant runtime seed.
- Verdict: `{verdict}`.
- J endpoints: 1983Q1--2008Q2 and 1983Q1--2008Q3.
- K endpoint: 1983Q1--2019Q4.
- Nonclaim: no Appendix J/K posterior, table, figure, OBC, effect-size, or
  paper-error claim.
""",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    LOCAL.mkdir(parents=True, exist_ok=True)
    LOGS.mkdir(parents=True, exist_ok=True)
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D306",
        "objective": "Appendix J/K sample-variant parse/setup/finite-probability seed preflight",
        "git_commit": git_commit(),
        "python": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "plan": rel(PLAN),
        "nonclaims": [
            "no_appendix_j_k_posterior",
            "no_appendix_j_k_table_replication",
            "no_appendix_j_k_figure_replication",
            "no_same_object_appendix_j_k_published_output_route",
            "no_structural_qe_effect_size_validation",
            "no_paper_error_claim",
            "no_mcmc_or_unbounded_optimization",
        ],
    }
    missing = [path for path in [PLAN, D91_RUNNER, D304_MATRIX, D305_RESULT, SOURCE_YAML, SOURCE_DATA, APPENDIX_TEXT] if not path.exists()]
    if missing:
        result.update({"verdict": "D306_APPENDIX_J_K_SEED_PREFLIGHT_BLOCKED", "blocker": "missing_required_inputs", "missing": [rel(path) for path in missing]})
        result["wall_time_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
        return 1

    source = appendix_source_anchors()
    patch_rows, data_rows = prepare_inputs()
    write_tsv(PATCH_TSV, patch_rows, ["seed", "object", "action", "old", "new", "status"])
    seed_specs = [
        ("appendix_j_1983q1_2008q2", J_Q2_YAML, J_Q2_DATA, "1983-01-01", "2008-04-01", EXPECTED_J_OBSERVABLES),
        ("appendix_j_1983q1_2008q3", J_Q3_YAML, J_Q3_DATA, "1983-01-01", "2008-07-01", EXPECTED_J_OBSERVABLES),
        ("appendix_k_1983q1_2019q4", K_YAML, K_DATA, "1983-01-01", "2019-10-01", EXPECTED_K_OBSERVABLES),
    ]
    seed_results = [evaluate_seed(*spec) for spec in seed_specs]
    write_tsv(
        SEED_SUMMARY,
        seed_results,
        ["seed", "setup_status", "finite_status", "ndim", "n_priors", "n_observables", "observable_gate_pass", "loaded_rows", "loaded_start_quarter", "loaded_end_quarter", "lprior", "llike", "lprob", "components_all_finite", "error"],
    )
    route = build_route_rows(seed_results, source)
    write_tsv(ROUTE_MATRIX, route, ["gate", "status", "evidence", "nonclaim", "next_action"])
    pass_count = sum(1 for row in seed_results if row.get("setup_status") == "OK" and row.get("finite_status") == "OK" and row.get("observable_gate_pass"))
    if pass_count == len(seed_results):
        verdict = "D306_APPENDIX_J_K_SEED_PREFLIGHT_PASS"
    elif pass_count > 0:
        verdict = "D306_APPENDIX_J_K_PARTIAL_SEED_PREFLIGHT"
    else:
        verdict = "D306_APPENDIX_J_K_SEED_PREFLIGHT_BLOCKED"

    write_markdown(verdict, seed_results, route, data_rows)
    artifact_paths = [
        PLAN,
        SOURCE_YAML,
        SOURCE_DATA,
        APPENDIX_TEXT,
        D304_MATRIX,
        D305_RESULT,
        J_Q2_YAML,
        J_Q2_DATA,
        J_Q3_YAML,
        J_Q3_DATA,
        K_YAML,
        K_DATA,
        PATCH_TSV,
        SEED_SUMMARY,
        ROUTE_MATRIX,
        PHASE_RESULT,
        SENIOR_READOUT,
    ]
    manifest_rows = [
        {
            "artifact": path.name,
            "path": rel(path),
            "exists": path.exists(),
            "sha256": sha256(path) if path.exists() else "",
            "bytes": path.stat().st_size if path.exists() else 0,
        }
        for path in artifact_paths
    ]
    write_tsv(MANIFEST_TSV, manifest_rows, ["artifact", "path", "exists", "sha256", "bytes"])
    result.update(
        {
            "verdict": verdict,
            "pass_count": pass_count,
            "seed_count": len(seed_results),
            "source_anchors": source,
            "data_windows": data_rows,
            "seed_results": seed_results,
            "route_matrix": rel(ROUTE_MATRIX),
            "artifact_manifest": rel(MANIFEST_TSV),
            "phase_result": rel(PHASE_RESULT),
            "senior_readout": rel(SENIOR_READOUT),
            "next_frontier": "bounded Appendix J/K mode/posterior preflight plan only if seed result supports it",
            "wall_time_seconds": round(time.time() - started, 6),
        }
    )
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
    return 0 if pass_count > 0 else 2


if __name__ == "__main__":
    raise SystemExit(main())
