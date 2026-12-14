#!/usr/bin/env python3
"""D248 zero-shock synthetic known-truth preflight for D246 paper-shadow."""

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
import scipy.io as sio


ROOT = Path(__file__).resolve().parents[7]
BASE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
LOCAL = PKG / "local_inputs"
LOGS = RUN / "logs"
NODE_DIR = PKG / "node_cards"

D139A_SCRIPT = BASE / "bgs_d139a_pydsge_dynare_same_surface_replication_gate_2026_06_28/run/d139a_same_surface_replication_gate.py"
D246 = BASE / "bgs_d246_paper_shadow_omission_bounded_runtime_preflight_2026_06_30"
D246_YAML = D246 / "local_inputs/bgs_rnk_exo_l68a_d246_paper_shadow_omission.yaml"
D246_DATA = D246 / "local_inputs/BGS_est_data_d246_b16.csv"
D246_MODE = D246 / "local_inputs/d246_paper_shadow_mode.mat"
D246_MOD = D246 / "local_inputs/d246_paper_shadow_omission_runtime.mod"
D247_RESULT = BASE / "bgs_d247_paper_shadow_candidate_comparison_and_promotion_gate_2026_06_30/run/d247_comparison_result.json"

PLAN = ROOT / "docs/plans/bgs_d248_paper_shadow_zero_shock_synthetic_known_truth_preflight_plan_2026_06_30.md"
RESULT_JSON = RUN / "d248_zero_shock_synthetic_result.json"
SYNTH_YAML = LOCAL / "bgs_rnk_exo_l68a_d248_paper_shadow_copy.yaml"
SYNTH_CSV = LOCAL / "BGS_synthetic_d248_paper_shadow_zero_shock.csv"
SYNTH_MODE = LOCAL / "d248_paper_shadow_true_mode.mat"
SYNTH_MOD = LOCAL / "d248ps0.mod"
TRUTH_TSV = RUN / "d248_true_parameter_vector.tsv"
OBS_TSV = RUN / "d248_synthetic_observable_summary.tsv"
PYDSGE_TSV = RUN / "d248_pydsge_zero_shock_evaluation.tsv"
DYNA_TSV = RUN / "d248_dynare_zero_shock_replay.tsv"
R_TSV = RUN / "d248_measurement_covariance_contract.tsv"
PHASE_RESULT = PKG / "d248_phase_result.md"
GAP_LEDGER = PKG / "d248_gap_ledger_update.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d248.md"
NODE_CARD = NODE_DIR / "d248_node_001_zero_shock_synthetic_preflight.md"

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
PARITY_TOL = 1.0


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


def mode_vector_from_names(d139a: Any, prior_names: list[str]) -> np.ndarray:
    names, values = d139a.mode_names_values(SYNTH_MODE)
    mapped = {d139a.SHOCK_NAME_MAP.get(name, name): float(value) for name, value in zip(names, values)}
    missing = [name for name in prior_names if name not in mapped]
    if missing:
        raise RuntimeError(f"mode vector missing pydsge prior names: {missing}")
    return np.asarray([mapped[name] for name in prior_names], dtype=float)


def setup_d246_model() -> tuple[Any, Any, list[str], np.ndarray, Any]:
    d139a = load_module(D139A_SCRIPT, "d248_d139a")
    d139a.LOCAL_YAML = SYNTH_YAML
    d139a.LOCAL_DATA = D246_DATA
    d139a.LOCAL_MODE = SYNTH_MODE
    d139a.RUN = RUN
    d139a.LOGS = LOGS
    d139a.LOCAL = LOCAL
    mod, loaded, prior_names, _d91 = d139a.setup_pydsge_model()
    raw = mode_vector_from_names(d139a, prior_names)
    return mod, loaded, prior_names, raw, d139a


def parse_initial_value(*paths: Path) -> float:
    chunks: list[str] = []
    for path in paths:
        if path.exists():
            chunks.append(path.read_text(encoding="utf-8", errors="replace"))
    text = "\n".join(chunks)
    match = re.search(r"Initial value of the log posterior \(or likelihood\):\s*([-+0-9.eE]+)", text)
    return float(match.group(1)) if match else math.nan


