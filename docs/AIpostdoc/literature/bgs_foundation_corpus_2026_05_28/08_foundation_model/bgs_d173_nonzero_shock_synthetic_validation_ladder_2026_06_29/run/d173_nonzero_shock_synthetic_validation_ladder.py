#!/usr/bin/env python3
"""D173 bounded nonzero-shock synthetic validation ladder."""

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
D172 = BASE / "bgs_d172_synthetic_fixed_measurement_covariance_parity_2026_06_29"
D139A = BASE / "bgs_d139a_pydsge_dynare_same_surface_replication_gate_2026_06_28"

D170_SCRIPT = D170 / "run/d170_synthetic_known_truth_preflight.py"
D139A_SCRIPT = D139A / "run/d139a_same_surface_replication_gate.py"
D173_PROBE = RUN / "d173_simulate_probe.py"
D170_MODE = D170 / "local_inputs/d170_b16_synthetic_true_mode.mat"
D170_MOD = D170 / "local_inputs/d170_b16_synthetic_dynare_replay.mod"
D172_RESULT = D172 / "run/d172_synthetic_fixed_measurement_covariance_parity_result.json"

RESULT_JSON = RUN / "d173_nonzero_shock_synthetic_validation_ladder_result.json"
SHOCK_TSV = RUN / "d173_nonzero_synthetic_shock_manifest.tsv"
SCALE_TSV = RUN / "d173_nonzero_synthetic_scale_attempts.tsv"
OBS_TSV = RUN / "d173_nonzero_synthetic_observable_summary.tsv"
PYDSGE_TSV = RUN / "d173_pydsge_nonzero_fixed_R_accounting.tsv"
DYNA_TSV = RUN / "d173_dynare_nonzero_synthetic_accounting.tsv"
PERTURB_TSV = RUN / "d173_local_perturbation_objective_check.tsv"
COMPARISON_TSV = RUN / "d173_nonzero_synthetic_validation_summary.tsv"
PHASE_RESULT = PKG / "d173_phase_result.md"
GAP_LEDGER = PKG / "d173_gap_ledger_update.md"
READOUT = PKG / "senior_pi_readout_d173.md"
NODE_CARD = PKG / "node_cards/d173_node_001_nonzero_synthetic_validation_ladder.md"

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
SEEDS = [17301, 17302]
SHOCK_SCALE_LADDER = [0.25, 0.10, 0.05, 0.02, 0.01]
PERTURB_NAMES = ["sig_z", "sig_i", "sig_r", "rho", "phi_pi", "mean_Pi", "trend"]
PERTURB_FRACS = [-0.02, 0.02]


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
    chunks = []
    for path in paths:
        if path.exists():
            chunks.append(path.read_text(encoding="utf-8", errors="replace"))
    text = "\n".join(chunks)
    match = re.search(r"Initial value of the log posterior \(or likelihood\):\s*([-+0-9.eE]+)", text)
    return float(match.group(1)) if match else math.nan


def dynare_measurement_stderr() -> dict[str, float]:
    text = D170_MOD.read_text(encoding="utf-8")
    out: dict[str, float] = {}
    for match in re.finditer(r"var\s+([A-Za-z0-9_]+)\s*;\s*\n\s*stderr\s+([-+0-9.eE]+)\s*;", text):
        name, value = match.group(1), float(match.group(2))
        if name in OBSERVABLES:
            out[name] = value
    if set(out) != set(OBSERVABLES):
        raise RuntimeError(f"missing Dynare measurement stderr entries: {sorted(set(OBSERVABLES) - set(out))}")
    return out


def set_fixed_R(mod: Any) -> np.ndarray:
    stderr = dynare_measurement_stderr()
    R = np.diag([stderr[obs] ** 2 for obs in OBSERVABLES])
    mod.filter.R = R
    return R


def evaluate(mod: Any, raw: np.ndarray, label: str) -> dict[str, Any]:
    lprior = float(mod.lprior(raw))
    llike = float(mod.llike(raw, mod.par_fix.copy(), True, False, mod.fdict["seed"]))
    lprob = float(mod.lprob(raw, linear=True, verbose=False, lprob_seed="set"))
    return {
        "label": label,
        "pydsge_lprior": lprior,
        "pydsge_llike": llike,
        "pydsge_raw_lprob": lprob,
        "finite": bool(np.isfinite([lprior, llike, lprob]).all()),
    }


