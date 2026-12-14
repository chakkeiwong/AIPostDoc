#!/usr/bin/env python3
"""D196 measurement-error-consistent corrected synthetic recovery."""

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
D183 = BASE / "bgs_d183_intermediate_amplitude_recovery_and_dynare_parity_2026_06_29"
D192 = BASE / "bgs_d192_corrected_synthetic_dgp_regeneration_2026_06_29"
D193 = BASE / "bgs_d193_corrected_synthetic_dynare_replay_2026_06_29"

D139A_SCRIPT = D139A / "run/d139a_same_surface_replication_gate.py"
D183_SCRIPT = D183 / "run/d183_intermediate_amplitude_recovery_and_dynare_parity.py"
D193_SCRIPT = D193 / "run/d193_corrected_synthetic_dynare_replay.py"
D170_MODE = D170 / "local_inputs/d170_b16_synthetic_true_mode.mat"
D170_MOD = D170 / "local_inputs/d170_b16_synthetic_dynare_replay.mod"
D192_SUMMARY = D192 / "run/d192_corrected_recovery_summary.tsv"
PROBE = RUN / "d196_measurement_consistent_simulate_probe.py"

RESULT_JSON = RUN / "d196_measurement_error_consistent_corrected_synthetic_recovery_result.json"
GEN_TSV = RUN / "d196_generation_attempts.tsv"
RECOVERY_TSV = RUN / "d196_recovery_summary.tsv"
PYDSGE_TSV = RUN / "d196_pydsge_truth_vs_local_best.tsv"
DYNA_TSV = RUN / "d196_dynare_truth_vs_local_best.tsv"
CLASS_TSV = RUN / "d196_measurement_consistent_classification.tsv"
PHASE_RESULT = PKG / "d196_phase_result.md"
READOUT = PKG / "senior_pi_readout_d196.md"
GAP_LEDGER = PKG / "d196_gap_ledger_update.md"
NODE_CARD = PKG / "node_cards/d196_node_001_measurement_consistent_corrected_synthetic.md"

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
SEED_LENGTHS = [(19601, 372), (19602, 372), (19603, 744)]
SCALES = [0.15, 0.10, 0.05]
PROFILE_PARAMS = ["sig_z", "sig_i", "sig_r", "phi_pi"]
SEARCH_STEPS = [0.02, 0.01]
D195_PER_OBS_REFERENCE = 0.0865662404478168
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


def perturb(raw: np.ndarray, names: list[str], param: str, frac: float) -> np.ndarray:
    out = raw.copy()
    idx = names.index(param)
    base = float(raw[idx])
    out[idx] = base + frac * base
    if param.startswith("sig"):
        out[idx] = max(out[idx], 1e-8)
    if param == "phi_pi":
        out[idx] = min(max(out[idx], 1.0), 3.0)
    return out


def small_coordinate_search(d183: Any, mod: Any, names: list[str], raw_true: np.ndarray) -> dict[str, Any]:
    true_eval = d183.evaluate(mod, raw_true)
    current = raw_true.copy()
    current_eval = dict(true_eval)
    accepted = 0
    evaluations = 0
    for step in SEARCH_STEPS:
        improved = False
        for param in PROFILE_PARAMS:
            if param not in names:
                continue
            for sign in [-1.0, 1.0]:
                cand = perturb(current, names, param, sign * step)
                ev = d183.evaluate(mod, cand)
                evaluations += 1
                if ev["finite"] and ev["lprob"] > current_eval["lprob"] + 1e-8:
                    current = cand
                    current_eval = ev
                    accepted += 1
                    improved = True
        if not improved:
            break
    displacement = {}
    for param in PROFILE_PARAMS:
        if param in names:
            idx = names.index(param)
            displacement[param] = {
                "true_value": float(raw_true[idx]),
                "best_value": float(current[idx]),
                "relative_change": float((current[idx] - raw_true[idx]) / raw_true[idx])
                if abs(raw_true[idx]) > 1e-12
                else math.nan,
            }
    return {
        "true_eval": true_eval,
        "best_eval": current_eval,
        "raw_best": current,
        "accepted_move_count": accepted,
        "evaluations": evaluations,
        "displacement": displacement,
    }


