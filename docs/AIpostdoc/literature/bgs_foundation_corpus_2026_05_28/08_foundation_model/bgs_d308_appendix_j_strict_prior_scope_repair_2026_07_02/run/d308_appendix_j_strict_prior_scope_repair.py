#!/usr/bin/env python3
"""D308 strict Appendix J prior-scope repair.

This bounded diagnostic repairs the D306 caveat: the J seeds were finite, but
the intended estimation-prior removals did not fully apply. D308 removes the
targeted prior rows robustly while preserving calibration/parameter lines and
then reruns parse/setup/finite-probability checks for the two Appendix J
endpoints.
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
NODE_DIR = PKG / "node_cards"

PLAN = ROOT / "docs/plans/bgs_d308_appendix_j_strict_prior_scope_repair_plan_2026_07_02.md"
D91_RUNNER = BASE / "bgs_d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol_2026_06_26/run/d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol.py"
SOURCE_YAML = CODE / "bgs_rnk_exo.yaml"
SOURCE_DATA = CODE / "BGS_est_data.csv"
APPENDIX_TEXT = BASE / "bgs_d266_published_results_graph_table_replication_dossier_2026_06_30/extracted_official_text/res_appendix_published_text.txt"
D306_RESULT = BASE / "bgs_d306_appendix_j_k_sample_variant_seed_preflight_2026_07_02/run/d306_appendix_j_k_sample_variant_seed_result.json"

J_Q2_YAML = LOCAL / "bgs_rnk_exo_appendix_j_strict_1983q1_2008q2_d308.yaml"
J_Q3_YAML = LOCAL / "bgs_rnk_exo_appendix_j_strict_1983q1_2008q3_d308.yaml"
J_Q2_DATA = LOCAL / "BGS_est_data_appendix_j_1983q1_2008q2_d308.csv"
J_Q3_DATA = LOCAL / "BGS_est_data_appendix_j_1983q1_2008q3_d308.csv"

RESULT_JSON = RUN / "d308_appendix_j_strict_prior_scope_repair_result.json"
PATCH_TSV = RUN / "d308_appendix_j_patch_matrix.tsv"
SEED_TSV = RUN / "d308_appendix_j_seed_summary.tsv"
ROUTE_TSV = RUN / "d308_appendix_j_route_matrix.tsv"
MANIFEST_TSV = RUN / "d308_artifact_manifest.tsv"
PHASE_RESULT = PKG / "d308_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d308.md"
NODE_CARD = NODE_DIR / "d308_node_001_appendix_j_strict_prior_scope.md"

EXPECTED_J_OBSERVABLES = ["GDP", "Cons", "Inv", "Lab", "Infl", "Wage", "FFR", "GZSpread"]
REMOVED_PRIORS = ["rho_cbl", "rootb1", "rootb2", "rootk1", "rootk2", "sig_cbl", "sig_qe_b", "sig_qe_k", "lamb_cbl"]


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


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def git_commit() -> str:
    proc = subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False)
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
    raw = raw.copy()
    raw.index = pd.PeriodIndex(parsed.dt.to_period("Q"), freq="Q").to_timestamp(how="start")
    raw.index.name = "date"
    return raw.drop(columns=["date"])


def quarter_label(ts: pd.Timestamp) -> str:
    return f"{ts.year}Q{((ts.month - 1) // 3) + 1}"


def window_data(out: Path, start: str, end: str) -> dict[str, Any]:
    data = read_bgs_data(SOURCE_DATA)
    q = data.index.to_period("Q")
    selected = data.loc[(q >= pd.Period(start)) & (q <= pd.Period(end))].copy()
    dropped = [col for col in ["CB_Bonds_10Y", "CBL", "CB_Loans"] if col in selected.columns]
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


def remove_lines_anywhere(text: str, labels_patterns: list[tuple[str, str]], rows: list[dict[str, Any]], seed: str) -> str:
    kept = []
    for line in text.splitlines():
        matched = None
        for label, pattern in labels_patterns:
            if re.match(pattern, line):
                matched = label
                break
        if matched:
            rows.append({"seed": seed, "object": matched, "action": "remove_line", "old": line.strip(), "new": "", "status": "patched_all_sections"})
        else:
            kept.append(line)
    return "\n".join(kept) + "\n"


def remove_estimation_prior_rows(text: str, prior_names: list[str], rows: list[dict[str, Any]], seed: str) -> str:
    lines = text.splitlines()
    kept: list[str] = []
    in_estimation = False
    estimation_indent = 0
    in_prior = False
    prior_indent = 0
    removed_names: set[str] = set()
    patterns = {name: re.compile(rf"^\s*{re.escape(name)}\s*:") for name in prior_names}
    for line in lines:
        stripped = line.strip()
        indent = len(line) - len(line.lstrip(" "))
        if re.match(r"^estimation:\s*$", line):
            in_estimation = True
            estimation_indent = indent
            in_prior = False
            kept.append(line)
            continue
        if in_estimation and stripped and indent <= estimation_indent and not line.startswith(" "):
            in_estimation = False
            in_prior = False
        if in_estimation and re.match(r"^\s*prior:\s*$", line):
            in_prior = True
            prior_indent = indent
            kept.append(line)
            continue
        if in_prior and stripped and indent <= prior_indent and not re.match(r"^\s*#", line):
            in_prior = False
        if in_prior:
            match_name = next((name for name, pattern in patterns.items() if pattern.match(line)), None)
            if match_name:
                removed_names.add(match_name)
                rows.append({"seed": seed, "object": f"prior:{match_name}", "action": "remove_line", "old": stripped, "new": "", "status": "patched_prior_only"})
                continue
        kept.append(line)
    for name in prior_names:
        if name not in removed_names:
            rows.append({"seed": seed, "object": f"prior:{name}", "action": "remove_line", "old": "", "new": "", "status": "not_found_in_prior_block"})
    return "\n".join(kept) + "\n"


def patch_appendix_j_yaml(text: str, seed: str) -> tuple[str, list[dict[str, Any]]]:
    rows: list[dict[str, Any]] = []
    text = replace_exact(
        text,
        "    ~ (LAMB_K-NU_K)*KB_Y*(q+kb) - KB_Y*nu_k*NU_K + KB_Y*LAMB_K*lamb_k = QB*BB_Y*((NU_B-lamb_b)*(qb + bb) + nu_b*NU_B) + NU_N*N_Y*(nu_n +n) + (lamb_cbl+NU_CBL)*cbl",
        "    ~ (LAMB_K-NU_K)*KB_Y*(q+kb) - KB_Y*nu_k*NU_K + KB_Y*LAMB_K*lamb_k = QB*BB_Y*((NU_B-lamb_b)*(qb + bb) + nu_b*NU_B) + NU_N*N_Y*(nu_n +n) # D308 Appendix J strict: no CBL term",
        "equation:cbl_incentive_term",
        rows,
        seed,
    )
    text = replace_exact(
        text,
        "    ~ n*N_Y = theta/gamma*(RK*KB_Y*rk +(RK-R)*KB_Y*(q(-1) + kb(-1)) + RB*QB*BB_Y*rb + (RB-R)*QB*BB_Y*(qb(-1) + bb(-1)) + (R-RCBL)/Y*cbl(-1) - R*D_Y*rd(-1)+ n(-1)*R*N_Y) + nn*N_N",
        "    ~ n*N_Y = theta/gamma*(RK*KB_Y*rk +(RK-R)*KB_Y*(q(-1) + kb(-1)) + RB*QB*BB_Y*rb + (RB-R)*QB*BB_Y*(qb(-1) + bb(-1)) - R*D_Y*rd(-1)+ n(-1)*R*N_Y) + nn*N_N # D308 Appendix J strict: no lagged CBL cashflow",
        "equation:cbl_cashflow_term",
        rows,
        seed,
    )
    text = replace_exact(text, "    ~ cbl          = rho_cbl*cbl(-1) + e_cbl # central bank liquidity injection", "    ~ cbl          = 0 # D308 Appendix J strict: CBL inactive", "equation:cbl_state", rows, seed)
    text = replace_exact(text, "    ~ qe_all    = eps_qe_b_GDP + eps_qe_k_GDP + cbl", "    ~ qe_all    = 0 # D308 Appendix J strict: no balance-sheet shock observables in estimation", "equation:qe_all", rows, seed)
    text = replace_exact(
        text,
        "    ~ eps_qe_b_GDP = phi_qeb/(1-phi_qeb)*(1-rho_qe_b1-rho_qe_b2)*((r - rn) - rho*(r(-1) - rn(-1)))/(1-rho) + rho_qe_b1*eps_qe_b_GDP(-1) + rho_qe_b2*eps_qe_b_GDP(-2) + e_qe_b # share of CB holdings of gov. bonds relative to all bonds",
        "    ~ eps_qe_b_GDP = 0 # D308 Appendix J strict: Fed balance-sheet bond-purchase process removed",
        "equation:eps_qe_b_GDP_process",
        rows,
        seed,
    )
    text = replace_exact(
        text,
        "    ~ eps_qe_k_GDP = phi_qek/(1-phi_qek)*(1-rho_qe_k1-rho_qe_k2)*((r - rn) - rho*(r(-1) - rn(-1)))/(1-rho) + rho_qe_k1*eps_qe_k_GDP(-1) + rho_qe_k2*eps_qe_k_GDP(-2) + e_qe_k # share of CB holdings of gov. bonds relative to all bonds",
        "    ~ eps_qe_k_GDP = 0 # D308 Appendix J strict: Fed balance-sheet private-security process removed",
        "equation:eps_qe_k_GDP_process",
        rows,
        seed,
    )
    text = replace_exact(text, "    NU_CBL  : betabar*theta*rho_cbl*(MU*lamb_cbl+OM*R)/(1-betabar*theta*rho_cbl*(1+MU)) #shadow value of central bank liquidities ", "    NU_CBL  : 0 # D308 Appendix J strict: CBL inactive", "parafunc:NU_CBL", rows, seed)
    for name, value, reason in [
        ("lamb_cbl", "0", "Appendix J excludes lambda_cbl from estimation"),
        ("rho_cbl", "0", "Appendix J no CBL process"),
        ("sig_cbl", "0", "Appendix J no CBL shock"),
        ("sig_qe_b", "0", "Appendix J no QE-b shock in estimation"),
        ("sig_qe_k", "0", "Appendix J no QE-k shock in estimation"),
        ("rootb1", "0.95", "Appendix J fixed purchase root1"),
        ("rootb2", "0.85", "Appendix J fixed purchase root2"),
        ("rootk1", "0.95", "Appendix J fixed purchase root1"),
        ("rootk2", "0.85", "Appendix J fixed purchase root2"),
    ]:
        text = set_parameter(text, name, value, rows, seed, reason)
    text = remove_lines_anywhere(
        text,
        [
            ("observable:CB_Bonds_10Y", r"^\s*CB_Bonds_10Y\s*:"),
            ("observable:CBL", r"^\s*CBL\s*:"),
            ("observable:CB_Loans", r"^\s*CB_Loans\s*:"),
            ("covariance:e_cbl", r"^\s*e_cbl\s*:"),
            ("covariance:e_qe_b", r"^\s*e_qe_b\s*:"),
            ("covariance:e_qe_k", r"^\s*e_qe_k\s*:"),
        ],
        rows,
        seed,
    )
    text = remove_estimation_prior_rows(text, REMOVED_PRIORS, rows, seed)
    return text, rows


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
                pass
    return means


def install_pydsge_shims() -> None:
    d91 = load_module(D91_RUNNER, "d308_d91_runner")
    d91.COMPAT_PATH = RUN / "d308_compatibility_shim_report.tsv"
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
    if "FFR" in mod.observables:
        idx = mod.observables.index("FFR")
        obs_cov[idx, idx] /= 1e1
    mod.filter.R = obs_cov
    return mod, loaded


def build_test_vector(yaml_path: Path, prior_names: list[str]) -> tuple[np.ndarray, list[str]]:
    means = parse_prior_means(yaml_path.read_text(encoding="utf-8"))
    missing = [name for name in prior_names if name not in means]
    return np.asarray([means.get(name, math.nan) for name in prior_names], dtype=float), missing


def evaluate_seed(seed: str, yaml_path: Path, data_path: Path, start_ts: str, end_ts: str) -> dict[str, Any]:
    out: dict[str, Any] = {"seed": seed, "yaml": rel(yaml_path), "data": rel(data_path), "setup_status": "not_run", "finite_status": "not_run", "error": "", "traceback_tail": []}
    try:
        mod, loaded = setup_model(yaml_path, data_path, start_ts, end_ts)
        prior_names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
        remaining_removed = [name for name in REMOVED_PRIORS if name in prior_names]
        out.update(
            {
                "setup_status": "OK",
                "ndim": int(getattr(mod, "ndim", -1)),
                "n_priors": len(prior_names),
                "prior_names": prior_names,
                "remaining_removed_priors": remaining_removed,
                "removed_prior_gate_pass": not remaining_removed,
                "observables": list(getattr(mod, "observables", [])),
                "n_observables": len(getattr(mod, "observables", [])),
                "observable_gate_pass": list(getattr(mod, "observables", [])) == EXPECTED_J_OBSERVABLES,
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
        out["traceback_tail"] = traceback.format_exc().splitlines()[-80:]
    return out


def prepare_inputs() -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    LOCAL.mkdir(parents=True, exist_ok=True)
    source_text = SOURCE_YAML.read_text(encoding="utf-8")
    j_text, patch_rows = patch_appendix_j_yaml(source_text, "appendix_j_strict_1983q1_2008q2")
    J_Q2_YAML.write_text(j_text, encoding="utf-8")
    shutil.copy2(J_Q2_YAML, J_Q3_YAML)
    patch_rows.extend({**row, "seed": "appendix_j_strict_1983q1_2008q3"} for row in list(patch_rows))
    data_rows = [
        {"seed": "appendix_j_strict_1983q1_2008q2", **window_data(J_Q2_DATA, "1983Q1", "2008Q2")},
        {"seed": "appendix_j_strict_1983q1_2008q3", **window_data(J_Q3_DATA, "1983Q1", "2008Q3")},
    ]
    return patch_rows, data_rows


def build_route_rows(results: list[dict[str, Any]]) -> list[dict[str, Any]]:
    rows = []
    for result in results:
        seed = result["seed"]
        status = "pass" if result.get("setup_status") == "OK" and result.get("finite_status") == "OK" and result.get("observable_gate_pass") and result.get("removed_prior_gate_pass") else "blocked"
        rows.append(
            {
                "gate": seed,
                "status": status,
                "evidence": f"rows={result.get('loaded_rows')} priors={result.get('n_priors')} remaining_removed_priors={result.get('remaining_removed_priors')} lprob={result.get('lprob')} error={result.get('error', '')}",
                "nonclaim": "finite strict seed is not Appendix J posterior/table/figure replication",
                "next_action": "if pass, remove D306 prior-scope caution and plan bounded mode/posterior frontier separately",
            }
        )
    return rows


def write_markdown(verdict: str, results: list[dict[str, Any]], route: list[dict[str, Any]], data_rows: list[dict[str, Any]]) -> None:
    summary_lines = "\n".join(
        f"- `{row['seed']}`: setup `{row.get('setup_status')}`, finite `{row.get('finite_status')}`, priors `{row.get('n_priors')}`, removed-prior gate `{row.get('removed_prior_gate_pass')}`, rows `{row.get('loaded_rows')}`."
        for row in results
    )
    route_lines = "\n".join(f"| {row['gate']} | {row['status']} | {row['evidence']} | {row['nonclaim']} | {row['next_action']} |" for row in route)
    data_lines = "\n".join(f"- `{row['seed']}` data: `{row['start']}`--`{row['end']}`, rows `{row['rows']}`, dropped `{','.join(row['dropped_columns'])}`." for row in data_rows)
    PHASE_RESULT.write_text(
        f"""# D308 Phase Result: Appendix J Strict Prior-Scope Repair