def patch_dynare_mod(source: str, data_stem: str, mode_stem: str, nobs: int) -> str:
    text = source
    text = re.sub(r"datafile\s*=\s*'[^']+'", f"datafile='{data_stem}'", text)
    text = re.sub(r"mode_file\s*=\s*'[^']+'", f"mode_file='{mode_stem}'", text)
    text = re.sub(r"first_obs\s*=\s*[^,\)]+", "first_obs=2", text)
    text = re.sub(r"nobs\s*=\s*[^,\)]+", f"nobs={nobs}", text)
    text = re.sub(r"mh_replic\s*=\s*[^,\)]+", "mh_replic=0", text)
    text = re.sub(r"mode_compute\s*=\s*[^,\)]+", "mode_compute=0", text)
    return (
        "// D248 zero-shock synthetic replay for D246 paper-shadow candidate.\n"
        "// Package-local bounded no-MCMC objective replay.\n"
        + text
    )


def dynare_measurement_stderr(mod_text: str) -> dict[str, float]:
    out: dict[str, float] = {}
    for match in re.finditer(r"var\s+([A-Za-z0-9_]+)\s*;\s*\n\s*stderr\s+([-+0-9.eE]+)\s*;", mod_text):
        name, value = match.group(1), float(match.group(2))
        if name in OBSERVABLES:
            out[name] = value
    missing = sorted(set(OBSERVABLES) - set(out))
    if missing:
        raise RuntimeError(f"missing Dynare measurement stderr entries: {missing}")
    return out


def set_fixed_R_from_dynare(mod: Any, mod_text: str) -> tuple[np.ndarray, list[dict[str, Any]]]:
    stderr = dynare_measurement_stderr(mod_text)
    fixed_R = np.diag([stderr[obs] ** 2 for obs in OBSERVABLES])
    default_R = mod.filter.R.copy()
    mod.filter.R = fixed_R
    rows = []
    for idx, obs in enumerate(OBSERVABLES):
        rows.append(
            {
                "observable": obs,
                "default_R_diag": float(default_R[idx, idx]),
                "fixed_R_diag": float(fixed_R[idx, idx]),
                "dynare_stderr": stderr[obs],
                "source": rel(D246_MOD),
            }
        )
    return fixed_R, rows


def dynare_prior_probe(label: str, mode_path: Path) -> dict[str, Any]:
    prior_def = LOCAL / label / "prior" / "definition.mat"
    if not prior_def.exists():
        return {"prior_definition_exists": False, "dynare_prior_logdensity": math.nan, "dynare_prior_status": "MISSING"}
    code = (
        "addpath('/usr/lib/dynare/matlab'); "
        f"r=load('{prior_def}'); b=r.bayestopt_; "
        f"m=load('{mode_path}'); "
        "priordens(m.xparam1(:),b.pshape(:),b.p6(:),b.p7(:),b.p3(:),b.p4(:),1); "
        "[lp,dl,d2,info]=priordens(m.xparam1(:),b.pshape(:),b.p6(:),b.p7(:),b.p3(:),b.p4(:)); "
        "fprintf('D248_PRIOR_DIM %d\\n', length(b.pshape(:))); "
        "fprintf('D248_PRIOR_LOGDENSITY %.15g\\n', lp); "
        "fprintf('D248_PRIOR_INFO %.15g\\n', info);"
    )
    rc, seconds = run_logged(["timeout", "120", "octave", "--no-gui", "--quiet", "--eval", code], f"{label}_prior_probe", 150, ROOT)
    stdout = (LOGS / f"{label}_prior_probe_stdout.log").read_text(encoding="utf-8", errors="replace")
    dim = math.nan
    lp = math.nan
    info = math.nan
    for line in stdout.splitlines():
        if line.startswith("D248_PRIOR_DIM"):
            dim = int(line.split()[-1])
        elif line.startswith("D248_PRIOR_LOGDENSITY"):
            lp = float(line.split()[-1])
        elif line.startswith("D248_PRIOR_INFO"):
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


def run_dynare(label: str, mod_path: Path, pydsge_llike: float) -> dict[str, Any]:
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
                    f"setenv('XDG_RUNTIME_DIR','/tmp/d248-{label}'); "
                    "addpath('/usr/lib/dynare/matlab'); "
                    f"dynare {mod_path.name} noclearall nograph nointeractive"
                ),
            ],
            f"{label}_dynare",
            420,
            LOCAL,
        )
        initial = parse_initial_value(LOCAL / f"{label}.log", LOGS / f"{label}_dynare_stdout.log", LOGS / f"{label}_dynare_stderr.log")
    row = {
        "label": label,
        "parser_returncode": parser_rc,
        "parser_seconds": round(parser_seconds, 3),
        "dynare_returncode": dynare_rc,
        "dynare_seconds": round(dynare_seconds, 3) if isinstance(dynare_seconds, float) else dynare_seconds,
        "dynare_initial_log_posterior_or_likelihood": initial,
    }
    row.update(dynare_prior_probe(label, SYNTH_MODE))
    prior = float(row.get("dynare_prior_logdensity", math.nan))
    dyn_llike = initial - prior if math.isfinite(initial) and math.isfinite(prior) else math.nan
    row["dynare_implied_likelihood"] = dyn_llike
    row["pydsge_llike"] = pydsge_llike
    row["pydsge_minus_dynare_likelihood"] = pydsge_llike - dyn_llike if math.isfinite(dyn_llike) else math.nan
    row["abs_likelihood_residual"] = abs(row["pydsge_minus_dynare_likelihood"]) if math.isfinite(row["pydsge_minus_dynare_likelihood"]) else math.nan
    row["stdout_log"] = rel(LOGS / f"{label}_dynare_stdout.log")
    row["stderr_log"] = rel(LOGS / f"{label}_dynare_stderr.log")
    return row


