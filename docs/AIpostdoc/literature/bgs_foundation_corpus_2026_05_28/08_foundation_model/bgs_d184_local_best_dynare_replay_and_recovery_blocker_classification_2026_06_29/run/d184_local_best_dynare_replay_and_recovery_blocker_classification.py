#!/usr/bin/env python3
"""D184 Dynare replay of D183 local-best synthetic points."""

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

D139A_SCRIPT = D139A / "run/d139a_same_surface_replication_gate.py"
D170_MODE = D170 / "local_inputs/d170_b16_synthetic_true_mode.mat"
D170_MOD = D170 / "local_inputs/d170_b16_synthetic_dynare_replay.mod"
D183_RESULT = D183 / "run/d183_intermediate_amplitude_result.json"

RESULT_JSON = RUN / "d184_local_best_replay_result.json"
PYDSGE_TSV = RUN / "d184_pydsge_true_vs_local_best.tsv"
DYNA_TSV = RUN / "d184_dynare_true_vs_local_best.tsv"
CLASS_TSV = RUN / "d184_recovery_blocker_classification.tsv"
PHASE_RESULT = PKG / "d184_phase_result.md"
READOUT = PKG / "senior_pi_readout_d184.md"
GAP_LEDGER = PKG / "d184_gap_ledger_update.md"
NODE_CARD = PKG / "node_cards/d184_node_001_local_best_dynare_replay.md"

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
    proc = subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), check=False, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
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
    lprior = float(mod.lprior(raw))
    llike = float(mod.llike(raw, mod.par_fix.copy(), True, False, mod.fdict["seed"]))
    lprob = float(mod.lprob(raw, linear=True, verbose=False, lprob_seed="set"))
    return {"lprior": lprior, "llike": llike, "lprob": lprob, "finite": bool(np.isfinite([lprior, llike, lprob]).all())}


def raw_best_from_displacement(raw_true: np.ndarray, prior_names: list[str], displacement_json: str) -> np.ndarray:
    raw = raw_true.copy()
    displacement = json.loads(displacement_json)
    for name in PROFILE_PARAMS:
        if name in prior_names and name in displacement:
            raw[prior_names.index(name)] = float(displacement[name]["best_value"])
    return raw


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
        "// D184 local-best synthetic Dynare replay.\n"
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
        return {"prior_definition_exists": False, "dynare_prior_logdensity": math.nan, "dynare_prior_status": "MISSING_PRIOR_DEFINITION"}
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
    parser_rc, parser_seconds = run_logged(["/usr/bin/dynare-preprocessor", mod_path.name, "onlyjson", "json=parse", "notime"], f"{label}_parser", 90, LOCAL)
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
                    f"setenv('XDG_RUNTIME_DIR','/tmp/d184-{label}'); "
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


