#!/usr/bin/env python3
"""D171 synthetic likelihood residual accounting audit.

This bounded diagnostic follows D170. It asks why the D170 synthetic
known-truth CSV gives near-parity in ingestion but a large pydsge-Dynare
likelihood residual. It does not run posterior recovery, MCMC, or source edits.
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
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[7]
BASE = (
    ROOT
    / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28"
    / "08_foundation_model"
)
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
LOCAL = PKG / "local_inputs"
LOGS = RUN / "logs"

D170 = BASE / "bgs_d170_committee_submission_blocker_closure_2026_06_29"
D139A = BASE / "bgs_d139a_pydsge_dynare_same_surface_replication_gate_2026_06_28"

D170_SCRIPT = D170 / "run/d170_synthetic_known_truth_preflight.py"
D139A_SCRIPT = D139A / "run/d139a_same_surface_replication_gate.py"
D170_CSV = D170 / "local_inputs/BGS_synthetic_known_truth_d170_b16_zero_shock.csv"
D170_MODE = D170 / "local_inputs/d170_b16_synthetic_true_mode.mat"
D170_MOD = D170 / "local_inputs/d170_b16_synthetic_dynare_replay.mod"
D170_RESULT = D170 / "run/d170_synthetic_known_truth_preflight_result.json"
D139A_OBJECTIVE = D139A / "run/objective_accounting.tsv"

RESULT_JSON = RUN / "d171_synthetic_likelihood_residual_accounting_result.json"
SETUP_TSV = RUN / "d171_pydsge_setup_window_accounting.tsv"
DYNA_TSV = RUN / "d171_dynare_variant_accounting.tsv"
COV_TSV = RUN / "d171_measurement_covariance_ledger.tsv"
CSV_TSV = RUN / "d171_synthetic_csv_window_ledger.tsv"
PHASE_RESULT = PKG / "d171_phase_result.md"
GAP_LEDGER = PKG / "d171_gap_ledger_update.md"
READOUT = PKG / "senior_pi_readout_d171.md"
NODE_CARD = PKG / "node_cards/d171_node_001_synthetic_likelihood_residual.md"

OBSERVABLES = [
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
        check=False,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    return proc.stdout.strip() or "UNKNOWN"


def run_logged(cmd: list[str], label: str, timeout_seconds: int, cwd: Path) -> tuple[int, float]:
    LOGS.mkdir(parents=True, exist_ok=True)
    started = time.time()
    try:
        proc = subprocess.run(cmd, cwd=str(cwd), capture_output=True, text=True, timeout=timeout_seconds, check=False)
        (LOGS / f"{label}_stdout.log").write_text(proc.stdout, encoding="utf-8")
        (LOGS / f"{label}_stderr.log").write_text(proc.stderr, encoding="utf-8")
        return proc.returncode, time.time() - started
    except subprocess.TimeoutExpired as exc:
        stdout = exc.stdout.decode() if isinstance(exc.stdout, bytes) else (exc.stdout or "")
        stderr = exc.stderr.decode() if isinstance(exc.stderr, bytes) else (exc.stderr or "")
        (LOGS / f"{label}_stdout.log").write_text(stdout, encoding="utf-8")
        (LOGS / f"{label}_stderr.log").write_text(stderr + "\nTIMEOUT_EXPIRED\n", encoding="utf-8")
        return 124, time.time() - started


def parse_initial_value(*paths: Path) -> float:
    chunks: list[str] = []
    for path in paths:
        if path.exists():
            chunks.append(path.read_text(encoding="utf-8", errors="replace"))
    text = "\n".join(chunks)
    match = re.search(r"Initial value of the log posterior \(or likelihood\):\s*([-+0-9.eE]+)", text)
    return float(match.group(1)) if match else math.nan


def load_synthetic_csv() -> pd.DataFrame:
    raw = pd.read_csv(D170_CSV)
    raw_date = raw["date"].astype(str).str.strip()
    idx = pd.PeriodIndex(raw_date, freq="Q").to_timestamp(how="start")
    df = raw.drop(columns=["date"])
    df.index = idx
    df.index.name = "date"
    return df


def reset_pydsge_data_and_cov(mod: Any, df: pd.DataFrame, *, label: str) -> dict[str, Any]:
    data = df[OBSERVABLES].copy()
    loaded = mod.load_data(
        data,
        start=str(data.index[0].date()),
        end=str(data.index[-1].date()),
    )
    mod.prep_estim(N=350, seed=0, verbose=False, linear=True)
    obs_cov = mod.create_obs_cov(1e-1)
    for obs in ["FFR", "CB_Bonds_10Y", "CB_Loans", "CBL"]:
        obs_cov[mod.observables.index(obs), mod.observables.index(obs)] /= 1e1
    mod.filter.R = obs_cov
    return {
        "label": label,
        "loaded_rows": int(getattr(loaded, "shape", [0])[0]),
        "start": str(data.index[0].date()),
        "end": str(data.index[-1].date()),
        "obs_cov_diag": np.diag(np.asarray(mod.filter.R, dtype=float)).tolist(),
    }


def evaluate_pydsge(mod: Any, raw_mode: np.ndarray, label: str) -> dict[str, Any]:
    lprior = float(mod.lprior(raw_mode))
    llike = float(mod.llike(raw_mode, mod.par_fix.copy(), True, False, mod.fdict["seed"]))
    lprob = float(mod.lprob(raw_mode, linear=True, verbose=False, lprob_seed="set"))
    return {
        "label": label,
        "pydsge_lprior": lprior,
        "pydsge_llike": llike,
        "pydsge_raw_lprob": lprob,
        "components_all_finite": bool(np.isfinite([lprior, llike, lprob]).all()),
    }


def pydsge_setup_rows(synth_df: pd.DataFrame) -> tuple[list[dict[str, Any]], np.ndarray, list[str], Any]:
    d170 = load_module(D170_SCRIPT, "d171_d170_preflight")
    wrapper, names, _loaded, raw_mode = d170.setup_b16_wrapper()
    d132_mod = wrapper.mod
    if hasattr(d132_mod, "pool"):
        try:
            d132_mod.pool.close()
        except Exception:
            pass
        try:
            delattr(d132_mod, "pool")
        except Exception:
            pass

    rows: list[dict[str, Any]] = []
    windows = {
        "synthetic_rows_001_186": synth_df.iloc[:186],
        "synthetic_rows_002_187": synth_df.iloc[1:187],
    }
    d132_cov_diag: list[float] | None = None
    for window_label, window_df in windows.items():
        setup = reset_pydsge_data_and_cov(d132_mod, window_df, label=f"d132_setup_{window_label}")
        if d132_cov_diag is None:
            d132_cov_diag = setup["obs_cov_diag"]
        comp = evaluate_pydsge(d132_mod, raw_mode, f"d132_setup_{window_label}")
        rows.append(
            {
                **{k: v for k, v in setup.items() if k != "obs_cov_diag"},
                **comp,
                "setup_family": "D132_D170_generation_setup",
                "window_rows": window_label,
            }
        )

    d139a = load_module(D139A_SCRIPT, "d171_d139a_bridge")
    mod139, _loaded139, prior_names139, _d91 = d139a.setup_pydsge_model()
    if list(prior_names139) != list(names):
        raise RuntimeError("D132/D139A prior-name order mismatch")
    for window_label, window_df in windows.items():
        setup = reset_pydsge_data_and_cov(mod139, window_df, label=f"d139a_setup_{window_label}")
        comp = evaluate_pydsge(mod139, raw_mode, f"d139a_setup_{window_label}")
        rows.append(
            {
                **{k: v for k, v in setup.items() if k != "obs_cov_diag"},
                **comp,
                "setup_family": "D139A_bridge_setup",
                "window_rows": window_label,
            }
        )

    write_tsv(
        SETUP_TSV,
        rows,
        [
            "label",
            "setup_family",
            "window_rows",
            "loaded_rows",
            "start",
            "end",
            "pydsge_lprior",
            "pydsge_llike",
            "pydsge_raw_lprob",
            "components_all_finite",
        ],
    )
    return rows, np.asarray(raw_mode, dtype=float), names, d132_mod


def patch_estimation_options(text: str, *, first_obs: int, nobs: int, data_stem: str, mode_stem: str) -> str:
    text = re.sub(r"datafile\s*=\s*'[^']+'", f"datafile='{data_stem}'", text)
    text = re.sub(r"mode_file\s*=\s*'[^']+'", f"mode_file='{mode_stem}'", text)
    text = re.sub(r"first_obs\s*=\s*[^,\)]+", f"first_obs={first_obs}", text)
    text = re.sub(r"nobs\s*=\s*[^,\)]+", f"nobs={nobs}", text)
    header = (
        f"// D171 synthetic likelihood accounting variant: first_obs={first_obs}, nobs={nobs}.\n"
        "// Package-local bounded objective replay. No posterior, no MCMC, no source edit.\n"
    )
    return header + text


def dynare_prior_probe(label: str, mode_path: Path) -> dict[str, Any]:
    prior_def = LOCAL / label / "prior" / "definition.mat"
    if not prior_def.exists():
        return {
            "prior_definition_exists": False,
            "dynare_prior_logdensity": math.nan,
            "dynare_prior_status": "MISSING_PRIOR_DEFINITION",
        }
    code = (
        "addpath('/usr/lib/dynare/matlab'); "
        f"r=load('{prior_def}'); b=r.bayestopt_; "
        f"m=load('{mode_path}'); "
        "priordens(m.xparam1(:),b.pshape(:),b.p6(:),b.p7(:),b.p3(:),b.p4(:),1); "
        "[lp,dl,d2,info]=priordens(m.xparam1(:),b.pshape(:),b.p6(:),b.p7(:),b.p3(:),b.p4(:)); "
        "fprintf('DYNARE_PRIOR_DIM %d\\n', length(b.pshape(:))); "
        "fprintf('DYNARE_PRIOR_LOGDENSITY %.15g\\n', lp); "
        "fprintf('DYNARE_PRIOR_INFO %.15g\\n', info);"
    )
    rc, seconds = run_logged(["timeout", "120", "octave", "--no-gui", "--quiet", "--eval", code], f"{label}_prior_probe", 150, ROOT)
    stdout = (LOGS / f"{label}_prior_probe_stdout.log").read_text(encoding="utf-8", errors="replace")
    lp = math.nan
    info = math.nan
    dim = math.nan
    for line in stdout.splitlines():
        if line.startswith("DYNARE_PRIOR_DIM"):
            dim = int(line.split()[-1])
        elif line.startswith("DYNARE_PRIOR_LOGDENSITY"):
            lp = float(line.split()[-1])
        elif line.startswith("DYNARE_PRIOR_INFO"):
            info = float(line.split()[-1])
    return {
        "prior_definition_exists": True,
        "dynare_prior_returncode": rc,
        "dynare_prior_seconds": round(seconds, 3),
        "dynare_prior_dim": dim,
        "dynare_prior_logdensity": lp,
        "dynare_prior_info": info,
        "dynare_prior_status": "OK" if rc == 0 and dim == 45 and math.isfinite(lp) else "FAILED",
    }


def run_dynare_variant(label: str, mod_path: Path, mode_path: Path, pydsge_reference_llike: float) -> dict[str, Any]:
    parser_rc, parser_seconds = run_logged(
        ["/usr/bin/dynare-preprocessor", mod_path.name, "onlyjson", "json=parse", "notime"],
        f"{label}_parser",
        90,
        LOCAL,
    )
    dynare_rc: int | str = "SKIPPED"
    dynare_seconds: float | str = "SKIPPED"
    initial = math.nan
    if parser_rc == 0:
        dynare_rc, dynare_seconds = run_logged(
            [
                "octave",
                "--no-gui",
                "--quiet",
                "--eval",
                (
                    f"setenv('XDG_RUNTIME_DIR','/tmp/d171-{label}'); "
                    "addpath('/usr/lib/dynare/matlab'); "
                    f"dynare {mod_path.name} noclearall nograph nointeractive"
                ),
            ],
            f"{label}_dynare",
            420,
            LOCAL,
        )
        initial = parse_initial_value(LOCAL / f"{label}.log", LOGS / f"{label}_dynare_stdout.log", LOGS / f"{label}_dynare_stderr.log")
    row: dict[str, Any] = {
        "label": label,
        "mod_path": rel(mod_path),
        "parser_returncode": parser_rc,
        "parser_seconds": round(parser_seconds, 3),
        "dynare_returncode": dynare_rc,
        "dynare_seconds": round(dynare_seconds, 3) if isinstance(dynare_seconds, float) else dynare_seconds,
        "dynare_initial_log_posterior_or_likelihood": initial,
        "stdout_log": rel(LOGS / f"{label}_dynare_stdout.log"),
        "stderr_log": rel(LOGS / f"{label}_dynare_stderr.log"),
    }
    row.update(dynare_prior_probe(label, mode_path))
    dynare_prior = float(row.get("dynare_prior_logdensity", math.nan))
    dynare_llike = initial - dynare_prior if math.isfinite(initial) and math.isfinite(dynare_prior) else math.nan
    row["dynare_implied_likelihood"] = dynare_llike
    row["pydsge_reference_llike"] = pydsge_reference_llike
    row["pydsge_llike_minus_dynare_implied_llike"] = pydsge_reference_llike - dynare_llike if math.isfinite(dynare_llike) else math.nan
    return row


def dynare_variant_rows(pydsge_reference_llike: float) -> list[dict[str, Any]]:
    LOCAL.mkdir(parents=True, exist_ok=True)
    shutil.copy2(D170_CSV, LOCAL / D170_CSV.name)
    shutil.copy2(D170_MODE, LOCAL / D170_MODE.name)
    source = D170_MOD.read_text(encoding="utf-8")
    variants = [
        ("d171_synth_first2_n186", 2, 186),
        ("d171_synth_first1_n186", 1, 186),
        ("d171_synth_first1_n187", 1, 187),
    ]
    rows = []
    for label, first_obs, nobs in variants:
        mod_path = LOCAL / f"{label}.mod"
        mod_path.write_text(
            patch_estimation_options(source, first_obs=first_obs, nobs=nobs, data_stem=D170_CSV.stem, mode_stem=D170_MODE.stem),
            encoding="utf-8",
        )
        row = run_dynare_variant(label, mod_path, LOCAL / D170_MODE.name, pydsge_reference_llike)
        row["first_obs"] = first_obs
        row["nobs"] = nobs
        rows.append(row)
    write_tsv(
        DYNA_TSV,
        rows,
        [
            "label",
            "first_obs",
            "nobs",
            "parser_returncode",
            "parser_seconds",
            "dynare_returncode",
            "dynare_seconds",
            "dynare_initial_log_posterior_or_likelihood",
            "prior_definition_exists",
            "dynare_prior_returncode",
            "dynare_prior_seconds",
            "dynare_prior_dim",
            "dynare_prior_logdensity",
            "dynare_prior_info",
            "dynare_prior_status",
            "dynare_implied_likelihood",
            "pydsge_reference_llike",
            "pydsge_llike_minus_dynare_implied_llike",
            "mod_path",
            "stdout_log",
            "stderr_log",
        ],
    )
    return rows


def measurement_stderr_from_mod(text: str) -> dict[str, float]:
    out: dict[str, float] = {}
    for match in re.finditer(r"var\s+([A-Za-z0-9_]+)\s*;\s*\n\s*stderr\s+([-+0-9.eE]+)\s*;", text):
        name, value = match.group(1), float(match.group(2))
        if name in OBSERVABLES:
            out[name] = value
    return out


def covariance_rows(mod: Any, synth_df: pd.DataFrame) -> list[dict[str, Any]]:
    dyn_stderr = measurement_stderr_from_mod(D170_MOD.read_text(encoding="utf-8"))
    pydsge_diag = np.diag(np.asarray(mod.filter.R, dtype=float))
    rows = []
    for idx, obs in enumerate(OBSERVABLES):
        pydsge_std = math.sqrt(float(pydsge_diag[idx])) if idx < len(pydsge_diag) else math.nan
        dyn_std = dyn_stderr.get(obs, math.nan)
        rows.append(
            {
                "observable": obs,
                "pydsge_R_diag": float(pydsge_diag[idx]) if idx < len(pydsge_diag) else math.nan,
                "pydsge_stderr": pydsge_std,
                "dynare_stderr": dyn_std,
                "stderr_abs_diff": abs(pydsge_std - dyn_std) if math.isfinite(dyn_std) else math.nan,
                "synthetic_mean_all_rows": float(synth_df[obs].mean()),
                "synthetic_min": float(synth_df[obs].min()),
                "synthetic_max": float(synth_df[obs].max()),
                "synthetic_std": float(synth_df[obs].std(ddof=0)),
            }
        )
    write_tsv(
        COV_TSV,
        rows,
        [
            "observable",
            "pydsge_R_diag",
            "pydsge_stderr",
            "dynare_stderr",
            "stderr_abs_diff",
            "synthetic_mean_all_rows",
            "synthetic_min",
            "synthetic_max",
            "synthetic_std",
        ],
    )
    return rows


def csv_window_rows(synth_df: pd.DataFrame) -> list[dict[str, Any]]:
    windows = [
        ("csv_rows_001_186", synth_df.iloc[:186]),
        ("csv_rows_002_187", synth_df.iloc[1:187]),
        ("csv_rows_001_187", synth_df.iloc[:187]),
    ]
    rows = []
    for label, window in windows:
        row: dict[str, Any] = {
            "window": label,
            "rows": len(window),
            "start": str(window.index[0].date()),
            "end": str(window.index[-1].date()),
            "all_finite": bool(np.isfinite(window[OBSERVABLES].to_numpy(dtype=float)).all()),
            "max_abs_diff_from_first_row": float(np.max(np.abs(window[OBSERVABLES].to_numpy(dtype=float) - window[OBSERVABLES].iloc[0].to_numpy(dtype=float)))),
        }
        rows.append(row)
    write_tsv(CSV_TSV, rows, ["window", "rows", "start", "end", "all_finite", "max_abs_diff_from_first_row"])
    return rows


def write_text_artifacts(result: dict[str, Any]) -> None:
    verdict = result.get("verdict", "UNKNOWN")
    best_residual = result.get("best_abs_dynare_residual", math.nan)
    text = (
        "# D171 Synthetic Likelihood Residual Accounting Phase Result\n\n"
        f"Date: 2026-06-29\n\n"
        f"Verdict: `{verdict}`\n\n"
        "D171 audited the D170 synthetic known-truth residual without source edits, posterior recovery, or MCMC.\n\n"
        f"The best bounded Dynare replay residual against the matching pydsge synthetic likelihood is `{best_residual}` log units.\n\n"
        "Key evidence files:\n\n"
        f"- pydsge setup/window table: `{rel(SETUP_TSV)}`\n"
        f"- Dynare variant table: `{rel(DYNA_TSV)}`\n"
        f"- measurement covariance ledger: `{rel(COV_TSV)}`\n"
        f"- CSV window ledger: `{rel(CSV_TSV)}`\n"
        f"- machine result JSON: `{rel(RESULT_JSON)}`\n\n"
        "Nonclaims: no committee readiness, no publication-grade synthetic validation, no posterior recovery, no final BGS truth.\n"
    )
    PHASE_RESULT.write_text(text, encoding="utf-8")
    GAP_LEDGER.write_text(
        "# D171 Gap Ledger Update\n\n"
        "The independent synthetic-data known-truth blocker remains open unless the D171 verdict explicitly closes to bridge scale.\n"
        f"Current D171 verdict: `{verdict}`.\n\n"
        "The next action is controlled by the result JSON `next_frontier` field.\n",
        encoding="utf-8",
    )
    READOUT.write_text(
        "# Senior PI Readout D171\n\n"
        "D171 targeted the new committee blocker: independent synthetic known-truth validation.\n\n"
        f"Verdict: `{verdict}`.\n\n"
        f"Best residual: `{best_residual}` log units.\n\n"
        "This is still a scientific gate, not a governance artifact. If the residual is not at bridge scale, the committee report must keep the synthetic validation blocker open.\n",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "# D171 Node 001: Synthetic Likelihood Residual\n\n"
        "Question: explain the D170 pydsge-Dynare synthetic likelihood residual.\n\n"
        f"Verdict: `{verdict}`.\n\n"
        f"Evidence: `{rel(RESULT_JSON)}`.\n",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    LOCAL.mkdir(parents=True, exist_ok=True)
    RUN.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D171",
        "objective": "synthetic known-truth likelihood residual accounting audit after D170",
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "nonclaims": [
            "no_posterior_recovery",
            "no_publication_grade_synthetic_validation_yet",
            "no_committee_submission_readiness",
            "no_final_bgs_truth",
            "no_source_yaml_data_model_edit",
        ],
    }
    try:
        missing = [path for path in [D170_SCRIPT, D139A_SCRIPT, D170_CSV, D170_MODE, D170_MOD, D170_RESULT, D139A_OBJECTIVE] if not path.exists()]
        if missing:
            result["verdict"] = "D171_BLOCKED_MISSING_REQUIRED_D170_OR_D139A_INPUTS"
            result["missing"] = [rel(path) for path in missing]
            return 1

        synth_df = load_synthetic_csv()
        csv_rows = csv_window_rows(synth_df)
        setup_rows, _raw_mode, _names, reference_mod = pydsge_setup_rows(synth_df)
        covariance = covariance_rows(reference_mod, synth_df)

        reference = next(row for row in setup_rows if row["label"] == "d139a_setup_synthetic_rows_002_187")
        pydsge_reference_llike = float(reference["pydsge_llike"])
        dynare_rows = dynare_variant_rows(pydsge_reference_llike)

        d132_rows = [row for row in setup_rows if row["setup_family"] == "D132_D170_generation_setup"]
        d139a_rows = [row for row in setup_rows if row["setup_family"] == "D139A_bridge_setup"]
        setup_max_llike_spread = max(float(row["pydsge_llike"]) for row in setup_rows) - min(float(row["pydsge_llike"]) for row in setup_rows)
        dynare_residuals = [
            abs(float(row["pydsge_llike_minus_dynare_implied_llike"]))
            for row in dynare_rows
            if math.isfinite(float(row.get("pydsge_llike_minus_dynare_implied_llike", math.nan)))
        ]
        best_abs_residual = min(dynare_residuals) if dynare_residuals else math.nan
        max_cov_stderr_abs_diff = max(float(row["stderr_abs_diff"]) for row in covariance if math.isfinite(float(row["stderr_abs_diff"])))
        max_csv_window_diff = max(float(row["max_abs_diff_from_first_row"]) for row in csv_rows)

        if math.isfinite(best_abs_residual) and best_abs_residual < 1.0 and abs(setup_max_llike_spread) < 1.0:
            verdict = "D171_SYNTHETIC_LIKELIHOOD_RESIDUAL_EXPLAINED_AND_CORRECTED_TO_BRIDGE_SCALE"
            next_frontier = "Run bounded nonzero-shock synthetic recovery preflight before any posterior/economic claim."
        elif math.isfinite(best_abs_residual):
            verdict = "D171_SYNTHETIC_LIKELIHOOD_RESIDUAL_STILL_BLOCKED_WITH_EXACT_NEXT_NODE"
            next_frontier = (
                "Inspect the Dynare Kalman likelihood object directly, including initialization covariance, "
                "state ordering, and measurement-error handling, because setup/window/covariance probes did not close the residual."
            )
        else:
            verdict = "D171_SYNTHETIC_LIKELIHOOD_RESIDUAL_BLOCKED_BEFORE_DYNARE_OBJECTIVE"
            next_frontier = "Repair Dynare synthetic objective replay before synthetic validation can continue."

        result.update(
            {
                "verdict": verdict,
                "d170_prior_residual": json.loads(D170_RESULT.read_text(encoding="utf-8")).get("dynare_row", {}).get("pydsge_llike_minus_dynare_implied_llike"),
                "pydsge_reference_label": reference["label"],
                "pydsge_reference_llike": pydsge_reference_llike,
                "setup_max_llike_spread": setup_max_llike_spread,
                "d132_window_llikes": {row["label"]: row["pydsge_llike"] for row in d132_rows},
                "d139a_window_llikes": {row["label"]: row["pydsge_llike"] for row in d139a_rows},
                "best_abs_dynare_residual": best_abs_residual,
                "max_measurement_stderr_abs_diff": max_cov_stderr_abs_diff,
                "max_csv_window_diff_from_first_row": max_csv_window_diff,
                "dynare_rows": dynare_rows,
                "artifacts": {
                    "setup_table": rel(SETUP_TSV),
                    "dynare_variant_table": rel(DYNA_TSV),
                    "covariance_ledger": rel(COV_TSV),
                    "csv_window_ledger": rel(CSV_TSV),
                    "phase_result": rel(PHASE_RESULT),
                    "gap_ledger": rel(GAP_LEDGER),
                    "senior_pi_readout": rel(READOUT),
                    "node_card": rel(NODE_CARD),
                },
                "hashes": {
                    "d170_csv_sha256": sha256(D170_CSV),
                    "d170_mode_sha256": sha256(D170_MODE),
                    "d170_mod_sha256": sha256(D170_MOD),
                },
                "next_frontier": next_frontier,
            }
        )
        return 0 if verdict != "D171_SYNTHETIC_LIKELIHOOD_RESIDUAL_BLOCKED_BEFORE_DYNARE_OBJECTIVE" else 1
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D171_SYNTHETIC_LIKELIHOOD_RESIDUAL_BLOCKED_WITH_EXACT_EXCEPTION"
        result["error_type"] = type(exc).__name__
        result["error"] = str(exc)
        result["next_frontier"] = "Repair the D171 accounting audit script before interpreting the synthetic blocker."
        return 1
    finally:
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        write_text_artifacts(result)
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))


if __name__ == "__main__":
    raise SystemExit(main())