def write_markdown(result: dict[str, Any]) -> None:
    verdict = result["verdict"]
    residual = result.get("abs_likelihood_residual", math.nan)
    PHASE_RESULT.write_text(
        "\n".join(
            [
                "# D248 Phase Result: D246 Zero-Shock Synthetic Preflight",
                "",
                "Date: 2026-06-30",
                "",
                f"Verdict: `{verdict}`",
                "",
                result["interpretation"],
                "",
                f"Absolute pydsge-Dynare likelihood residual: `{residual}`.",
                "",
                "Nonclaims: no posterior recovery, no publication-grade synthetic validation, no final BGS, no exact OBC, no effect-size validation, and no paper-error accusation.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    GAP_LEDGER.write_text(
        "\n".join(
            [
                "# D248 Gap Ledger Update",
                "",
                result["gap_ledger_text"],
                "",
                f"Next frontier: `{result['next_frontier']}`.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        "\n".join(["# Senior-PI Readout: D248", "", result["senior_pi_readout"], ""]),
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "\n".join(
            [
                "# D248 Node 001: Zero-Shock Synthetic Preflight",
                "",
                "Question: can the promoted D246 paper-shadow surface generate and replay a zero-shock synthetic known-truth path?",
                "",
                f"Verdict: `{verdict}`.",
                "",
                f"Evidence: `{rel(RESULT_JSON)}`.",
                "",
            ]
        ),
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    RUN.mkdir(parents=True, exist_ok=True)
    LOCAL.mkdir(parents=True, exist_ok=True)
    LOGS.mkdir(parents=True, exist_ok=True)
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D248",
        "objective": "zero-shock synthetic known-truth preflight for D246 paper-shadow candidate",
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "nonclaims": [
            "no_posterior_recovery",
            "no_publication_grade_synthetic_validation",
            "no_final_bgs",
            "no_exact_obc",
            "no_effect_size_validation",
            "no_paper_error_accusation",
        ],
    }
    try:
        required = [PLAN, D139A_SCRIPT, D246_YAML, D246_DATA, D246_MODE, D246_MOD, D247_RESULT]
        missing = [rel(path) for path in required if not path.exists()]
        if missing:
            raise RuntimeError(f"missing required inputs: {missing}")
        d247 = json.loads(D247_RESULT.read_text(encoding="utf-8"))
        if not d247.get("promoted"):
            raise RuntimeError("D247 did not promote D246; D248 should not run")

        shutil.copy2(D246_YAML, SYNTH_YAML)
        shutil.copy2(D246_MODE, SYNTH_MODE)
        mod, loaded, prior_names, raw_mode, _d139a = setup_d246_model()
        nobs = int(getattr(loaded, "shape", [186])[0])
        neps = len(getattr(mod, "shocks", []))
        state_dim = len(getattr(mod, "vv", []))
        source = {
            "pars": np.asarray(raw_mode, dtype=float).reshape(1, -1),
            "resid": np.zeros((1, nobs - 1, neps), dtype=float),
            "init": np.zeros((1, state_dim), dtype=float),
        }
        sim, _lk, flags = mod.simulate(source=source, verbose=False, debug=True)
        sim_arr = np.asarray(sim, dtype=float)
        obs_arr = np.asarray(mod.obs(sim_arr, pars=source["pars"]), dtype=float)
        dynare_csv_obs = np.vstack([obs_arr[0, :1, :], obs_arr[0]])
        synth_dates = pd.period_range("1973Q1", periods=nobs + 1, freq="Q").astype(str)
        synth_df = pd.DataFrame(dynare_csv_obs, columns=OBSERVABLES)
        synth_df.insert(0, "date", synth_dates)
        synth_df.to_csv(SYNTH_CSV, index=False)

        write_tsv(
            TRUTH_TSV,
            [{"index": idx, "parameter": name, "true_value": float(raw_mode[idx])} for idx, name in enumerate(prior_names)],
            ["index", "parameter", "true_value"],
        )
        write_tsv(
            OBS_TSV,
            [
                {
                    "observable": obs,
                    "mean": float(np.mean(obs_arr[0, :, idx])),
                    "std": float(np.std(obs_arr[0, :, idx])),
                    "min": float(np.min(obs_arr[0, :, idx])),
                    "max": float(np.max(obs_arr[0, :, idx])),
                    "all_finite": bool(np.isfinite(obs_arr[0, :, idx]).all()),
                }
                for idx, obs in enumerate(OBSERVABLES)
            ],
            ["observable", "mean", "std", "min", "max", "all_finite"],
        )

        synthetic_data = pd.DataFrame(obs_arr[0], columns=OBSERVABLES)
        synthetic_data.index = mod.data.index[:nobs]
        loaded_synth = mod.load_data(synthetic_data, start=str(synthetic_data.index[0].date()), end=str(synthetic_data.index[-1].date()))
        mod.prep_estim(N=350, seed=0, verbose=False, linear=True)
        obs_cov = mod.create_obs_cov(1e-1)
        for obs in ["FFR", "CB_Bonds_10Y", "CB_Loans", "CBL"]:
            obs_cov[mod.observables.index(obs), mod.observables.index(obs)] /= 1e1
        mod.filter.R = obs_cov
        lprior = float(mod.lprior(raw_mode))
        default_llike = float(mod.llike(raw_mode, mod.par_fix.copy(), True, False, mod.fdict["seed"]))
        default_lprob = float(mod.lprob(raw_mode, linear=True, verbose=False, lprob_seed="set"))
        d246_mod_text = D246_MOD.read_text(encoding="utf-8")
        _fixed_R, r_rows = set_fixed_R_from_dynare(mod, d246_mod_text)
        write_tsv(R_TSV, r_rows, ["observable", "default_R_diag", "fixed_R_diag", "dynare_stderr", "source"])
        fixed_llike = float(mod.llike(raw_mode, mod.par_fix.copy(), True, False, mod.fdict["seed"]))
        fixed_lprob = float(mod.lprob(raw_mode, linear=True, verbose=False, lprob_seed="set"))
        pydsge_rows = [
            {
                "label": "d248_paper_shadow_zero_shock_true_mode_default_R",
                "loaded_rows": int(getattr(loaded_synth, "shape", [0])[0]),
                "pydsge_lprior": lprior,
                "pydsge_llike": default_llike,
                "pydsge_raw_lprob": default_lprob,
                "components_all_finite": bool(np.isfinite([lprior, default_llike, default_lprob]).all()),
            },
            {
                "label": "d248_paper_shadow_zero_shock_true_mode_fixed_R",
                "loaded_rows": int(getattr(loaded_synth, "shape", [0])[0]),
                "pydsge_lprior": lprior,
                "pydsge_llike": fixed_llike,
                "pydsge_raw_lprob": fixed_lprob,
                "components_all_finite": bool(np.isfinite([lprior, fixed_llike, fixed_lprob]).all()),
            },
        ]
        pydsge_row = pydsge_rows[-1]
        write_tsv(PYDSGE_TSV, pydsge_rows, ["label", "loaded_rows", "pydsge_lprior", "pydsge_llike", "pydsge_raw_lprob", "components_all_finite"])
        fixed_llike_value = pydsge_row["pydsge_llike"]
        fixed_lprob_value = pydsge_row["pydsge_raw_lprob"]
        default_residual_explainer = default_llike

        SYNTH_MOD.write_text(patch_dynare_mod(d246_mod_text, SYNTH_CSV.stem, SYNTH_MODE.stem, nobs), encoding="utf-8")
        dynare_row = run_dynare("d248ps0", SYNTH_MOD, fixed_llike_value)
        write_tsv(
            DYNA_TSV,
            [dynare_row],
            [
                "label",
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
                "pydsge_llike",
                "pydsge_minus_dynare_likelihood",
                "abs_likelihood_residual",
                "stdout_log",
                "stderr_log",
            ],
        )

        generation_pass = bool(np.isfinite(sim_arr).all() and np.isfinite(obs_arr).all() and not np.asarray(flags).any())
        pydsge_pass = bool(pydsge_row["components_all_finite"])
        dynare_pass = bool(
            dynare_row["parser_returncode"] == 0
            and math.isfinite(float(dynare_row["dynare_initial_log_posterior_or_likelihood"]))
            and dynare_row["dynare_prior_status"] == "OK"
        )
        residual = float(dynare_row["abs_likelihood_residual"])
        parity_pass = bool(math.isfinite(residual) and residual <= PARITY_TOL)
        if generation_pass and pydsge_pass and dynare_pass and parity_pass:
            verdict = "D248_D246_ZERO_SHOCK_SYNTHETIC_PREFLIGHT_PASS_WITH_LIMITS"
            interpretation = "D248 generated a finite zero-shock D246 synthetic path and replayed it in Dynare with bridge-scale likelihood parity."
            next_frontier = "run a nonzero-shock D246 synthetic parity ladder before posterior recovery"
            exit_code = 0
        elif not generation_pass or not pydsge_pass:
            verdict = "D248_D246_ZERO_SHOCK_SYNTHETIC_BLOCKED_PYDSGE"
            interpretation = "D248 blocked in pydsge generation or pydsge evaluation."
            next_frontier = "localize pydsge synthetic generation/evaluation failure"
            exit_code = 1
        elif not dynare_pass:
            verdict = "D248_D246_ZERO_SHOCK_SYNTHETIC_BLOCKED_DYNARE"
            interpretation = "D248 pydsge generation/evaluation passed but Dynare replay or prior probe blocked."
            next_frontier = "repair D248 Dynare synthetic replay"
            exit_code = 1
        else:
            verdict = "D248_D246_ZERO_SHOCK_SYNTHETIC_PARITY_FAIL"
            interpretation = "D248 generated/evaluated the D246 synthetic path but pydsge-Dynare likelihood parity failed."
            next_frontier = "audit D248 measurement covariance, data window, and Dynare observation constants"
            exit_code = 2
        result.update(
            {
                "verdict": verdict,
                "interpretation": interpretation,
                "generation_pass": generation_pass,
                "pydsge_pass": pydsge_pass,
                "dynare_pass": dynare_pass,
                "parity_pass": parity_pass,
                "abs_likelihood_residual": residual,
                "simulate_shape": list(sim_arr.shape),
                "simulate_flags": np.asarray(flags).tolist(),
                "synthetic_obs_shape": list(obs_arr.shape),
                "nobs": nobs,
                "csv_rows_for_dynare": int(len(synth_df)),
                "state_dim": state_dim,
                "neps": neps,
                "pydsge_row": pydsge_row,
                "pydsge_rows": pydsge_rows,
                "dynare_row": dynare_row,
                "default_R_pydsge_llike": default_residual_explainer,
                "fixed_R_pydsge_llike": fixed_llike_value,
                "fixed_R_pydsge_raw_lprob": fixed_lprob_value,
                "artifacts": {
                    "synthetic_csv": rel(SYNTH_CSV),
                    "synthetic_mode": rel(SYNTH_MODE),
                    "synthetic_dynare_mod": rel(SYNTH_MOD),
                    "truth_table": rel(TRUTH_TSV),
                    "observable_summary": rel(OBS_TSV),
                    "pydsge_table": rel(PYDSGE_TSV),
                    "dynare_table": rel(DYNA_TSV),
                    "measurement_covariance_contract": rel(R_TSV),
                },
                "hashes": {
                    "synthetic_csv_sha256": sha256(SYNTH_CSV),
                    "synthetic_mod_sha256": sha256(SYNTH_MOD),
                    "synthetic_mode_sha256": sha256(SYNTH_MODE),
                },
                "next_frontier": next_frontier,
                "gap_ledger_text": (
                    f"D248 verdict `{verdict}`. The independent synthetic/known-truth blocker is narrowed for D246 only if the pass-with-limits verdict holds; it remains open for nonzero-shock/posterior recovery."
                ),
                "senior_pi_readout": (
                    f"{interpretation} This is only the zero-shock preflight for the D246 candidate. It does not close publication-grade synthetic validation or final BGS."
                ),
            }
        )
        return exit_code
    except Exception as exc:  # noqa: BLE001
        result.update(
            {
                "verdict": "D248_D246_ZERO_SHOCK_SYNTHETIC_BLOCKED_PYDSGE",
                "error_type": type(exc).__name__,
                "error": str(exc),
                "traceback_tail": traceback.format_exc().splitlines()[-40:],
                "interpretation": "D248 blocked before completing the zero-shock synthetic preflight.",
                "next_frontier": "repair D248 setup/generation before continuing validation",
                "gap_ledger_text": "D248 blocked before narrowing the synthetic known-truth blocker.",
                "senior_pi_readout": "D248 blocked before completing the zero-shock synthetic preflight.",
            }
        )
        return 1
    finally:
        result["elapsed_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        write_markdown(result)
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))


if __name__ == "__main__":
    raise SystemExit(main())