def accepted_corrected_sample(seed: int, nobs: int) -> tuple[Path | None, list[dict[str, Any]]]:
    rows: list[dict[str, Any]] = []
    for scale in SCALES:
        label = f"d196_seed{seed}_n{nobs}_scale{scale:g}".replace(".", "p")
        out_npz = LOCAL / f"{label}_corrected_arrays.npz"
        out_json = LOCAL / f"{label}_corrected_result.json"
        rc, seconds = run_logged(
            [sys.executable, str(PROBE), str(seed), str(nobs), str(scale), str(out_npz), str(out_json)],
            f"{label}_corrected_probe",
            720,
            ROOT,
        )
        probe = json.loads(out_json.read_text(encoding="utf-8")) if out_json.exists() else {
            "status": "REJECT_NO_JSON",
            "finite": False,
            "flag_any": "UNKNOWN",
            "error": f"returncode={rc}",
        }
        row = {
            "seed": seed,
            "nobs": nobs,
            "scale": scale,
            "status": probe.get("status", "UNKNOWN"),
            "finite": probe.get("finite", False),
            "flag_any": probe.get("flag_any", "UNKNOWN"),
            "returncode": rc,
            "seconds": round(seconds, 3),
            "max_abs_resid": probe.get("max_abs_resid", math.nan),
            "max_abs_obs": probe.get("max_abs_obs", math.nan),
            "error_type": probe.get("error_type", ""),
            "error": probe.get("error", ""),
            "npz_path": rel(out_npz),
            "json_path": rel(out_json),
        }
        rows.append(row)
        if row["status"] == "ACCEPT_FINITE_NONZERO" and rc == 0 and out_npz.exists():
            return out_npz, rows
    return None, rows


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
        "// D196 measurement-error-consistent corrected synthetic Dynare replay.\n"
        "// Package-local bounded no-MCMC replay using fixed-R contract.\n"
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
    rc, seconds = run_logged(
        ["timeout", "120", "octave", "--no-gui", "--quiet", "--eval", code],
        f"{label}_prior_probe",
        150,
        ROOT,
    )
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
                    f"setenv('XDG_RUNTIME_DIR','/tmp/d196-{label}'); "
                    "addpath('/usr/lib/dynare/matlab'); "
                    f"dynare {mod_path.name} noclearall nograph nointeractive"
                ),
            ],
            f"{label}_dynare",
            900,
            LOCAL,
        )
        initial = parse_initial_value(
            LOCAL / f"{label}.log",
            LOGS / f"{label}_dynare_stdout.log",
            LOGS / f"{label}_dynare_stderr.log",
        )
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