def write_text_artifacts(result: dict[str, Any]) -> None:
    verdict = result.get("verdict", "UNKNOWN")
    explanation = result.get("classification_explanation", "")
    PHASE_RESULT.write_text(
        "# D184 Local-Best Dynare Replay Phase Result\n\n"
        f"Date: 2026-06-29\n\nVerdict: `{verdict}`\n\n{explanation}\n\n"
        "D184 is a blocker-classification diagnostic. It is not posterior MCMC or committee readiness.\n",
        encoding="utf-8",
    )
    READOUT.write_text(
        "# Senior PI Readout D184\n\n"
        f"D184 verdict: `{verdict}`.\n\n{explanation}\n\n"
        "Use this result to decide whether the next synthetic step is posterior/identification work or a code-parity repair.\n",
        encoding="utf-8",
    )
    GAP_LEDGER.write_text(
        "# D184 Gap Ledger Update\n\n"
        f"Verdict: `{verdict}`.\n\n{explanation}\n",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "# D184 Node 001: Local-Best Dynare Replay\n\n"
        "Hypothesis: D183 local-best improvement is visible in Dynare as well as pydsge.\n\n"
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
        "phase": "D184",
        "objective": "Dynare replay of D183 local-best synthetic points",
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
        ],
    }
    pydsge_rows: list[dict[str, Any]] = []
    dynare_rows: list[dict[str, Any]] = []
    class_rows: list[dict[str, Any]] = []
    try:
        missing = [path for path in [D139A_SCRIPT, D170_MODE, D170_MOD, D183_RESULT] if not path.exists()]
        if missing:
            result["verdict"] = "D184_BLOCKED_MISSING_REQUIRED_INPUTS"
            result["missing"] = [rel(path) for path in missing]
            return 1
        d183 = json.loads(D183_RESULT.read_text(encoding="utf-8"))
        samples = {int(row["seed"]): row for row in d183.get("accepted_samples", [])}
        search_rows = d183.get("search_rows", [])
        if not search_rows:
            result["verdict"] = "D184_BLOCKED_NO_D183_SEARCH_ROWS"
            return 1
        d139a = load_module(D139A_SCRIPT, "d184_d139a_bridge")
        shutil.copy2(D170_MODE, LOCAL / D170_MODE.name)
        mod_source = D170_MOD.read_text(encoding="utf-8")

        for index, search_row in enumerate(search_rows, start=1):
            seed = int(search_row["seed"])
            sample = samples[seed]
            nobs = int(sample["nobs"])
            npz_path = ROOT / sample["npz_path"]
            mod, _loaded, prior_names, raw_true = setup_model_for_sample(d139a, npz_path)
            raw_best = raw_best_from_displacement(raw_true, prior_names, search_row["displacement_json"])
            true_eval = evaluate(mod, raw_true)
            best_eval = evaluate(mod, raw_best)
            pydsge_delta_llike = best_eval["llike"] - true_eval["llike"]
            pydsge_delta_lprior = best_eval["lprior"] - true_eval["lprior"]
            pydsge_delta_lprob = best_eval["lprob"] - true_eval["lprob"]
            pydsge_rows.append(
                {
                    "seed": seed,
                    "nobs": nobs,
                    "true_lprior": true_eval["lprior"],
                    "true_llike": true_eval["llike"],
                    "true_lprob": true_eval["lprob"],
                    "best_lprior": best_eval["lprior"],
                    "best_llike": best_eval["llike"],
                    "best_lprob": best_eval["lprob"],
                    "delta_lprior_best_minus_true": pydsge_delta_lprior,
                    "delta_llike_best_minus_true": pydsge_delta_llike,
                    "delta_lprob_best_minus_true": pydsge_delta_lprob,
                    "best_vector_path": rel(LOCAL / f"d184s{index}_best_mode.mat"),
                }
            )
            csv_path = LOCAL / f"d184s{index}_synthetic.csv"
            csv_nobs = write_dynare_csv(npz_path, csv_path)
            if csv_nobs != nobs:
                raise RuntimeError(f"nobs mismatch seed {seed}: {csv_nobs} vs {nobs}")
            for point, raw, peval in [("true", raw_true, true_eval), ("best", raw_best, best_eval)]:
                label = f"d184s{index}{'t' if point == 'true' else 'b'}"
                mode_path = LOCAL / f"{label}_mode.mat"
                d139a.write_dynare_mode(mode_path, raw, prior_names, D170_MODE)
                mod_path = LOCAL / f"{label}.mod"
                mod_path.write_text(patch_dynare_mod(mod_source, data_stem=csv_path.stem, mode_stem=mode_path.stem, nobs=nobs), encoding="utf-8")
                drow = run_dynare(label, mod_path, mode_path, peval["llike"])
                drow.update({"seed": seed, "nobs": nobs, "point": point, "pydsge_lprior": peval["lprior"], "pydsge_lprob": peval["lprob"]})
                dynare_rows.append(drow)

        write_tsv(PYDSGE_TSV, pydsge_rows, ["seed", "nobs", "true_lprior", "true_llike", "true_lprob", "best_lprior", "best_llike", "best_lprob", "delta_lprior_best_minus_true", "delta_llike_best_minus_true", "delta_lprob_best_minus_true", "best_vector_path"])
        write_tsv(
            DYNA_TSV,
            dynare_rows,
            [
                "seed",
                "nobs",
                "point",
                "label",
                "parser_returncode",
                "parser_seconds",
                "dynare_returncode",
                "dynare_seconds",
                "dynare_initial_log_posterior_or_likelihood",
                "dynare_prior_status",
                "dynare_prior_logdensity",
                "dynare_implied_likelihood",
                "pydsge_llike",
                "pydsge_minus_dynare_likelihood",
                "abs_likelihood_residual",
                "pydsge_lprior",
                "pydsge_lprob",
                "mod_path",
                "stdout_log",
                "stderr_log",
            ],
        )

        by_seed: dict[int, dict[str, dict[str, Any]]] = {}
        for row in dynare_rows:
            by_seed.setdefault(int(row["seed"]), {})[str(row["point"])] = row
        compare_rows = []
        signs_confirmed = 0
        parity_ok = True
        objective_available = True
        for prow in pydsge_rows:
            seed = int(prow["seed"])
            true = by_seed.get(seed, {}).get("true", {})
            best = by_seed.get(seed, {}).get("best", {})
            dynare_delta = float(best.get("dynare_implied_likelihood", math.nan)) - float(true.get("dynare_implied_likelihood", math.nan))
            pydsge_delta = float(prow["delta_llike_best_minus_true"])
            local_parity_ok = (
                math.isfinite(float(true.get("abs_likelihood_residual", math.nan)))
                and math.isfinite(float(best.get("abs_likelihood_residual", math.nan)))
                and float(true.get("abs_likelihood_residual", math.inf)) < 1.0
                and float(best.get("abs_likelihood_residual", math.inf)) < 1.0
            )
            local_objective_available = true.get("dynare_prior_status") == "OK" and best.get("dynare_prior_status") == "OK" and math.isfinite(dynare_delta)
            sign_confirmed = local_objective_available and ((dynare_delta > 0 and pydsge_delta > 0) or (dynare_delta < 0 and pydsge_delta < 0))
            signs_confirmed += int(sign_confirmed)
            parity_ok = parity_ok and local_parity_ok
            objective_available = objective_available and local_objective_available
            compare_rows.append(
                {
                    "seed": seed,
                    "pydsge_delta_llike_best_minus_true": pydsge_delta,
                    "dynare_delta_llike_best_minus_true": dynare_delta,
                    "sign_confirmed": sign_confirmed,
                    "true_abs_residual": true.get("abs_likelihood_residual", math.nan),
                    "best_abs_residual": best.get("abs_likelihood_residual", math.nan),
                    "local_parity_ok": local_parity_ok,
                    "objective_available": local_objective_available,
                }
            )
        if objective_available and parity_ok and signs_confirmed >= 2:
            classification = "local_best_cross_implementation_confirmed"
            verdict = "D184_LOCAL_BEST_CROSS_IMPLEMENTATION_RECOVERY_BLOCKER_CONFIRMED"
            explanation = (
                f"Dynare confirms the local-best likelihood improvement sign for {signs_confirmed}/3 samples, "
                "with fixed-R likelihood residuals below one log unit at true and local-best points."
            )
            rc = 0
        elif objective_available:
            classification = "local_best_pydsge_only_artifact_or_unconfirmed"
            verdict = "D184_LOCAL_BEST_NOT_CONFIRMED_BY_DYNARE"
            explanation = (
                f"Dynare objective values were available, but only {signs_confirmed}/3 samples confirmed the pydsge local-best improvement sign."
            )
            rc = 1
        else:
            classification = "local_best_replay_blocked"
            verdict = "D184_LOCAL_BEST_REPLAY_BLOCKED"
            explanation = "Dynare objective/prior values were not available for all true/local-best comparisons."
            rc = 1
        for row in compare_rows:
            row["classification"] = classification
        class_rows.extend(compare_rows)
        write_tsv(CLASS_TSV, class_rows, ["seed", "pydsge_delta_llike_best_minus_true", "dynare_delta_llike_best_minus_true", "sign_confirmed", "true_abs_residual", "best_abs_residual", "local_parity_ok", "objective_available", "classification"])
        result.update(
            {
                "verdict": verdict,
                "classification": classification,
                "classification_explanation": explanation,
                "signs_confirmed": signs_confirmed,
                "parity_ok": parity_ok,
                "objective_available": objective_available,
                "comparison_rows": compare_rows,
                "artifacts": {
                    "pydsge_true_vs_local_best": rel(PYDSGE_TSV),
                    "dynare_true_vs_local_best": rel(DYNA_TSV),
                    "classification": rel(CLASS_TSV),
                    "phase_result": rel(PHASE_RESULT),
                    "senior_pi_readout": rel(READOUT),
                    "gap_ledger": rel(GAP_LEDGER),
                    "node_card": rel(NODE_CARD),
                },
                "hashes": {
                    "d170_mod_sha256": sha256(D170_MOD),
                    "d170_mode_sha256": sha256(D170_MODE),
                    "d183_result_sha256": sha256(D183_RESULT),
                },
            }
        )
        return rc
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D184_LOCAL_BEST_REPLAY_BLOCKED_WITH_EXCEPTION"
        result["classification"] = "local_best_replay_blocked"
        result["classification_explanation"] = f"{type(exc).__name__}: {exc}"
        return 1
    finally:
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        write_text_artifacts(result)
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))


if __name__ == "__main__":
    raise SystemExit(main())