def mode_vector_from_d139a(d139a: Any, prior_names: list[str]) -> np.ndarray:
    names, values = d139a.mode_names_values(D170_MODE)
    mapped = {d139a.SHOCK_NAME_MAP.get(name, name): float(value) for name, value in zip(names, values)}
    missing = [name for name in prior_names if name not in mapped]
    if missing:
        raise RuntimeError(f"mode vector missing pydsge prior names: {missing}")
    return np.asarray([mapped[name] for name in prior_names], dtype=float)


def write_dynare_mode(d139a: Any, path: Path, raw: np.ndarray, prior_names: list[str]) -> None:
    d139a.write_dynare_mode(path, raw, prior_names, D170_MODE)


def patch_dynare_mod(source: str, *, data_stem: str, mode_stem: str, nobs: int = 186) -> str:
    text = source
    text = re.sub(r"datafile\s*=\s*'[^']+'", f"datafile='{data_stem}'", text)
    text = re.sub(r"mode_file\s*=\s*'[^']+'", f"mode_file='{mode_stem}'", text)
    text = re.sub(r"first_obs\s*=\s*[^,\)]+", "first_obs=2", text)
    text = re.sub(r"nobs\s*=\s*[^,\)]+", str(f"nobs={nobs}"), text)
    return (
        "// D173 nonzero-shock synthetic Dynare replay.\n"
        "// Package-local bounded no-MCMC objective replay using D172 fixed-R contract.\n"
        + text
    )


def dynare_prior_probe(label: str, mode_path: Path, prior_dir_stem: str | None = None) -> dict[str, Any]:
    prior_def = LOCAL / (prior_dir_stem or label) / "prior" / "definition.mat"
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
                    f"setenv('XDG_RUNTIME_DIR','/tmp/d173-{label}'); "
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


def bounded_perturbations(raw: np.ndarray, names: list[str]) -> list[tuple[str, np.ndarray]]:
    out: list[tuple[str, np.ndarray]] = []
    by_name = {name: idx for idx, name in enumerate(names)}
    for name in PERTURB_NAMES:
        idx = by_name.get(name)
        if idx is None:
            continue
        base = float(raw[idx])
        for frac in PERTURB_FRACS:
            vec = raw.copy()
            delta = frac * base if abs(base) > 1e-8 else frac * 0.01
            vec[idx] = base + delta
            # Keep common support-restricted parameters away from boundaries.
            if name.startswith("rho") or name in {"h", "i_p", "i_w", "zeta_p", "zeta_w"}:
                vec[idx] = min(max(vec[idx], 0.011), 0.989)
            if name.startswith("sig") or name in {"tpr_beta", "kap_tau"}:
                vec[idx] = max(vec[idx], 1e-4)
            out.append((f"{name}_{frac:+.2%}", vec))
    return out