Date: 2026-07-02

Verdict: `{verdict}`

D308 repairs the D306 caveat by removing the intended Appendix-J-excluded
prior rows from the estimation block while retaining calibration values needed
to parse the local YAML. The strict seeds still remove the three Fed
balance-sheet observables from the data and observable list.

## Seed Results

{summary_lines}

## Data Windows

{data_lines}

## Route Matrix

| gate | status | evidence | nonclaim | next action |
| --- | --- | --- | --- | --- |
{route_lines}

These are still only seeds. They do not reproduce Appendix J posterior tables,
IRFs, or figures.
""",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        f"""# Senior-PI Readout: D308 Appendix J

D308 verdict: `{verdict}`.

The D306 prior-scope caveat is resolved if both rows pass: the Appendix J
pre-crisis route has finite strict seeds for both sample endpoints with the
Fed-balance-sheet/CBL/purchase prior rows removed from estimation. This still
does not provide Appendix J posterior, Table J.4--J.5, or Figures J.11--J.12.
""",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        f"""# D308 Node 001: Appendix J Strict Prior Scope

- Node type: bounded seed repair.
- Verdict: `{verdict}`.
- Removed estimation priors: `{', '.join(REMOVED_PRIORS)}`.
- Nonclaim: no Appendix J posterior/table/figure replication.
""",
        encoding="utf-8",
    )


def main() -> int:
    start = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    LOCAL.mkdir(parents=True, exist_ok=True)
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D308",
        "objective": "Appendix J strict prior-scope repair",
        "git_commit": git_commit(),
        "python": sys.executable,
        "platform": platform.platform(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "plan": rel(PLAN),
        "removed_priors_target": REMOVED_PRIORS,
        "nonclaims": ["no_appendix_j_posterior", "no_table_j_replication", "no_figure_j_replication", "no_mcmc_or_optimization", "no_paper_error_claim"],
    }
    missing = [path for path in [PLAN, D91_RUNNER, SOURCE_YAML, SOURCE_DATA, APPENDIX_TEXT, D306_RESULT] if not path.exists()]
    if missing:
        result.update({"verdict": "D308_APPENDIX_J_STRICT_PRIOR_SCOPE_REPAIR_BLOCKED", "missing_inputs": [rel(path) for path in missing]})
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
        return 1

    patch_rows, data_rows = prepare_inputs()
    write_tsv(PATCH_TSV, patch_rows, ["seed", "object", "action", "old", "new", "status"])
    seeds = [
        ("appendix_j_strict_1983q1_2008q2", J_Q2_YAML, J_Q2_DATA, "1983-01-01", "2008-04-01"),
        ("appendix_j_strict_1983q1_2008q3", J_Q3_YAML, J_Q3_DATA, "1983-01-01", "2008-07-01"),
    ]
    seed_results = [evaluate_seed(*seed) for seed in seeds]
    write_tsv(SEED_TSV, seed_results, ["seed", "setup_status", "finite_status", "ndim", "n_priors", "remaining_removed_priors", "removed_prior_gate_pass", "n_observables", "observable_gate_pass", "loaded_rows", "loaded_start_quarter", "loaded_end_quarter", "lprior", "llike", "lprob", "components_all_finite", "error"])
    route = build_route_rows(seed_results)
    write_tsv(ROUTE_TSV, route, ["gate", "status", "evidence", "nonclaim", "next_action"])
    pass_count = sum(1 for row in seed_results if row.get("setup_status") == "OK" and row.get("finite_status") == "OK" and row.get("observable_gate_pass") and row.get("removed_prior_gate_pass"))
    if pass_count == len(seed_results):
        verdict = "D308_APPENDIX_J_STRICT_PRIOR_SCOPE_REPAIR_PASS"
    elif pass_count:
        verdict = "D308_APPENDIX_J_STRICT_PRIOR_SCOPE_REPAIR_PARTIAL"
    else:
        verdict = "D308_APPENDIX_J_STRICT_PRIOR_SCOPE_REPAIR_BLOCKED"
    write_markdown(verdict, seed_results, route, data_rows)
    artifact_paths = [PLAN, SOURCE_YAML, SOURCE_DATA, APPENDIX_TEXT, D306_RESULT, J_Q2_YAML, J_Q2_DATA, J_Q3_YAML, J_Q3_DATA, PATCH_TSV, SEED_TSV, ROUTE_TSV, PHASE_RESULT, SENIOR_READOUT]
    manifest_rows = [
        {"artifact": path.name, "path": rel(path), "exists": path.exists(), "sha256": sha256(path) if path.exists() else "", "bytes": path.stat().st_size if path.exists() else 0}
        for path in artifact_paths
    ]
    write_tsv(MANIFEST_TSV, manifest_rows, ["artifact", "path", "exists", "sha256", "bytes"])
    result.update(
        {
            "verdict": verdict,
            "pass_count": pass_count,
            "seed_count": len(seed_results),
            "seed_results": seed_results,
            "data_windows": data_rows,
            "route_matrix": rel(ROUTE_TSV),
            "artifact_manifest": rel(MANIFEST_TSV),
            "phase_result": rel(PHASE_RESULT),
            "senior_readout": rel(SENIOR_READOUT),
            "wall_time_seconds": round(time.time() - start, 6),
        }
    )
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
    return 0 if pass_count else 2


if __name__ == "__main__":
    raise SystemExit(main())