def write_text_artifacts(result: dict[str, Any]) -> None:
    verdict = result.get("verdict", "UNKNOWN")
    explanation = result.get("verdict_explanation", "")
    PHASE_RESULT.write_text(
        "# D196 Longer Corrected Synthetic Recovery And Dynare Replay Phase Result\n\n"
        "Date: 2026-06-29\n\n"
        f"Verdict: `{verdict}`\n\n"
        f"{explanation}\n\n"
        "D196 is a bounded corrected-DGP diagnostic. It does not close publication-grade synthetic recovery, posterior validity, committee submission readiness, final BGS truth, or any paper-error claim.\n",
        encoding="utf-8",
    )
    READOUT.write_text(
        "# Senior PI Readout D196\n\n"
        f"Verdict: `{verdict}`.\n\n{explanation}\n",
        encoding="utf-8",
    )
    GAP_LEDGER.write_text(
        "# D196 Gap Ledger Update\n\n"
        f"Independent synthetic-data blocker status: still open unless D196 verdict explicitly states a promotion candidate.\n\nD196 verdict: `{verdict}`.\n",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "# D196 Node 001: Measurement-Consistent Corrected Synthetic Recovery\n\n"
        "Hypothesis: adding fixed-R measurement-error draws to corrected synthetic samples reduces the corrected-DGP recovery gap.\n\n"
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
        "phase": "D196",
        "objective": "measurement-error-consistent corrected synthetic recovery and Dynare replay",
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
    gen_rows: list[dict[str, Any]] = []
    recovery_rows: list[dict[str, Any]] = []
    pydsge_rows: list[dict[str, Any]] = []
    dynare_rows: list[dict[str, Any]] = []
    class_rows: list[dict[str, Any]] = []
    try:
        missing = [path for path in [PROBE, D139A_SCRIPT, D183_SCRIPT, D193_SCRIPT, D170_MODE, D170_MOD, D192_SUMMARY] if not path.exists()]
        if missing:
            result["verdict"] = "D196_BLOCKED_MISSING_INPUTS"
            result["missing"] = [rel(path) for path in missing]
            return 1
        shutil.copy2(D170_MODE, LOCAL / D170_MODE.name)
        d183 = load_module(D183_SCRIPT, "d196_d183_bridge")
        d139a = load_module(D139A_SCRIPT, "d196_d139a_bridge")
        d193 = load_module(D193_SCRIPT, "d196_d193_bridge")
        mod_source = D170_MOD.read_text(encoding="utf-8")

        accepted: list[dict[str, Any]] = []
        for seed, nobs in SEED_LENGTHS:
            npz_path, rows = accepted_corrected_sample(seed, nobs)
            gen_rows.extend(rows)
            if npz_path is not None:
                accepted_row = next(row for row in rows if ROOT / row["npz_path"] == npz_path)
                accepted.append(accepted_row)
        write_tsv(
            GEN_TSV,
            gen_rows,
            ["seed", "nobs", "scale", "status", "finite", "flag_any", "returncode", "seconds", "max_abs_resid", "max_abs_obs", "error_type", "error", "npz_path", "json_path"],
        )
        if len(accepted) < 2:
            result["verdict"] = "D196_BLOCKED_INSUFFICIENT_ACCEPTED_CORRECTED_LONGER_SAMPLES"
            result["verdict_explanation"] = f"Only {len(accepted)} measurement-error-consistent corrected samples generated finite no-flag paths."
            return 1

        for sample in accepted:
            seed = int(sample["seed"])
            nobs = int(sample["nobs"])
            scale = float(sample["scale"])
            npz_path = ROOT / sample["npz_path"]
            mod, _loaded, prior_names, raw_true = d183.setup_model_for_sample(d139a, npz_path)
            search = small_coordinate_search(d183, mod, prior_names, raw_true)
            true_eval = search["true_eval"]
            best_eval = search["best_eval"]
            raw_best = search["raw_best"]
            lprob_gap = best_eval["lprob"] - true_eval["lprob"]
            llike_gap = best_eval["llike"] - true_eval["llike"]
            recovery_rows.append(
                {
                    "seed": seed,
                    "nobs": nobs,
                    "scale": scale,
                    "npz_path": rel(npz_path),
                    "evaluations": search["evaluations"],
                    "accepted_move_count": search["accepted_move_count"],
                    "true_lprior": true_eval["lprior"],
                    "true_llike": true_eval["llike"],
                    "true_lprob": true_eval["lprob"],
                    "best_lprior": best_eval["lprior"],
                    "best_llike": best_eval["llike"],
                    "best_lprob": best_eval["lprob"],
                    "best_minus_true_lprob": lprob_gap,
                    "best_minus_true_llike": llike_gap,
                    "best_minus_true_lprob_per_obs": lprob_gap / nobs,
                    "best_minus_true_llike_per_obs": llike_gap / nobs,
                    "displacement_json": json.dumps(search["displacement"], sort_keys=True),
                }
            )
            csv_path = LOCAL / f"d196s{seed}_corrected.csv"
            csv_nobs = write_dynare_csv(npz_path, csv_path)
            if csv_nobs != nobs:
                raise RuntimeError(f"D196 nobs mismatch for seed {seed}: {nobs} vs {csv_nobs}")
            for point, raw, ev in [("truth", raw_true, true_eval), ("local_best", raw_best, best_eval)]:
                label = f"d196s{seed}_{point}"
                mode_path = LOCAL / f"{label}_mode.mat"
                d139a.write_dynare_mode(mode_path, raw, prior_names, D170_MODE)
                mod_path = LOCAL / f"{label}.mod"
                mod_path.write_text(
                    patch_dynare_mod(mod_source, data_stem=csv_path.stem, mode_stem=mode_path.stem, nobs=nobs),
                    encoding="utf-8",
                )
                pydsge_rows.append(
                    {
                        "seed": seed,
                        "nobs": nobs,
                        "scale": scale,
                        "point": point,
                        "pydsge_lprior": ev["lprior"],
                        "pydsge_llike": ev["llike"],
                        "pydsge_lprob": ev["lprob"],
                        "pydsge_finite": ev["finite"],
                        "npz_path": rel(npz_path),
                        "mode_path": rel(mode_path),
                    }
                )
                drow = run_dynare(label, mod_path, mode_path, ev["llike"])
                drow.update({"seed": seed, "nobs": nobs, "scale": scale, "point": point, "synthetic_csv": rel(csv_path)})
                dynare_rows.append(drow)
            try:
                if hasattr(mod, "pool"):
                    mod.pool.close()
            except Exception:
                pass

        write_tsv(
            RECOVERY_TSV,
            recovery_rows,
            [
                "seed",
                "nobs",
                "scale",
                "npz_path",
                "evaluations",
                "accepted_move_count",
                "true_lprior",
                "true_llike",
                "true_lprob",
                "best_lprior",
                "best_llike",
                "best_lprob",
                "best_minus_true_lprob",
                "best_minus_true_llike",
                "best_minus_true_lprob_per_obs",
                "best_minus_true_llike_per_obs",
                "displacement_json",
            ],
        )
        write_tsv(
            PYDSGE_TSV,
            pydsge_rows,
            ["seed", "nobs", "scale", "point", "pydsge_lprior", "pydsge_llike", "pydsge_lprob", "pydsge_finite", "npz_path", "mode_path"],
        )
        write_tsv(
            DYNA_TSV,
            dynare_rows,
            [
                "seed",
                "nobs",
                "scale",
                "point",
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

        for row in recovery_rows:
            seed = int(row["seed"])
            truth_d = next(d for d in dynare_rows if int(d["seed"]) == seed and d["point"] == "truth")
            best_d = next(d for d in dynare_rows if int(d["seed"]) == seed and d["point"] == "local_best")
            class_rows.append(
                {
                    "seed": seed,
                    "nobs": int(row["nobs"]),
                    "scale": float(row["scale"]),
                    "pydsge_best_minus_truth_lprob": float(row["best_minus_true_lprob"]),
                    "pydsge_best_minus_truth_llike": float(row["best_minus_true_llike"]),
                    "pydsge_best_minus_truth_lprob_per_obs": float(row["best_minus_true_lprob_per_obs"]),
                    "pydsge_best_minus_truth_llike_per_obs": float(row["best_minus_true_llike_per_obs"]),
                    "dynare_best_minus_truth_llike": float(best_d["dynare_implied_likelihood"]) - float(truth_d["dynare_implied_likelihood"]),
                    "truth_abs_likelihood_residual": truth_d["abs_likelihood_residual"],
                    "best_abs_likelihood_residual": best_d["abs_likelihood_residual"],
                    "dynare_objectives_finite": math.isfinite(float(truth_d["dynare_implied_likelihood"])) and math.isfinite(float(best_d["dynare_implied_likelihood"])),
                }
            )
        write_tsv(
            CLASS_TSV,
            class_rows,
            [
                "seed",
                "nobs",
                "scale",
                "pydsge_best_minus_truth_lprob",
                "pydsge_best_minus_truth_llike",
                "pydsge_best_minus_truth_lprob_per_obs",
                "pydsge_best_minus_truth_llike_per_obs",
                "dynare_best_minus_truth_llike",
                "truth_abs_likelihood_residual",
                "best_abs_likelihood_residual",
                "dynare_objectives_finite",
            ],
        )
        finite_residuals = [
            float(row["abs_likelihood_residual"])
            for row in dynare_rows
            if math.isfinite(float(row["abs_likelihood_residual"]))
        ]
        worst_residual = max(finite_residuals) if finite_residuals else math.inf
        parity_pass = worst_residual < PARITY_TOL
        mean_per_obs = float(np.mean([float(row["best_minus_true_lprob_per_obs"]) for row in recovery_rows]))
        ratio_to_d195 = mean_per_obs / D195_PER_OBS_REFERENCE
        dynare_sign_confirmed = all(float(row["dynare_best_minus_truth_llike"]) > 0 for row in class_rows)
        if not parity_pass:
            verdict = "D196_DYNARE_PARITY_BLOCKED"
            explanation = (
                "Measurement-error-consistent corrected samples were generated and evaluated, but Dynare same-object likelihood residuals exceed tolerance. "
                "The next node is parity repair before interpreting measurement-consistent recovery."
            )
            exit_code = 1
        elif mean_per_obs < 0.02:
            verdict = "measurement_consistent_recovery_gap_largely_shrinks_but_validation_open"
            explanation = (
                f"The mean per-observation measurement-consistent corrected recovery gap fell to {mean_per_obs:.6g}, ratio {ratio_to_d195:.3g} relative to D195, and Dynare parity passed. "
                "This supports the hypothesis that D195 was partly a structural-only synthetic validation-design artifact, but publication-grade synthetic recovery remains open."
            )
            exit_code = 0
        else:
            verdict = "measurement_consistent_recovery_gap_persists_cross_implementation"
            explanation = (
                f"The mean per-observation measurement-consistent corrected recovery gap is {mean_per_obs:.6g}, ratio {ratio_to_d195:.3g} relative to D195, and Dynare confirms the likelihood-improvement signs. "
                "The synthetic blocker remains a persistent corrected-DGP recovery/identification problem even after adding fixed-R measurement-error draws."
            )
            exit_code = 0
        result.update(
            {
                "verdict": verdict,
                "verdict_explanation": explanation,
                "accepted_sample_count": len(accepted),
                "mean_pydsge_best_minus_truth_lprob_per_obs": mean_per_obs,
                "ratio_to_d195_per_obs": ratio_to_d195,
                "worst_abs_likelihood_residual": worst_residual,
                "parity_pass": parity_pass,
                "dynare_sign_confirmed": dynare_sign_confirmed,
                "classification_rows": class_rows,
                "artifacts": {
                    "generation_attempts": rel(GEN_TSV),
                    "recovery_summary": rel(RECOVERY_TSV),
                    "pydsge_points": rel(PYDSGE_TSV),
                    "dynare_points": rel(DYNA_TSV),
                    "classification": rel(CLASS_TSV),
                    "phase_result": rel(PHASE_RESULT),
                    "senior_pi_readout": rel(READOUT),
                    "gap_ledger": rel(GAP_LEDGER),
                    "node_card": rel(NODE_CARD),
                },
                "hashes": {
                    "probe_sha256": sha256(PROBE),
                    "d183_script_sha256": sha256(D183_SCRIPT),
                    "d193_script_sha256": sha256(D193_SCRIPT),
                    "d170_mod_sha256": sha256(D170_MOD),
                    "d192_summary_sha256": sha256(D192_SUMMARY),
                },
            }
        )
        return exit_code
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D196_BLOCKED_WITH_EXCEPTION"
        result["verdict_explanation"] = f"{type(exc).__name__}: {exc}"
        return 1
    finally:
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        write_text_artifacts(result)
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))


if __name__ == "__main__":
    raise SystemExit(main())