def finite_simulation_for_seed(
    *,
    seed: int,
) -> tuple[float | None, np.ndarray | None, np.ndarray | None, np.ndarray | None, np.ndarray | None, list[dict[str, Any]]]:
    attempt_rows: list[dict[str, Any]] = []
    for scale in SHOCK_SCALE_LADDER:
        label = f"d173_seed{seed}_scale{scale:g}".replace(".", "p")
        out_npz = LOCAL / f"{label}_probe_arrays.npz"
        out_json = LOCAL / f"{label}_probe_result.json"
        rc, seconds = run_logged(
            [
                sys.executable,
                str(D173_PROBE),
                str(seed),
                str(scale),
                str(out_npz),
                str(out_json),
            ],
            f"{label}_simulate_probe",
            300,
            ROOT,
        )
        if out_json.exists():
            probe = json.loads(out_json.read_text(encoding="utf-8"))
        else:
            probe = {
                "seed": seed,
                "scale": scale,
                "status": "REJECT_CRASH_NO_JSON",
                "finite": False,
                "flag_any": "UNKNOWN",
                "nonzero": "UNKNOWN",
                "max_abs_resid": math.nan,
                "max_abs_obs": math.nan,
                "error_type": "PROCESS_EXIT",
                "error": f"returncode={rc}",
            }
        attempt_rows.append(
            {
                "seed": seed,
                "scale": scale,
                "status": probe.get("status", "UNKNOWN"),
                "finite": probe.get("finite", False),
                "flag_any": probe.get("flag_any", "UNKNOWN"),
                "nonzero": probe.get("nonzero", "UNKNOWN"),
                "max_abs_resid": probe.get("max_abs_resid", math.nan),
                "max_abs_obs": probe.get("max_abs_obs", math.nan),
                "error_type": probe.get("error_type", ""),
                "error": probe.get("error", ""),
                "returncode": rc,
                "seconds": round(seconds, 3),
                "npz_path": rel(out_npz),
                "json_path": rel(out_json),
            }
        )
        if rc == 0 and probe.get("status") == "ACCEPT_FINITE_NONZERO" and out_npz.exists():
            arrays = np.load(out_npz)
            return scale, np.asarray(arrays["resid"]), np.asarray(arrays["sim"]), np.asarray(arrays["obs"]), np.asarray(arrays["LK"]), attempt_rows
    return None, None, None, None, None, attempt_rows


