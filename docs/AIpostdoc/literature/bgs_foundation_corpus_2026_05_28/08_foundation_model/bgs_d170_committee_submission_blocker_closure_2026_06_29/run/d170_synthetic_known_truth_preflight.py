#!/usr/bin/env python3
"""D170-B synthetic known-truth preflight for restricted B16.

The preflight generates a finite synthetic observable dataset from the selected
restricted B16 pydsge candidate at a declared true parameter vector, evaluates
that synthetic data in pydsge, and attempts a package-local Dynare objective
replay on the same synthetic CSV.

This is not a posterior-recovery test. It is the smallest known-truth
evaluation preflight needed before a publication-grade synthetic validation
ladder.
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
import scipy.io as sio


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

D132 = BASE / "bgs_d132_b16_full_shock_long_replicate_protocol_2026_06_27"
D139A = BASE / "bgs_d139a_pydsge_dynare_same_surface_replication_gate_2026_06_28"
D91_RUNNER = BASE / "bgs_d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol_2026_06_26" / "run/d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol.py"
D110_RUNNER = BASE / "bgs_d110_d107_confirmatory_longer_protocol_2026_06_26" / "run/d110_d107_confirmatory_longer_protocol.py"
D132_RUNNER = D132 / "run/d132_b16_thread_limited_long_replicate.py"
D139A_RUNNER = D139A / "run/d139a_same_surface_replication_gate.py"

B16_YAML = BASE / "bgs_d115_dual_lane_restricted_posterior_and_full54_repair_2026_06_26" / "local_inputs/bgs_rnk_exo_l68a_d75d_d115_b5_sw_prior_center_coupling.yaml"
B16_DATA = BASE / "bgs_d115_dual_lane_restricted_posterior_and_full54_repair_2026_06_26" / "local_inputs/BGS_est_data_d115_lane_b5.csv"
B16_MODE = BASE / "bgs_d115_dual_lane_restricted_posterior_and_full54_repair_2026_06_26" / "local_inputs/d115_lane_b5_d75d_mode.mat"
D139A_MOD = D139A / "local_inputs/d139a_m.mod"

RESULT_JSON = RUN / "d170_synthetic_known_truth_preflight_result.json"
SYNTH_CSV = LOCAL / "BGS_synthetic_known_truth_d170_b16_zero_shock.csv"
SYNTH_YAML = LOCAL / "bgs_rnk_exo_l68a_d170_b16_synthetic_copy.yaml"
SYNTH_MODE = LOCAL / "d170_b16_synthetic_true_mode.mat"
SYNTH_MOD = LOCAL / "d170_b16_synthetic_dynare_replay.mod"
TRUTH_TSV = RUN / "d170_synthetic_true_parameter_vector.tsv"
OBS_TSV = RUN / "d170_synthetic_observable_summary.tsv"
PYDSGE_TSV = RUN / "d170_synthetic_pydsge_evaluation.tsv"
DYNA_TSV = RUN / "d170_synthetic_dynare_replay.tsv"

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
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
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
    with path.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, delimiter="\t", fieldnames=fields, extrasaction="ignore")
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


def setup_b16_wrapper():
    d132 = load_module(D132_RUNNER, "d170_synth_d132")
    d91 = d132.load_module(d132.D91_RUNNER, "d170_synth_d91")
    d110 = d132.load_module(d132.D110_RUNNER, "d170_synth_d110")
    wrapper, names, loaded, raw_mode = d132.setup_wrapper(d91, d110)
    mod = wrapper.mod
    if hasattr(mod, "pool"):
        try:
            mod.pool.close()
        except Exception:
            pass
        try:
            delattr(mod, "pool")
        except Exception:
            pass
    return wrapper, names, loaded, raw_mode


def write_mode_file(path: Path, raw_vector: np.ndarray, prior_names: list[str], template_mode: Path) -> None:
    d139a = load_module(D139A_RUNNER, "d170_synth_d139a")
    d139a.write_dynare_mode(path, raw_vector, prior_names, template_mode)


def patch_synthetic_dynare_mod(source: str, data_stem: str, mode_stem: str, nobs: int) -> str:
    text = source
    text = re.sub(r"datafile\s*=\s*'[^']+'", f"datafile='{data_stem}'", text)
    text = re.sub(r"mode_file\s*=\s*'[^']+'", f"mode_file='{mode_stem}'", text)
    text = re.sub(r"nobs\s*=\s*[^,\)]+", f"nobs={nobs}", text)
    text = re.sub(r"first_obs\s*=\s*[^,\)]+", "first_obs=2", text)
    header = (
        "// D170 synthetic known-truth Dynare replay.\n"
        "// Package-local copy derived from D139A B16 replay; datafile is pydsge-generated synthetic observables.\n"
        "// This file is a bounded objective replay, not a posterior recovery or final BGS truth claim.\n"
    )
    return header + text


def parse_initial_value(*paths: Path) -> float:
    chunks: list[str] = []
    for path in paths:
        if path.exists():
            chunks.append(path.read_text(encoding="utf-8", errors="replace"))
    text = "\n".join(chunks)
    match = re.search(r"Initial value of the log posterior \(or likelihood\):\s*([-+0-9.eE]+)", text)
    return float(match.group(1)) if match else math.nan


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


def run_dynare(label: str, mod_path: Path) -> dict[str, Any]:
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
                    f"setenv('XDG_RUNTIME_DIR','/tmp/d170-{label}'); "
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
        "stdout_log": rel(LOGS / f"{label}_dynare_stdout.log"),
        "stderr_log": rel(LOGS / f"{label}_dynare_stderr.log"),
    }
    row.update(dynare_prior_probe(label, SYNTH_MODE))
    return row


def main() -> int:
    started = time.time()
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    LOCAL.mkdir(parents=True, exist_ok=True)
    RUN.mkdir(parents=True, exist_ok=True)

    result: dict[str, Any] = {
        "phase": "D170-B",
        "objective": "bounded synthetic known-truth evaluation preflight for restricted B16 pydsge and Dynare surfaces",
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "nonclaims": [
            "no_posterior_recovery_claim",
            "no_publication_grade_synthetic_validation_yet",
            "no_committee_submission_readiness",
            "no_final_bgs_truth",
            "no_source_yaml_data_model_edit",
        ],
    }
    try:
        missing = [path for path in [B16_YAML, B16_DATA, B16_MODE, D139A_MOD, D132_RUNNER, D139A_RUNNER] if not path.exists()]
        if missing:
            result["verdict"] = "D170_B_SYNTHETIC_KNOWN_TRUTH_BLOCKED_MISSING_INPUTS"
            result["missing_inputs"] = [rel(path) for path in missing]
            return 1

        shutil.copy2(B16_YAML, SYNTH_YAML)
        wrapper, names, loaded, raw_mode = setup_b16_wrapper()
        mod = wrapper.mod
        if list(getattr(mod, "observables", [])) != OBSERVABLES:
            raise RuntimeError(f"unexpected pydsge observables: {getattr(mod, 'observables', [])}")

        nobs = int(getattr(loaded, "shape", [186])[0])
        neps = len(getattr(mod, "shocks", []))
        state_dim = len(getattr(mod, "vv", []))
        source = {
            "pars": np.asarray(raw_mode, dtype=float).reshape(1, -1),
            "resid": np.zeros((1, nobs - 1, neps), dtype=float),
            "init": np.zeros((1, state_dim), dtype=float),
        }
        sim, lk, flags = mod.simulate(source=source, verbose=False, debug=True)
        sim_arr = np.asarray(sim, dtype=float)
        obs_arr = np.asarray(mod.obs(sim_arr, pars=source["pars"]), dtype=float)
        # Dynare's D139A bridge uses first_obs=2,nobs=186, so the CSV needs
        # one leading row plus the 186 evaluated observations. The leading row
        # is not used by Dynare, but it keeps the calendar window identical to
        # the original BGS data file.
        dynare_csv_obs = np.vstack([obs_arr[0, :1, :], obs_arr[0]])
        synth_dates = pd.period_range("1973Q1", periods=nobs + 1, freq="Q").astype(str)
        synth_df = pd.DataFrame(dynare_csv_obs, columns=OBSERVABLES)
        synth_df.insert(0, "date", synth_dates)
        synth_df.to_csv(SYNTH_CSV, index=False)
        write_mode_file(SYNTH_MODE, raw_mode, names, B16_MODE)

        truth_rows = [
            {"index": idx, "parameter": name, "true_value": float(raw_mode[idx]), "source": "D115/D139A mode vector"}
            for idx, name in enumerate(names)
        ]
        write_tsv(TRUTH_TSV, truth_rows, ["index", "parameter", "true_value", "source"])
        obs_rows = [
            {
                "observable": obs,
                "mean": float(np.mean(obs_arr[0, :, idx])),
                "std": float(np.std(obs_arr[0, :, idx])),
                "min": float(np.min(obs_arr[0, :, idx])),
                "max": float(np.max(obs_arr[0, :, idx])),
                "all_finite": bool(np.isfinite(obs_arr[0, :, idx]).all()),
            }
            for idx, obs in enumerate(OBSERVABLES)
        ]
        write_tsv(OBS_TSV, obs_rows, ["observable", "mean", "std", "min", "max", "all_finite"])

        original_data = mod.data.copy()
        synthetic_data = pd.DataFrame(obs_arr[0], columns=OBSERVABLES)
        synthetic_data.index = original_data.index[:nobs]
        loaded_synth = mod.load_data(synthetic_data, start=str(synthetic_data.index[0].date()), end=str(synthetic_data.index[-1].date()))
        mod.prep_estim(N=350, seed=0, verbose=False, linear=True)
        obs_cov = mod.create_obs_cov(1e-1)
        for obs in ["FFR", "CB_Bonds_10Y", "CB_Loans", "CBL"]:
            obs_cov[mod.observables.index(obs), mod.observables.index(obs)] /= 1e1
        mod.filter.R = obs_cov
        pydsge_lprior = float(mod.lprior(raw_mode))
        pydsge_llike = float(mod.llike(raw_mode, mod.par_fix.copy(), True, False, mod.fdict["seed"]))
        pydsge_lprob = float(mod.lprob(raw_mode, linear=True, verbose=False, lprob_seed="set"))
        pydsge_rows = [
            {
                "label": "b16_zero_shock_synthetic_true_mode",
                "loaded_rows": int(getattr(loaded_synth, "shape", [0])[0]),
                "pydsge_lprior": pydsge_lprior,
                "pydsge_llike": pydsge_llike,
                "pydsge_raw_lprob": pydsge_lprob,
                "components_all_finite": bool(np.isfinite([pydsge_lprior, pydsge_llike, pydsge_lprob]).all()),
            }
        ]
        write_tsv(PYDSGE_TSV, pydsge_rows, ["label", "loaded_rows", "pydsge_lprior", "pydsge_llike", "pydsge_raw_lprob", "components_all_finite"])

        synth_mod_text = patch_synthetic_dynare_mod(D139A_MOD.read_text(encoding="utf-8"), SYNTH_CSV.stem, SYNTH_MODE.stem, nobs)
        SYNTH_MOD.write_text(synth_mod_text, encoding="utf-8")
        dynare_row = run_dynare("d170_b16_synthetic_dynare_replay", SYNTH_MOD)
        dynare_objective = float(dynare_row.get("dynare_initial_log_posterior_or_likelihood", math.nan))
        dynare_prior = float(dynare_row.get("dynare_prior_logdensity", math.nan))
        dynare_llike = dynare_objective - dynare_prior if math.isfinite(dynare_objective) and math.isfinite(dynare_prior) else math.nan
        dynare_row["dynare_implied_likelihood"] = dynare_llike
        dynare_row["pydsge_llike_minus_dynare_implied_llike"] = pydsge_llike - dynare_llike if math.isfinite(dynare_llike) else math.nan
        dynare_row["pydsge_raw_lprob_minus_dynare_objective"] = pydsge_lprob - dynare_objective if math.isfinite(dynare_objective) else math.nan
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
                "pydsge_llike_minus_dynare_implied_llike",
                "pydsge_raw_lprob_minus_dynare_objective",
                "stdout_log",
                "stderr_log",
            ],
        )

        pydsge_generation_pass = bool(np.isfinite(sim_arr).all() and np.isfinite(obs_arr).all() and not np.asarray(flags).any())
        pydsge_eval_pass = bool(np.isfinite([pydsge_lprior, pydsge_llike, pydsge_lprob]).all())
        dynare_ingest_pass = bool(
            dynare_row["parser_returncode"] == 0
            and (dynare_row["dynare_returncode"] == 0 or (dynare_row["dynare_returncode"] == -11 and math.isfinite(dynare_objective)))
            and dynare_row["dynare_prior_status"] == "OK"
        )
        likelihood_near_bridge_scale = bool(
            math.isfinite(dynare_row["pydsge_llike_minus_dynare_implied_llike"])
            and abs(float(dynare_row["pydsge_llike_minus_dynare_implied_llike"])) < 1.0
        )
        if pydsge_generation_pass and pydsge_eval_pass and dynare_ingest_pass and likelihood_near_bridge_scale:
            verdict = "D170_B_SYNTHETIC_KNOWN_TRUTH_EVALUATION_PREFLIGHT_PASS_WITH_LIMITS"
        elif pydsge_generation_pass and pydsge_eval_pass and dynare_ingest_pass:
            verdict = "D170_B_SYNTHETIC_KNOWN_TRUTH_DYNARE_INGEST_PASS_LIKELIHOOD_RESIDUAL_BLOCKED"
        elif pydsge_generation_pass and pydsge_eval_pass:
            verdict = "D170_B_SYNTHETIC_KNOWN_TRUTH_PYDSGE_PASS_DYNARE_BLOCKED"
        else:
            verdict = "D170_B_SYNTHETIC_KNOWN_TRUTH_BLOCKED_BEFORE_CROSS_IMPLEMENTATION"

        result.update(
            {
                "verdict": verdict,
                "true_parameter_source": "D115/D139A B16 mode vector",
                "synthetic_design": {
                    "candidate": "restricted B16",
                    "initial_state": "zero in pydsge 85-variable state ordering",
                    "residual_shocks": "zero for 185 transitions and 11 shocks",
                    "observables": OBSERVABLES,
                "nobs": nobs,
                "csv_rows_for_dynare": int(len(synth_df)),
                "state_dim": state_dim,
                "neps": neps,
            },
                "pydsge_generation_pass": pydsge_generation_pass,
                "pydsge_eval_pass": pydsge_eval_pass,
                "dynare_ingest_pass": dynare_ingest_pass,
                "likelihood_near_bridge_scale": likelihood_near_bridge_scale,
                "simulate_shape": list(sim_arr.shape),
                "simulate_flags": np.asarray(flags).tolist(),
                "synthetic_obs_shape": list(obs_arr.shape),
                "pydsge_lprior": pydsge_lprior,
                "pydsge_llike": pydsge_llike,
                "pydsge_raw_lprob": pydsge_lprob,
                "dynare_row": dynare_row,
                "artifacts": {
                    "synthetic_csv": rel(SYNTH_CSV),
                    "synthetic_yaml": rel(SYNTH_YAML),
                    "synthetic_mode": rel(SYNTH_MODE),
                    "synthetic_dynare_mod": rel(SYNTH_MOD),
                    "truth_tsv": rel(TRUTH_TSV),
                    "observable_summary": rel(OBS_TSV),
                    "pydsge_eval_tsv": rel(PYDSGE_TSV),
                    "dynare_eval_tsv": rel(DYNA_TSV),
                },
                "hashes": {
                    "synthetic_csv_sha256": sha256(SYNTH_CSV),
                    "synthetic_dynare_mod_sha256": sha256(SYNTH_MOD),
                    "synthetic_mode_sha256": sha256(SYNTH_MODE),
                },
                "next_frontier": (
                    "If accepted, extend to nonzero stochastic shocks and bounded parameter recovery. "
                    "If likelihood residual is blocked, inspect Dynare/pydsge data-window and measurement constants on the synthetic CSV."
                ),
            }
        )
        return 0 if verdict != "D170_B_SYNTHETIC_KNOWN_TRUTH_BLOCKED_BEFORE_CROSS_IMPLEMENTATION" else 1
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D170_B_SYNTHETIC_KNOWN_TRUTH_BLOCKED_WITH_EXACT_REASON"
        result["error_type"] = type(exc).__name__
        result["error"] = str(exc)
        result["next_frontier"] = "Repair the synthetic-generation/evaluation preflight before any recovery test."
        return 1
    finally:
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))


if __name__ == "__main__":
    raise SystemExit(main())
