#!/usr/bin/env python3
"""D183 intermediate-amplitude synthetic recovery and Dynare parity.

This is a bounded diagnostic. It does not run posterior MCMC and does not edit
source model/data/YAML files.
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

D139A = BASE / "bgs_d139a_pydsge_dynare_same_surface_replication_gate_2026_06_28"
D170 = BASE / "bgs_d170_committee_submission_blocker_closure_2026_06_29"
D182 = BASE / "bgs_d182_synthetic_amplitude_feasibility_ladder_2026_06_29"

D139A_SCRIPT = D139A / "run/d139a_same_surface_replication_gate.py"
D170_MODE = D170 / "local_inputs/d170_b16_synthetic_true_mode.mat"
D170_MOD = D170 / "local_inputs/d170_b16_synthetic_dynare_replay.mod"
D182_RESULT = D182 / "run/d182_synthetic_amplitude_feasibility_ladder_result.json"

RESULT_JSON = RUN / "d183_intermediate_amplitude_result.json"
TRUE_TSV = RUN / "d183_true_vector_reproduction.tsv"
PROFILE_TSV = RUN / "d183_profile_grid.tsv"
SEARCH_TSV = RUN / "d183_local_search_summary.tsv"
PYDSGE_TSV = RUN / "d183_pydsge_fixed_R_accounting.tsv"
DYNA_TSV = RUN / "d183_dynare_fixed_R_accounting.tsv"
SUMMARY_TSV = RUN / "d183_parity_summary.tsv"
PHASE_RESULT = PKG / "d183_phase_result.md"
READOUT = PKG / "senior_pi_readout_d183.md"
GAP_LEDGER = PKG / "d183_gap_ledger_update.md"
NODE_CARD = PKG / "node_cards/d183_node_001_intermediate_amplitude_recovery_parity.md"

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
PROFILE_PARAMS = ["sig_z", "sig_i", "sig_r", "rho", "phi_pi", "mean_Pi", "trend"]
PROFILE_FRACS = [-0.05, -0.02, -0.01, 0.0, 0.01, 0.02, 0.05]
SEARCH_STEPS = [0.02, 0.01]
MAX_COORD_PASSES = 2
D178_GAP_PER_OBS = 0.160096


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
        proc = subprocess.run(
            cmd,
            cwd=str(cwd),
            capture_output=True,
            text=True,
            timeout=timeout_seconds,
            check=False,
        )
        (LOGS / f"{label}_stdout.log").write_text(proc.stdout, encoding="utf-8")
        (LOGS / f"{label}_stderr.log").write_text(proc.stderr, encoding="utf-8")
        return proc.returncode, time.time() - started
    except subprocess.TimeoutExpired as exc:
        stdout = exc.stdout.decode() if isinstance(exc.stdout, bytes) else (exc.stdout or "")
        stderr = exc.stderr.decode() if isinstance(exc.stderr, bytes) else (exc.stderr or "")
        (LOGS / f"{label}_stdout.log").write_text(stdout, encoding="utf-8")
        (LOGS / f"{label}_stderr.log").write_text(stderr + "\nTIMEOUT_EXPIRED\n", encoding="utf-8")
        return 124, time.time() - started


def dynare_measurement_stderr() -> dict[str, float]:
    text = D170_MOD.read_text(encoding="utf-8")
    out: dict[str, float] = {}
    for match in re.finditer(r"var\s+([A-Za-z0-9_]+)\s*;\s*\n\s*stderr\s+([-+0-9.eE]+)\s*;", text):
        name, value = match.group(1), float(match.group(2))
        if name in OBSERVABLES:
            out[name] = value
    missing = sorted(set(OBSERVABLES) - set(out))
    if missing:
        raise RuntimeError(f"missing Dynare measurement stderr entries: {missing}")
    return out


def set_fixed_R(mod: Any) -> None:
    stderr = dynare_measurement_stderr()
    mod.filter.R = np.diag([stderr[obs] ** 2 for obs in OBSERVABLES])


def mode_vector_from_d139a(d139a: Any, prior_names: list[str]) -> np.ndarray:
    names, values = d139a.mode_names_values(D170_MODE)
    mapped = {d139a.SHOCK_NAME_MAP.get(name, name): float(value) for name, value in zip(names, values)}
    missing = [name for name in prior_names if name not in mapped]
    if missing:
        raise RuntimeError(f"mode vector missing pydsge prior names: {missing}")
    return np.asarray([mapped[name] for name in prior_names], dtype=float)


def support_adjust(vec: np.ndarray, names: list[str], idx: int) -> None:
    name = names[idx]
    if name.startswith("sig") or name in {"tpr_beta", "kap_tau"}:
        vec[idx] = max(float(vec[idx]), 1e-6)
    if name.startswith("rho") or name in {"h", "i_p", "i_w", "zeta_p", "zeta_w"}:
        vec[idx] = min(max(float(vec[idx]), 0.011), 0.989)
    if not np.isfinite(vec[idx]):
        raise RuntimeError(f"nonfinite candidate value for {name}")


def perturb(raw: np.ndarray, names: list[str], param: str, frac: float) -> np.ndarray:
    out = raw.copy()
    idx = names.index(param)
    base = float(raw[idx])
    out[idx] = base + (frac * base if abs(base) > 1e-8 else frac * 0.01)
    support_adjust(out, names, idx)
    return out


def dataframe_from_npz(npz_path: Path) -> pd.DataFrame:
    arrays = np.load(npz_path)
    obs = np.asarray(arrays["obs"], dtype=float)[0]
    idx = pd.period_range("1973Q2", periods=obs.shape[0], freq="Q").to_timestamp(how="start")
    data = pd.DataFrame(obs, columns=OBSERVABLES, index=idx)
    data.index.name = "date"
    return data


def setup_model_for_sample(d139a: Any, npz_path: Path):
    mod, _loaded, prior_names, _d91 = d139a.setup_pydsge_model()
    data = dataframe_from_npz(npz_path)
    loaded = mod.load_data(data, start=str(data.index[0].date()), end=str(data.index[-1].date()))
    mod.prep_estim(N=350, seed=0, verbose=False, linear=True)
    set_fixed_R(mod)
    raw_true = mode_vector_from_d139a(d139a, prior_names)
    return mod, loaded, prior_names, raw_true


def evaluate(mod: Any, raw: np.ndarray) -> dict[str, Any]:
    try:
        lprior = float(mod.lprior(raw))
        llike = float(mod.llike(raw, mod.par_fix.copy(), True, False, mod.fdict["seed"]))
        lprob = float(mod.lprob(raw, linear=True, verbose=False, lprob_seed="set"))
        return {
            "lprior": lprior,
            "llike": llike,
            "lprob": lprob,
            "finite": bool(np.isfinite([lprior, llike, lprob]).all()),
            "error": "",
        }
    except Exception as exc:  # noqa: BLE001
        return {
            "lprior": math.nan,
            "llike": math.nan,
            "lprob": math.nan,
            "finite": False,
            "error": f"{type(exc).__name__}: {exc}",
        }


def coordinate_search(mod: Any, names: list[str], raw_true: np.ndarray, sample: dict[str, Any], true_eval: dict[str, Any]) -> dict[str, Any]:
    current = raw_true.copy()
    current_eval = dict(true_eval)
    accepted = 0
    evaluations = 0
    displacement: dict[str, Any] = {}
    for step in SEARCH_STEPS:
        for _coord_pass in range(MAX_COORD_PASSES):
            improved = False
            for param in PROFILE_PARAMS:
                if param not in names:
                    continue
                best_vec = None
                best_eval = None
                for sign in [-1.0, 1.0]:
                    cand = perturb(current, names, param, sign * step)
                    ev = evaluate(mod, cand)
                    evaluations += 1
                    if ev["finite"] and (best_eval is None or ev["lprob"] > best_eval["lprob"]):
                        best_vec, best_eval = cand, ev
                if best_eval is not None and best_eval["lprob"] > current_eval["lprob"] + 1e-8:
                    current = best_vec
                    current_eval = best_eval
                    accepted += 1
                    improved = True
            if not improved:
                break
    for param in PROFILE_PARAMS:
        if param in names:
            idx = names.index(param)
            base = float(raw_true[idx])
            displacement[param] = {
                "true_value": base,
                "best_value": float(current[idx]),
                "relative_change": float((current[idx] - base) / base) if abs(base) > 1e-12 else math.nan,
            }
    nobs = int(sample["nobs"])
    gap = current_eval["lprob"] - true_eval["lprob"]
    return {
        "seed": int(sample["seed"]),
        "nobs": nobs,
        "scale": float(sample["scale"]),
        "evaluations": evaluations,
        "accepted_move_count": accepted,
        "true_lprior": true_eval["lprior"],
        "true_llike": true_eval["llike"],
        "true_lprob": true_eval["lprob"],
        "best_lprior": current_eval["lprior"],
        "best_llike": current_eval["llike"],
        "best_lprob": current_eval["lprob"],
        "best_minus_true_lprior": current_eval["lprior"] - true_eval["lprior"],
        "best_minus_true_llike": current_eval["llike"] - true_eval["llike"],
        "best_minus_true_lprob": gap,
        "best_minus_true_lprob_per_obs": gap / nobs if nobs else math.nan,
        "displacement_json": json.dumps(displacement, sort_keys=True),
    }


def write_dynare_csv(npz_path: Path, out_csv: Path) -> int:
    arrays = np.load(npz_path)
    obs = np.asarray(arrays["obs"], dtype=float)[0]
    nobs = int(obs.shape[0])
    dynare_obs = np.vstack([obs[:1, :], obs])
    dates = pd.period_range("1973Q1", periods=nobs + 1, freq="Q").astype(str)
    frame = pd.DataFrame(dynare_obs, columns=OBSERVABLES)
    frame.insert(0, "date", dates)
    frame.to_csv(out_csv, index=False)
    return nobs


def patch_dynare_mod(source: str, *, data_stem: str, mode_stem: str, nobs: int) -> str:
    text = source
    text = re.sub(r"datafile\s*=\s*'[^']+'", f"datafile='{data_stem}'", text)
    text = re.sub(r"mode_file\s*=\s*'[^']+'", f"mode_file='{mode_stem}'", text)
    text = re.sub(r"first_obs\s*=\s*[^,\)]+", "first_obs=2", text)
    text = re.sub(r"nobs\s*=\s*[^,\)]+", str(f"nobs={nobs}"), text)
    return (
        "// D183 intermediate-amplitude synthetic Dynare replay.\n"
        "// Package-local bounded no-MCMC objective replay using fixed-R contract.\n"
        + text
    )


def parse_initial_value(*paths: Path) -> float:
    chunks = []
    for path in paths:
        if path.exists():
            chunks.append(path.read_text(encoding="utf-8", errors="replace"))
    text = "\n".join(chunks)
    match = re.search(r"Initial value of the log posterior \(or likelihood\):\s*([-+0-9.eE]+)", text)
    return float(match.group(1)) if match else math.nan


def dynare_prior_probe(label: str, mode_path: Path, prior_dir_stem: str) -> dict[str, Any]:
    prior_def = LOCAL / prior_dir_stem / "prior" / "definition.mat"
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


def run_dynare(label: str, mod_path: Path, mode_path: Path, pydsge_llike: float) -> dict[str, Any]:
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
                    f"setenv('XDG_RUNTIME_DIR','/tmp/d183-{label}'); "
                    "addpath('/usr/lib/dynare/matlab'); "
                    f"dynare {mod_path.name} noclearall nograph nointeractive"
                ),
            ],
            f"{label}_dynare",
            900,
            LOCAL,
        )
        initial = parse_initial_value(LOCAL / f"{label}.log", LOGS / f"{label}_dynare_stdout.log", LOGS / f"{label}_dynare_stderr.log")
    row: dict[str, Any] = {
        "label": label,
        "parser_returncode": parser_rc,
        "parser_seconds": round(parser_seconds, 3),
        "dynare_returncode": dynare_rc,
        "dynare_seconds": round(dynare_seconds, 3) if isinstance(dynare_seconds, float) else dynare_seconds,
        "dynare_initial_log_posterior_or_likelihood": initial,
        "stdout_log": rel(LOGS / f"{label}_dynare_stdout.log"),
        "stderr_log": rel(LOGS / f"{label}_dynare_stderr.log"),
        "mod_path": rel(mod_path),
    }
    row.update(dynare_prior_probe(label, mode_path, prior_dir_stem=mod_path.stem))
    prior = float(row.get("dynare_prior_logdensity", math.nan))
    dyn_llike = initial - prior if math.isfinite(initial) and math.isfinite(prior) else math.nan
    row["dynare_implied_likelihood"] = dyn_llike
    row["pydsge_llike"] = pydsge_llike
    row["pydsge_minus_dynare_likelihood"] = pydsge_llike - dyn_llike if math.isfinite(dyn_llike) else math.nan
    row["abs_likelihood_residual"] = abs(row["pydsge_minus_dynare_likelihood"]) if math.isfinite(row["pydsge_minus_dynare_likelihood"]) else math.nan
    return row


def accepted_d182_samples() -> list[dict[str, Any]]:
    d182 = json.loads(D182_RESULT.read_text(encoding="utf-8"))
    rows = []
    for row in d182.get("attempt_rows", []):
        if (
            row.get("status") == "ACCEPT_FINITE_NONZERO"
            and bool(row.get("finite"))
            and row.get("flag_any") is False
            and abs(float(row.get("scale", math.nan)) - 0.15) < 1e-12
        ):
            npz_path = ROOT / row["npz_path"]
            if not npz_path.exists():
                raise RuntimeError(f"missing D182 accepted npz: {npz_path}")
            rows.append({"seed": int(row["seed"]), "nobs": int(row["nobs"]), "scale": float(row["scale"]), "npz_path": npz_path})
    rows.sort(key=lambda item: item["seed"])
    return rows


def write_text_artifacts(result: dict[str, Any]) -> None:
    verdict = result.get("verdict", "UNKNOWN")
    recovery = result.get("recovery_classification", "UNKNOWN")
    parity = result.get("parity_classification", "UNKNOWN")
    explanation = result.get("classification_explanation", "")
    worst = result.get("worst_abs_likelihood_residual", math.nan)
    mean_gap_per_obs = result.get("mean_best_minus_true_lprob_per_obs", math.nan)
    PHASE_RESULT.write_text(
        "# D183 Intermediate-Amplitude Recovery And Dynare Parity Phase Result\n\n"
        f"Date: 2026-06-29\n\nVerdict: `{verdict}`\n\n"
        f"Recovery classification: `{recovery}`\n\n"
        f"Parity classification: `{parity}`\n\n"
        f"Mean best-minus-true local posterior gap per observation: `{mean_gap_per_obs}`.\n\n"
        f"Worst pydsge-Dynare fixed-R likelihood residual: `{worst}` log units.\n\n"
        f"{explanation}\n\n"
        "D183 is an intermediate-amplitude diagnostic. It is not posterior MCMC, publication-grade recovery, or committee readiness.\n",
        encoding="utf-8",
    )
    READOUT.write_text(
        "# Senior PI Readout D183\n\n"
        f"D183 verdict: `{verdict}`.\n\n"
        f"Recovery: `{recovery}`. Parity: `{parity}`.\n\n"
        f"Mean recovery gap per observation: `{mean_gap_per_obs}`. Worst likelihood residual: `{worst}`.\n\n"
        f"{explanation}\n\n"
        "The synthetic known-truth blocker remains open unless a later publication-grade recovery or accepted equivalent validation passes.\n",
        encoding="utf-8",
    )
    GAP_LEDGER.write_text(
        "# D183 Gap Ledger Update\n\n"
        f"Verdict: `{verdict}`.\n\n"
        f"Recovery classification: `{recovery}`.\n\n"
        f"Parity classification: `{parity}`.\n\n"
        "D183 updates the independent synthetic-data blocker using D182 scale-0.15 paths.\n",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "# D183 Node 001: Intermediate-Amplitude Recovery And Parity\n\n"
        "Hypothesis: D182 scale-0.15 paths preserve fixed-R Dynare parity and improve known-vector recovery geometry.\n\n"
        f"Verdict: `{verdict}`.\n\nEvidence: `{rel(RESULT_JSON)}`.\n",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    RUN.mkdir(parents=True, exist_ok=True)
    LOCAL.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D183",
        "objective": "intermediate-amplitude synthetic recovery geometry and Dynare parity",
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "nonclaims": [
            "no_publication_grade_synthetic_recovery",
            "no_posterior_mcmc",
            "no_committee_submission_readiness",
            "no_final_bgs_truth",
            "no_paper_error_claim",
            "no_source_yaml_data_model_edit",
        ],
    }
    true_rows: list[dict[str, Any]] = []
    profile_rows: list[dict[str, Any]] = []
    search_rows: list[dict[str, Any]] = []
    pydsge_rows: list[dict[str, Any]] = []
    dynare_rows: list[dict[str, Any]] = []
    summary_rows: list[dict[str, Any]] = []
    try:
        missing = [path for path in [D139A_SCRIPT, D170_MODE, D170_MOD, D182_RESULT] if not path.exists()]
        if missing:
            result["verdict"] = "D183_BLOCKED_MISSING_REQUIRED_INPUTS"
            result["missing"] = [rel(path) for path in missing]
            return 1
        samples = accepted_d182_samples()
        if len(samples) < 2:
            result["verdict"] = "D183_BLOCKED_INSUFFICIENT_ACCEPTED_D182_SAMPLES"
            result["accepted_sample_count"] = len(samples)
            return 1

        d139a = load_module(D139A_SCRIPT, "d183_d139a_bridge")
        shutil.copy2(D170_MODE, LOCAL / D170_MODE.name)
        mod_source = D170_MOD.read_text(encoding="utf-8")

        for sample in samples:
            seed = int(sample["seed"])
            nobs = int(sample["nobs"])
            npz_path = Path(sample["npz_path"])
            mod, loaded, prior_names, raw_true = setup_model_for_sample(d139a, npz_path)
            true_eval = evaluate(mod, raw_true)
            true_rows.append(
                {
                    "seed": seed,
                    "nobs": nobs,
                    "scale": sample["scale"],
                    "npz_path": rel(npz_path),
                    "loaded_rows": int(getattr(loaded, "shape", [0])[0]),
                    "true_lprior": true_eval["lprior"],
                    "true_llike": true_eval["llike"],
                    "true_lprob": true_eval["lprob"],
                    "true_finite": true_eval["finite"],
                    "error": true_eval["error"],
                }
            )
            pydsge_rows.append(
                {
                    "seed": seed,
                    "nobs": nobs,
                    "scale": sample["scale"],
                    "npz_path": rel(npz_path),
                    "loaded_rows": int(getattr(loaded, "shape", [0])[0]),
                    "pydsge_lprior": true_eval["lprior"],
                    "pydsge_llike": true_eval["llike"],
                    "pydsge_raw_lprob": true_eval["lprob"],
                    "pydsge_finite": true_eval["finite"],
                }
            )
            profile_rows.append(
                {
                    "seed": seed,
                    "nobs": nobs,
                    "scale": sample["scale"],
                    "param": "TRUE",
                    "frac": 0.0,
                    "lprior": true_eval["lprior"],
                    "llike": true_eval["llike"],
                    "lprob": true_eval["lprob"],
                    "delta_lprob_from_true": 0.0,
                    "finite": true_eval["finite"],
                    "error": true_eval["error"],
                }
            )
            for param in PROFILE_PARAMS:
                if param not in prior_names:
                    continue
                for frac in PROFILE_FRACS:
                    vec = perturb(raw_true, prior_names, param, frac)
                    ev = evaluate(mod, vec)
                    profile_rows.append(
                        {
                            "seed": seed,
                            "nobs": nobs,
                            "scale": sample["scale"],
                            "param": param,
                            "frac": frac,
                            "lprior": ev["lprior"],
                            "llike": ev["llike"],
                            "lprob": ev["lprob"],
                            "delta_lprob_from_true": ev["lprob"] - true_eval["lprob"] if ev["finite"] else math.nan,
                            "finite": ev["finite"],
                            "error": ev["error"],
                        }
                    )
            search_rows.append(coordinate_search(mod, prior_names, raw_true, sample, true_eval))

            sample_index = len(summary_rows) + 1
            label = f"d183s{sample_index}"
            csv_path = LOCAL / f"{label}_synthetic.csv"
            csv_nobs = write_dynare_csv(npz_path, csv_path)
            if csv_nobs != nobs:
                raise RuntimeError(f"D182 nobs mismatch for seed {seed}: manifest={nobs}, npz={csv_nobs}")
            mode_path = LOCAL / D170_MODE.name
            mod_path = LOCAL / f"{label}.mod"
            mod_path.write_text(patch_dynare_mod(mod_source, data_stem=csv_path.stem, mode_stem=mode_path.stem, nobs=nobs), encoding="utf-8")
            drow = run_dynare(label, mod_path, mode_path, true_eval["llike"])
            drow.update({"seed": seed, "nobs": nobs, "scale": sample["scale"], "synthetic_csv": rel(csv_path)})
            dynare_rows.append(drow)
            summary_rows.append(
                {
                    "seed": seed,
                    "nobs": nobs,
                    "scale": sample["scale"],
                    "pydsge_llike": true_eval["llike"],
                    "dynare_implied_likelihood": drow["dynare_implied_likelihood"],
                    "abs_likelihood_residual": drow["abs_likelihood_residual"],
                    "parser_returncode": drow["parser_returncode"],
                    "dynare_returncode": drow["dynare_returncode"],
                    "dynare_prior_status": drow["dynare_prior_status"],
                    "pydsge_finite": true_eval["finite"],
                }
            )

        write_tsv(TRUE_TSV, true_rows, ["seed", "nobs", "scale", "npz_path", "loaded_rows", "true_lprior", "true_llike", "true_lprob", "true_finite", "error"])
        write_tsv(PROFILE_TSV, profile_rows, ["seed", "nobs", "scale", "param", "frac", "lprior", "llike", "lprob", "delta_lprob_from_true", "finite", "error"])
        write_tsv(SEARCH_TSV, search_rows, ["seed", "nobs", "scale", "evaluations", "accepted_move_count", "true_lprior", "true_llike", "true_lprob", "best_lprior", "best_llike", "best_lprob", "best_minus_true_lprior", "best_minus_true_llike", "best_minus_true_lprob", "best_minus_true_lprob_per_obs", "displacement_json"])
        write_tsv(PYDSGE_TSV, pydsge_rows, ["seed", "nobs", "scale", "npz_path", "loaded_rows", "pydsge_lprior", "pydsge_llike", "pydsge_raw_lprob", "pydsge_finite"])
        write_tsv(
            DYNA_TSV,
            dynare_rows,
            [
                "seed",
                "nobs",
                "scale",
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
                "synthetic_csv",
                "mod_path",
                "stdout_log",
                "stderr_log",
            ],
        )
        write_tsv(SUMMARY_TSV, summary_rows, ["seed", "nobs", "scale", "pydsge_llike", "dynare_implied_likelihood", "abs_likelihood_residual", "parser_returncode", "dynare_returncode", "dynare_prior_status", "pydsge_finite"])

        true_ok = all(bool(row["true_finite"]) for row in true_rows)
        residuals = [float(row["abs_likelihood_residual"]) for row in summary_rows]
        worst = max(residuals) if residuals else math.nan
        dynare_objective_available = all(
            row["parser_returncode"] == 0
            and row["dynare_prior_status"] == "OK"
            and math.isfinite(float(row["dynare_implied_likelihood"]))
            for row in summary_rows
        )
        dynare_clean_exit = all(row["dynare_returncode"] == 0 for row in summary_rows)
        parity_pass = dynare_objective_available and true_ok and math.isfinite(worst) and worst < 1.0
        teardown_warning = parity_pass and not dynare_clean_exit

        gap_per_obs_values = [float(row["best_minus_true_lprob_per_obs"]) for row in search_rows if math.isfinite(float(row["best_minus_true_lprob_per_obs"]))]
        mean_gap_per_obs = float(np.mean(gap_per_obs_values)) if gap_per_obs_values else math.nan
        total_gap = float(np.mean([float(row["best_minus_true_lprob"]) for row in search_rows])) if search_rows else math.nan
        improvement_threshold = 0.5 * D178_GAP_PER_OBS
        if not true_ok:
            recovery_classification = "intermediate_amplitude_true_vector_evaluation_blocked"
            explanation = "At least one D182 scale-0.15 path had nonfinite pydsge true-vector evaluation."
        elif math.isfinite(mean_gap_per_obs) and mean_gap_per_obs < improvement_threshold:
            recovery_classification = "intermediate_amplitude_recovery_improves"
            explanation = (
                f"Mean best-minus-true local posterior gap per observation is {mean_gap_per_obs:.6g}, "
                f"below half the D178 benchmark {D178_GAP_PER_OBS:.6g}."
            )
        else:
            recovery_classification = "intermediate_amplitude_recovery_still_open"
            explanation = (
                f"Mean best-minus-true local posterior gap per observation is {mean_gap_per_obs:.6g}, "
                f"not below half the D178 benchmark {D178_GAP_PER_OBS:.6g}; local recovery remains open."
            )
        if parity_pass:
            parity_classification = "intermediate_amplitude_parity_pass_with_dynare_teardown_warning" if teardown_warning else "intermediate_amplitude_parity_pass"
        else:
            parity_classification = "intermediate_amplitude_parity_blocked"
        verdict = (
            "D183_INTERMEDIATE_AMPLITUDE_PARITY_PASS_RECOVERY_STILL_OPEN"
            if parity_pass and recovery_classification == "intermediate_amplitude_recovery_still_open"
            else "D183_INTERMEDIATE_AMPLITUDE_PARITY_AND_RECOVERY_IMPROVEMENT_NOMINATED"
            if parity_pass and recovery_classification == "intermediate_amplitude_recovery_improves"
            else "D183_INTERMEDIATE_AMPLITUDE_BLOCKED_WITH_EXACT_NEXT_NODE"
        )
        result.update(
            {
                "verdict": verdict,
                "accepted_samples": [{"seed": row["seed"], "nobs": row["nobs"], "scale": row["scale"], "npz_path": rel(row["npz_path"])} for row in samples],
                "true_ok": true_ok,
                "summary_rows": summary_rows,
                "search_rows": search_rows,
                "mean_best_minus_true_lprob": total_gap,
                "mean_best_minus_true_lprob_per_obs": mean_gap_per_obs,
                "recovery_classification": recovery_classification,
                "parity_classification": parity_classification,
                "classification_explanation": explanation,
                "worst_abs_likelihood_residual": worst,
                "dynare_objective_available": dynare_objective_available,
                "dynare_clean_exit": dynare_clean_exit,
                "dynare_teardown_warning": teardown_warning,
                "parity_pass": parity_pass,
                "committee_blocker_status": "open",
                "next_frontier": (
                    "posterior or identification protocol for known-truth recovery"
                    if parity_pass
                    else "inspect D183 Dynare/parity rows before recovery interpretation"
                ),
                "artifacts": {
                    "true_vector_reproduction": rel(TRUE_TSV),
                    "profile_grid": rel(PROFILE_TSV),
                    "local_search_summary": rel(SEARCH_TSV),
                    "pydsge_accounting": rel(PYDSGE_TSV),
                    "dynare_accounting": rel(DYNA_TSV),
                    "parity_summary": rel(SUMMARY_TSV),
                    "phase_result": rel(PHASE_RESULT),
                    "senior_pi_readout": rel(READOUT),
                    "gap_ledger": rel(GAP_LEDGER),
                    "node_card": rel(NODE_CARD),
                },
                "hashes": {
                    "d170_mode_sha256": sha256(D170_MODE),
                    "d170_mod_sha256": sha256(D170_MOD),
                    "d182_result_sha256": sha256(D182_RESULT),
                },
            }
        )
        return 0 if parity_pass else 1
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D183_INTERMEDIATE_AMPLITUDE_BLOCKED_WITH_EXCEPTION"
        result["recovery_classification"] = "runtime_or_protocol_blocker"
        result["parity_classification"] = "runtime_or_protocol_blocker"
        result["error_type"] = type(exc).__name__
        result["error"] = str(exc)
        result["next_frontier"] = "repair D183 script before interpreting intermediate-amplitude synthetic evidence"
        return 1
    finally:
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        write_text_artifacts(result)
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))


if __name__ == "__main__":
    raise SystemExit(main())