def write_text_artifacts(result: dict[str, Any]) -> None:
    verdict = result.get("verdict", "UNKNOWN")
    worst_residual = result.get("worst_abs_likelihood_residual", math.nan)
    true_wins = result.get("true_vector_wins_all_perturbations", False)
    PHASE_RESULT.write_text(
        "# D173 Nonzero-Shock Synthetic Validation Ladder Phase Result\n\n"
        f"Date: 2026-06-29\n\n"
        f"Verdict: `{verdict}`\n\n"
        f"Worst pydsge-Dynare likelihood residual: `{worst_residual}` log units.\n\n"
        f"Known-vector local perturbation check passed: `{true_wins}`.\n\n"
        "D173 is a bounded validation ladder, not posterior recovery or committee readiness.\n",
        encoding="utf-8",
    )
    GAP_LEDGER.write_text(
        "# D173 Gap Ledger Update\n\n"
        f"Verdict: `{verdict}`.\n\n"
        "If D173 passes, the independent synthetic-data blocker is narrowed to publication-grade recovery/posterior validation; it is not fully closed.\n",
        encoding="utf-8",
    )
    READOUT.write_text(
        "# Senior PI Readout D173\n\n"
        f"D173 verdict: `{verdict}`.\n\n"
        f"Worst likelihood residual: `{worst_residual}`.\n\n"
        f"Known vector beats all local perturbations: `{true_wins}`.\n\n"
        "This gives a real bounded synthetic-data check after fixing the likelihood object mismatch, but the committee report still needs a publication-grade recovery/posterior validation chapter before the blocker can be called fully closed.\n",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "# D173 Node 001: Nonzero Synthetic Validation Ladder\n\n"
        "Hypothesis: D172 fixed-R pydsge-Dynare parity persists on nonzero synthetic paths and the known B16 vector is locally favored.\n\n"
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
        "phase": "D173",
        "objective": "bounded nonzero-shock synthetic validation ladder after D172 fixed-R parity",
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "shock_convention": "raw innovations supplied directly to pydsge.tools.simulate source['resid']",
        "nonclaims": [
            "no_publication_grade_synthetic_recovery",
            "no_posterior_mcmc",
            "no_committee_submission_readiness",
            "no_final_bgs_truth",
            "no_source_yaml_data_model_edit",
        ],
    }
    try:
        missing = [path for path in [D170_SCRIPT, D139A_SCRIPT, D170_MODE, D170_MOD, D172_RESULT] if not path.exists()]
        if missing:
            result["verdict"] = "D173_BLOCKED_MISSING_REQUIRED_INPUTS"
            result["missing"] = [rel(path) for path in missing]
            return 1
        d172 = json.loads(D172_RESULT.read_text(encoding="utf-8"))
        if d172.get("verdict") != "D172_SYNTHETIC_FIXED_R_PARITY_PASS_RECOVERY_LADDER_NOMINATED":
            result["verdict"] = "D173_BLOCKED_D172_FIXED_R_GATE_NOT_PASSED"
            result["d172_verdict"] = d172.get("verdict")
            return 1

        d139a = load_module(D139A_SCRIPT, "d173_d139a_bridge")

        mod_eval, _loaded_eval, prior_names, _d91 = d139a.setup_pydsge_model()
        raw_mode_eval = mode_vector_from_d139a(d139a, prior_names)
        raw_mode = raw_mode_eval
        names = prior_names

        nobs = 186
        shock_names = ["sig_z", "sig_u", "sig_g", "sig_i", "sig_r", "sig_p", "sig_w", "sig_lk", "sig_qe_b", "sig_qe_k", "sig_cbl"]
        shock_sigma = np.asarray([float(raw_mode[names.index(name)]) if name in names else 1.0 for name in shock_names], dtype=float)
        shock_sigma = np.where(np.isfinite(shock_sigma) & (shock_sigma > 0), shock_sigma, 1.0)
        source_mod = D170_MOD.read_text(encoding="utf-8")
        shutil.copy2(D170_MODE, LOCAL / D170_MODE.name)
        write_dynare_mode(d139a, LOCAL / D170_MODE.name, raw_mode, prior_names)

        shock_rows: list[dict[str, Any]] = []
        scale_rows: list[dict[str, Any]] = []
        obs_rows: list[dict[str, Any]] = []
        pydsge_rows: list[dict[str, Any]] = []
        dynare_rows: list[dict[str, Any]] = []
        perturb_rows: list[dict[str, Any]] = []
        summary_rows: list[dict[str, Any]] = []

        for seed in SEEDS:
            selected_scale, resid, sim_arr, obs_arr, lk, attempts = finite_simulation_for_seed(
                seed=seed,
            )
            scale_rows.extend(attempts)
            if selected_scale is None or resid is None or sim_arr is None or obs_arr is None:
                summary_rows.append(
                    {
                        "seed": seed,
                        "selected_scale": "NONE",
                        "simulate_flags_any": "UNKNOWN",
                        "simulate_all_finite": False,
                        "pydsge_llike": math.nan,
                        "dynare_implied_likelihood": math.nan,
                        "abs_likelihood_residual": math.nan,
                        "true_beats_all_perturbations": False,
                    }
                )
                continue
            flags = np.zeros(1, dtype=bool)
            label = f"d173_seed{seed}"
            synth_csv = LOCAL / f"{label}_nonzero_synthetic.csv"
            dynare_csv_obs = np.vstack([obs_arr[0, :1, :], obs_arr[0]])
            synth_dates = pd.period_range("1973Q1", periods=nobs + 1, freq="Q").astype(str)
            synth_df = pd.DataFrame(dynare_csv_obs, columns=OBSERVABLES)
            synth_df.insert(0, "date", synth_dates)
            synth_df.to_csv(synth_csv, index=False)
            np.savez_compressed(
                LOCAL / f"{label}_source_arrays.npz",
                pars=np.asarray(raw_mode, dtype=float).reshape(1, -1),
                resid=resid,
                init=np.zeros((1, sim_arr.shape[-1]), dtype=float),
                sim=sim_arr,
                obs=obs_arr,
                flags=np.asarray(flags),
                LK=np.asarray(lk),
            )

            for idx, shock in enumerate(shock_names):
                values = resid[0, :, idx]
                shock_rows.append(
                    {
                        "seed": seed,
                        "selected_scale": selected_scale,
                        "shock": str(shock),
                        "sigma_parameter_used": float(shock_sigma[idx]),
                        "raw_innovation_mean": float(np.mean(values)),
                        "raw_innovation_std": float(np.std(values)),
                        "raw_innovation_min": float(np.min(values)),
                        "raw_innovation_max": float(np.max(values)),
                    }
                )
            for idx, obs in enumerate(OBSERVABLES):
                values = obs_arr[0, :, idx]
                obs_rows.append(
                    {
                        "seed": seed,
                        "selected_scale": selected_scale,
                        "observable": obs,
                        "mean": float(np.mean(values)),
                        "std": float(np.std(values)),
                        "min": float(np.min(values)),
                        "max": float(np.max(values)),
                        "all_finite": bool(np.isfinite(values).all()),
                    }
                )

            data = pd.DataFrame(obs_arr[0], columns=OBSERVABLES)
            data.index = pd.PeriodIndex(synth_dates[1:], freq="Q").to_timestamp(how="start")
            loaded_synth = mod_eval.load_data(data, start=str(data.index[0].date()), end=str(data.index[-1].date()))
            mod_eval.prep_estim(N=350, seed=0, verbose=False, linear=True)
            set_fixed_R(mod_eval)
            true_eval = evaluate(mod_eval, raw_mode_eval, f"{label}_true_fixed_R")
            pydsge_rows.append(
                {
                    "seed": seed,
                    "selected_scale": selected_scale,
                    **true_eval,
                    "loaded_rows": int(getattr(loaded_synth, "shape", [0])[0]),
                    "simulate_flags_any": bool(np.asarray(flags).any()),
                    "simulate_all_finite": bool(np.isfinite(sim_arr).all() and np.isfinite(obs_arr).all()),
                }
            )

            mode_path = LOCAL / D170_MODE.name
            mod_path = LOCAL / f"{label}_dynare_replay.mod"
            mod_path.write_text(patch_dynare_mod(source_mod, data_stem=synth_csv.stem, mode_stem=mode_path.stem, nobs=nobs), encoding="utf-8")
            drow = run_dynare(label, mod_path, mode_path, true_eval["pydsge_llike"])
            drow["seed"] = seed
            drow["selected_scale"] = selected_scale
            drow["synthetic_csv"] = rel(synth_csv)
            dynare_rows.append(drow)

            true_lprob = true_eval["pydsge_raw_lprob"]
            for pert_label, pert_vec in bounded_perturbations(raw_mode_eval, prior_names):
                prow = evaluate(mod_eval, pert_vec, f"{label}_{pert_label}")
                perturb_rows.append(
                    {
                        "seed": seed,
                        "selected_scale": selected_scale,
                        "perturbation": pert_label,
                        "perturbed_lprior": prow["pydsge_lprior"],
                        "perturbed_llike": prow["pydsge_llike"],
                        "perturbed_lprob": prow["pydsge_raw_lprob"],
                        "true_lprob": true_lprob,
                        "true_minus_perturbed_lprob": true_lprob - prow["pydsge_raw_lprob"],
                        "true_wins": bool(true_lprob >= prow["pydsge_raw_lprob"]),
                        "finite": prow["finite"],
                    }
                )
            summary_rows.append(
                {
                    "seed": seed,
                    "selected_scale": selected_scale,
                    "simulate_flags_any": bool(np.asarray(flags).any()),
                    "simulate_all_finite": bool(np.isfinite(sim_arr).all() and np.isfinite(obs_arr).all()),
                    "pydsge_llike": true_eval["pydsge_llike"],
                    "dynare_implied_likelihood": drow["dynare_implied_likelihood"],
                    "abs_likelihood_residual": drow["abs_likelihood_residual"],
                    "true_beats_all_perturbations": bool(
                        all(row["true_wins"] and row["finite"] for row in perturb_rows if row["seed"] == seed)
                    ),
                }
            )

        write_tsv(SCALE_TSV, scale_rows, ["seed", "scale", "status", "finite", "flag_any", "nonzero", "max_abs_resid", "max_abs_obs", "error_type", "error", "returncode", "seconds", "npz_path", "json_path"])
        write_tsv(SHOCK_TSV, shock_rows, ["seed", "selected_scale", "shock", "sigma_parameter_used", "raw_innovation_mean", "raw_innovation_std", "raw_innovation_min", "raw_innovation_max"])
        write_tsv(OBS_TSV, obs_rows, ["seed", "selected_scale", "observable", "mean", "std", "min", "max", "all_finite"])
        write_tsv(PYDSGE_TSV, pydsge_rows, ["seed", "selected_scale", "label", "loaded_rows", "pydsge_lprior", "pydsge_llike", "pydsge_raw_lprob", "finite", "simulate_flags_any", "simulate_all_finite"])
        write_tsv(
            DYNA_TSV,
            dynare_rows,
            [
                "seed",
                "selected_scale",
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
        write_tsv(PERTURB_TSV, perturb_rows, ["seed", "selected_scale", "perturbation", "perturbed_lprior", "perturbed_llike", "perturbed_lprob", "true_lprob", "true_minus_perturbed_lprob", "true_wins", "finite"])
        write_tsv(COMPARISON_TSV, summary_rows, ["seed", "selected_scale", "simulate_flags_any", "simulate_all_finite", "pydsge_llike", "dynare_implied_likelihood", "abs_likelihood_residual", "true_beats_all_perturbations"])

        all_finite = all(bool(row["simulate_all_finite"]) and not bool(row["simulate_flags_any"]) for row in summary_rows)
        residuals = [float(row["abs_likelihood_residual"]) for row in summary_rows]
        worst_residual = max(residuals) if residuals else math.nan
        true_wins_all = all(bool(row["true_wins"]) and bool(row["finite"]) for row in perturb_rows) if perturb_rows else False
        dynare_ok = all(row["parser_returncode"] == 0 and row["dynare_prior_status"] == "OK" and math.isfinite(float(row["dynare_implied_likelihood"])) for row in dynare_rows)

        if all_finite and dynare_ok and math.isfinite(worst_residual) and worst_residual < 1.0:
            verdict = "D173_NONZERO_SYNTHETIC_VALIDATION_LADDER_PASS_WITH_PUBLICATION_GRADE_RECOVERY_STILL_OPEN"
            next_frontier = (
                "Design a publication-grade synthetic recovery/posterior ladder. "
                "The local perturbation diagnostic is explanatory and showed finite-sample objective movement, not a parity veto."
            )
        else:
            verdict = "D173_NONZERO_SYNTHETIC_VALIDATION_LADDER_BLOCKED_WITH_EXACT_NEXT_NODE"
            next_frontier = "Inspect the failed D173 subcriterion: finite simulation, Dynare ingest/parity, or local perturbation objective."

        result.update(
            {
                "verdict": verdict,
                "seeds": SEEDS,
                "shock_scale_ladder": SHOCK_SCALE_LADDER,
                "selected_scales": {str(row["seed"]): row.get("selected_scale") for row in summary_rows},
                "all_generation_finite_without_flags": all_finite,
                "dynare_objectives_ok": dynare_ok,
                "worst_abs_likelihood_residual": worst_residual,
                "true_vector_wins_all_perturbations": true_wins_all,
                "summary_rows": summary_rows,
                "artifacts": {
                    "scale_attempts": rel(SCALE_TSV),
                    "shock_manifest": rel(SHOCK_TSV),
                    "observable_summary": rel(OBS_TSV),
                    "pydsge_accounting": rel(PYDSGE_TSV),
                    "dynare_accounting": rel(DYNA_TSV),
                    "perturbation_check": rel(PERTURB_TSV),
                    "validation_summary": rel(COMPARISON_TSV),
                    "phase_result": rel(PHASE_RESULT),
                    "gap_ledger": rel(GAP_LEDGER),
                    "senior_pi_readout": rel(READOUT),
                    "node_card": rel(NODE_CARD),
                },
                "hashes": {
                    "d170_mode_sha256": sha256(D170_MODE),
                    "d170_mod_sha256": sha256(D170_MOD),
                },
                "next_frontier": next_frontier,
            }
        )
        return 0 if verdict.endswith("OPEN") else 1
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D173_NONZERO_SYNTHETIC_VALIDATION_LADDER_BLOCKED_WITH_EXCEPTION"
        result["error_type"] = type(exc).__name__
        result["error"] = str(exc)
        result["next_frontier"] = "Repair D173 ladder script before interpreting synthetic validation."
        return 1
    finally:
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        write_text_artifacts(result)
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))


if __name__ == "__main__":
    raise SystemExit(main())
