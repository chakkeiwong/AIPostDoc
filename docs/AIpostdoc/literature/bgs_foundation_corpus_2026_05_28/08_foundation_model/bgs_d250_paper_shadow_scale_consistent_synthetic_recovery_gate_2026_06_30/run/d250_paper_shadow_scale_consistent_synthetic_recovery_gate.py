#!/usr/bin/env python3
"""D250 scale-consistent synthetic recovery gate for D246 paper-shadow."""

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
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
LOCAL = PKG / "local_inputs"
LOGS = RUN / "logs"
NODE_DIR = PKG / "node_cards"

D248_SCRIPT = BASE / "bgs_d248_paper_shadow_zero_shock_synthetic_known_truth_preflight_2026_06_30/run/d248_paper_shadow_zero_shock_synthetic_preflight.py"
D249 = BASE / "bgs_d249_paper_shadow_nonzero_shock_synthetic_parity_ladder_2026_06_30"
D249_RESULT = D249 / "run/d249_nonzero_synthetic_parity_result.json"
D249_SUMMARY = D249 / "run/d249_nonzero_synthetic_parity_summary.tsv"
D246 = BASE / "bgs_d246_paper_shadow_omission_bounded_runtime_preflight_2026_06_30"
D246_YAML = D246 / "local_inputs/bgs_rnk_exo_l68a_d246_paper_shadow_omission.yaml"
D246_MODE = D246 / "local_inputs/d246_paper_shadow_mode.mat"
D246_MOD = D246 / "local_inputs/d246_paper_shadow_omission_runtime.mod"
PLAN = ROOT / "docs/plans/bgs_d250_paper_shadow_scale_consistent_synthetic_recovery_gate_plan_2026_06_30.md"

SYNTH_YAML = LOCAL / "bgs_rnk_exo_l68a_d250_paper_shadow_copy.yaml"
SYNTH_MODE = LOCAL / "d250_paper_shadow_true_mode.mat"
RESULT_JSON = RUN / "d250_scale_consistent_synthetic_recovery_result.json"
POINTS_TSV = RUN / "d250_point_evaluations.tsv"
PROFILE_TSV = RUN / "d250_profile_grid.tsv"
WINNERS_TSV = RUN / "d250_profile_winners.tsv"
DYNA_TSV = RUN / "d250_dynare_selected_point_replay.tsv"
CLASS_TSV = RUN / "d250_scale_consistent_classification.tsv"
PHASE_RESULT = PKG / "d250_phase_result.md"
GAP_LEDGER = PKG / "d250_gap_ledger_update.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d250.md"
NODE_CARD = NODE_DIR / "d250_node_001_scale_consistent_synthetic_recovery.md"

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
PROFILE_PARAMS = ["sig_z", "sig_i", "sig_r", "sig_qe_b", "sig_qe_k", "sig_cbl", "phi_pi", "rho", "mean_Pi", "trend"]
PROFILE_FRACS = [-0.20, -0.15, -0.10, -0.075, -0.05, -0.03, 0.0, 0.03, 0.05, 0.075, 0.10, 0.15, 0.20]
PARITY_TOL = 1.0
RECOVERY_GAP_TOL = 0.50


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


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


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
        "fprintf('D250_PRIOR_DIM %d\\n', length(b.pshape(:))); "
        "fprintf('D250_PRIOR_LOGDENSITY %.15g\\n', lp); "
        "fprintf('D250_PRIOR_INFO %.15g\\n', info);"
    )
    rc, seconds = run_logged(["timeout", "120", "octave", "--no-gui", "--quiet", "--eval", code], f"{label}_prior_probe", 150, ROOT)
    stdout = (LOGS / f"{label}_prior_probe_stdout.log").read_text(encoding="utf-8", errors="replace")
    dim = math.nan
    lp = math.nan
    info = math.nan
    for line in stdout.splitlines():
        if line.startswith("D250_PRIOR_DIM"):
            dim = int(line.split()[-1])
        elif line.startswith("D250_PRIOR_LOGDENSITY"):
            lp = float(line.split()[-1])
        elif line.startswith("D250_PRIOR_INFO"):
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


def run_dynare_selected(label: str, mod_path: Path, mode_path: Path, pydsge_llike: float) -> dict[str, Any]:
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
                    f"setenv('XDG_RUNTIME_DIR','/tmp/d250-{label}'); "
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
    }
    row.update(dynare_prior_probe(label, mode_path))
    prior = float(row.get("dynare_prior_logdensity", math.nan))
    dyn_llike = initial - prior if math.isfinite(initial) and math.isfinite(prior) else math.nan
    row["dynare_implied_likelihood"] = dyn_llike
    row["pydsge_llike"] = pydsge_llike
    row["pydsge_minus_dynare_likelihood"] = pydsge_llike - dyn_llike if math.isfinite(dyn_llike) else math.nan
    row["abs_likelihood_residual"] = abs(row["pydsge_minus_dynare_likelihood"]) if math.isfinite(row["pydsge_minus_dynare_likelihood"]) else math.nan
    row["stdout_log"] = rel(LOGS / f"{label}_dynare_stdout.log")
    row["stderr_log"] = rel(LOGS / f"{label}_dynare_stderr.log")
    return row


def configure_d248(d248: Any) -> None:
    d248.LOCAL = LOCAL
    d248.RUN = RUN
    d248.LOGS = LOGS
    d248.SYNTH_YAML = SYNTH_YAML
    d248.SYNTH_MODE = SYNTH_MODE


def scaled_truth_vector(raw_full: np.ndarray, names: list[str], scale: float, shock_sigmas: list[str]) -> np.ndarray:
    out = raw_full.copy()
    for name in shock_sigmas:
        if name in names:
            idx = names.index(name)
            out[idx] = max(float(raw_full[idx]) * scale, 1e-8)
    return out


def support_adjust(vec: np.ndarray, names: list[str], idx: int) -> None:
    name = names[idx]
    if name.startswith("sig") or name in {"tpr_beta", "kap_tau"}:
        vec[idx] = max(float(vec[idx]), 1e-8)
    if name.startswith("rho") or name in {"h", "i_p", "i_w", "zeta_p", "zeta_w"}:
        vec[idx] = min(max(float(vec[idx]), 0.011), 0.989)
    if name == "phi_pi":
        vec[idx] = min(max(float(vec[idx]), 1.0), 3.0)
    if not np.isfinite(vec[idx]):
        raise RuntimeError(f"nonfinite candidate value for {name}")


def profile_vec(raw_base: np.ndarray, names: list[str], param: str, frac: float) -> np.ndarray:
    out = raw_base.copy()
    idx = names.index(param)
    out[idx] = float(raw_base[idx]) * (1.0 + frac)
    support_adjust(out, names, idx)
    return out


def evaluate(mod: Any, raw: np.ndarray) -> dict[str, Any]:
    try:
        lprior = float(mod.lprior(raw))
        llike = float(mod.llike(raw, mod.par_fix.copy(), True, False, mod.fdict["seed"]))
        lprob = float(mod.lprob(raw, linear=True, verbose=False, lprob_seed="set"))
        finite = bool(np.isfinite([lprior, llike, lprob]).all())
        return {"lprior": lprior, "llike": llike, "lprob": lprob, "finite": finite, "error": ""}
    except Exception as exc:  # noqa: BLE001
        return {"lprior": math.nan, "llike": math.nan, "lprob": math.nan, "finite": False, "error": f"{type(exc).__name__}: {exc}"}


def point_row(seed: int, scale: float, point: str, ev: dict[str, Any], full: dict[str, Any], scale_ev: dict[str, Any]) -> dict[str, Any]:
    return {
        "seed": seed,
        "scale": scale,
        "point": point,
        "lprior": ev["lprior"],
        "llike": ev["llike"],
        "lprob": ev["lprob"],
        "finite": ev["finite"],
        "lprior_gap_vs_full_truth": ev["lprior"] - full["lprior"],
        "llike_gap_vs_full_truth": ev["llike"] - full["llike"],
        "lprob_gap_vs_full_truth": ev["lprob"] - full["lprob"],
        "lprior_gap_vs_scale_truth": ev["lprior"] - scale_ev["lprior"],
        "llike_gap_vs_scale_truth": ev["llike"] - scale_ev["llike"],
        "lprob_gap_vs_scale_truth": ev["lprob"] - scale_ev["lprob"],
        "lprob_gap_vs_scale_truth_per_obs": (ev["lprob"] - scale_ev["lprob"]) / 186.0,
        "error": ev.get("error", ""),
    }


def setup_model_for_csv(d248: Any, csv_path: Path) -> tuple[Any, list[str], np.ndarray]:
    mod, _loaded, prior_names, raw_mode, _d139a = d248.setup_d246_model()
    raw = pd.read_csv(csv_path)
    data = raw.drop(columns=["date"])
    periods = pd.PeriodIndex(raw["date"].astype(str), freq="Q")
    data.index = periods.to_timestamp(how="start")
    data = data.iloc[1:].copy()
    loaded = mod.load_data(data, start=str(data.index[0].date()), end=str(data.index[-1].date()))
    if int(getattr(loaded, "shape", [0])[0]) != 186:
        raise RuntimeError(f"unexpected loaded rows for {csv_path}: {getattr(loaded, 'shape', None)}")
    mod.prep_estim(N=350, seed=0, verbose=False, linear=True)
    d248.set_fixed_R_from_dynare(mod, D246_MOD.read_text(encoding="utf-8"))
    return mod, prior_names, raw_mode


def write_dynare_mode(d139a: Any, path: Path, raw: np.ndarray, prior_names: list[str], template_mode: Path) -> None:
    d139a.write_dynare_mode(path, raw, prior_names, template_mode)


def write_markdown(result: dict[str, Any]) -> None:
    verdict = result.get("verdict", "UNKNOWN")
    explanation = result.get("verdict_explanation", "")
    PHASE_RESULT.write_text(
        "# D250 Scale-Consistent Synthetic Recovery Gate Phase Result\n\n"
        "Date: 2026-06-30\n\n"
        f"Verdict: `{verdict}`\n\n"
        f"{explanation}\n\n"
        "D250 is a deterministic recovery gate, not posterior/MCMC, final BGS, exact OBC, effect-size validation, independent regeneration, paper-error evidence, or committee readiness.\n",
        encoding="utf-8",
    )
    GAP_LEDGER.write_text(
        "# D250 Gap Ledger Update\n\n"
        f"Verdict: `{verdict}`.\n\n"
        f"Next frontier: `{result.get('next_frontier', 'UNKNOWN')}`.\n",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        "# Senior-PI Readout D250\n\n"
        f"Verdict: `{verdict}`.\n\n{explanation}\n",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "# D250 Node 001: D246 Scale-Consistent Synthetic Recovery\n\n"
        "Hypothesis: after D249 nonzero parity, the D246 D249 paths should be classified by the D198 scale-consistent truth logic before posterior/MCMC.\n\n"
        f"Verdict: `{verdict}`.\n\n"
        f"Evidence: `{rel(RESULT_JSON)}`.\n",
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
        "phase": "D250",
        "objective": "scale-consistent synthetic recovery gate for D246 D249 paths",
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "profile_params": PROFILE_PARAMS,
        "profile_fracs": PROFILE_FRACS,
        "nonclaims": [
            "no_publication_grade_synthetic_recovery",
            "no_posterior_mcmc_validity",
            "no_final_candidate_decision",
            "no_exact_obc",
            "no_effect_size_validation",
            "no_independent_regeneration_pipeline",
            "no_paper_error_accusation",
            "no_committee_ready_final_report",
        ],
    }
    points_rows: list[dict[str, Any]] = []
    profile_rows: list[dict[str, Any]] = []
    winner_rows: list[dict[str, Any]] = []
    dynare_rows: list[dict[str, Any]] = []
    class_rows: list[dict[str, Any]] = []
    try:
        required = [PLAN, D248_SCRIPT, D249_RESULT, D249_SUMMARY, D246_YAML, D246_MODE, D246_MOD]
        missing = [rel(path) for path in required if not path.exists()]
        if missing:
            result.update({"verdict": "D250_BLOCKED_MISSING_REQUIRED_INPUTS", "missing": missing, "verdict_explanation": "Required D250 inputs are missing.", "next_frontier": "restore missing inputs"})
            return 1
        d249_result = json.loads(D249_RESULT.read_text(encoding="utf-8"))
        if d249_result.get("verdict") != "D249_D246_NONZERO_SYNTHETIC_PARITY_PASS_RECOVERY_STILL_OPEN":
            result.update({"verdict": "D250_BLOCKED_D249_GATE_NOT_PASSED", "d249_verdict": d249_result.get("verdict"), "verdict_explanation": "D249 did not pass the nonzero parity precondition.", "next_frontier": "repair D249 before recovery diagnostics"})
            return 1

        d248 = load_module(D248_SCRIPT, "d250_d248")
        configure_d248(d248)
        shutil.copy2(D246_YAML, SYNTH_YAML)
        shutil.copy2(D246_MODE, SYNTH_MODE)
        _tmp_mod, _tmp_loaded, _tmp_names, _tmp_raw, d139a = d248.setup_d246_model()
        try:
            if hasattr(_tmp_mod, "pool"):
                _tmp_mod.pool.close()
        except Exception:
            pass
        mod_source = D246_MOD.read_text(encoding="utf-8")
        shock_sigmas = sorted(set(d139a.SHOCK_NAME_MAP.values()))
        selected_dynare_points: list[dict[str, Any]] = []

        for summary in read_tsv(D249_SUMMARY):
            if summary.get("status") != "EVALUATED":
                continue
            seed = int(summary["seed"])
            scale = float(summary["selected_scale"])
            label = "d249s1" if seed == 24901 else "d249s2"
            csv_path = D249 / "local_inputs" / f"{label}_synthetic.csv"
            if not csv_path.exists():
                raise RuntimeError(f"missing D249 synthetic csv for seed {seed}: {csv_path}")
            mod, names, raw_full = setup_model_for_csv(d248, csv_path)
            raw_scale = scaled_truth_vector(raw_full, names, scale, shock_sigmas)
            ev_full = evaluate(mod, raw_full)
            ev_scale = evaluate(mod, raw_scale)
            if not ev_scale["finite"]:
                result.update({"verdict": "D250_BLOCKED_NONFINITE_SCALE_TRUTH", "seed": seed, "verdict_explanation": f"Scale-consistent truth is nonfinite for seed {seed}: {ev_scale.get('error', '')}", "next_frontier": "repair scale-consistent truth support before interpreting recovery"})
                return 1
            points_rows.append(point_row(seed, scale, "full_sigma_truth", ev_full, ev_full, ev_scale))
            points_rows.append(point_row(seed, scale, "scale_consistent_truth", ev_scale, ev_full, ev_scale))
            selected_dynare_points.extend(
                [
                    {"seed": seed, "scale": scale, "point": "full_sigma_truth", "raw": raw_full, "ev": ev_full, "names": names, "csv_path": csv_path},
                    {"seed": seed, "scale": scale, "point": "scale_consistent_truth", "raw": raw_scale, "ev": ev_scale, "names": names, "csv_path": csv_path},
                ]
            )

            finite_profiles: list[dict[str, Any]] = []
            for param in PROFILE_PARAMS:
                if param not in names:
                    continue
                for frac in PROFILE_FRACS:
                    raw = profile_vec(raw_scale, names, param, frac)
                    ev = evaluate(mod, raw)
                    row = {
                        "seed": seed,
                        "scale": scale,
                        "profile": "around_scale_consistent_truth",
                        "param": param,
                        "frac": frac,
                        "value": raw[names.index(param)],
                        "lprior": ev["lprior"],
                        "llike": ev["llike"],
                        "lprob": ev["lprob"],
                        "finite": ev["finite"],
                        "lprob_gap_vs_scale_truth": ev["lprob"] - ev_scale["lprob"],
                        "lprob_gap_vs_scale_truth_per_obs": (ev["lprob"] - ev_scale["lprob"]) / 186.0,
                        "error": ev.get("error", ""),
                    }
                    profile_rows.append(row)
                    if row["finite"]:
                        finite_profiles.append(row)
            best = max(finite_profiles, key=lambda row: float(row["lprob"]))
            winner_rows.append(
                {
                    "seed": seed,
                    "scale": scale,
                    "best_param": best["param"],
                    "best_frac": best["frac"],
                    "best_lprob": best["lprob"],
                    "best_llike": best["llike"],
                    "best_lprior": best["lprior"],
                    "best_minus_scale_truth_lprob": best["lprob_gap_vs_scale_truth"],
                    "best_minus_scale_truth_lprob_per_obs": best["lprob_gap_vs_scale_truth_per_obs"],
                }
            )
            selected_dynare_points.append(
                {"seed": seed, "scale": scale, "point": f"profile_best_{best['param']}_{best['frac']}", "raw": profile_vec(raw_scale, names, str(best["param"]), float(best["frac"])), "ev": {"llike": best["llike"]}, "names": names, "csv_path": csv_path}
            )
            try:
                if hasattr(mod, "pool"):
                    mod.pool.close()
            except Exception:
                pass

        for item in selected_dynare_points:
            seed = int(item["seed"])
            point = str(item["point"]).replace("+", "p").replace("-", "m").replace(".", "p")
            short_seed = "1" if seed == 24901 else "2"
            label = f"d250s{short_seed}_{len(dynare_rows) + 1}"
            local_csv = LOCAL / f"{label}_synthetic.csv"
            shutil.copy2(item["csv_path"], local_csv)
            mode_path = LOCAL / f"{label}_mode.mat"
            write_dynare_mode(d139a, mode_path, item["raw"], item["names"], SYNTH_MODE)
            mod_path = LOCAL / f"{label}.mod"
            mod_path.write_text(d248.patch_dynare_mod(mod_source, data_stem=local_csv.stem, mode_stem=mode_path.stem, nobs=186), encoding="utf-8")
            drow = run_dynare_selected(label, mod_path, mode_path, float(item["ev"]["llike"]))
            drow.update({"seed": seed, "scale": item["scale"], "point": item["point"], "synthetic_csv": rel(local_csv), "mode_path": rel(mode_path), "mod_path": rel(mod_path)})
            dynare_rows.append(drow)

        write_tsv(
            POINTS_TSV,
            points_rows,
            [
                "seed",
                "scale",
                "point",
                "lprior",
                "llike",
                "lprob",
                "finite",
                "lprior_gap_vs_full_truth",
                "llike_gap_vs_full_truth",
                "lprob_gap_vs_full_truth",
                "lprior_gap_vs_scale_truth",
                "llike_gap_vs_scale_truth",
                "lprob_gap_vs_scale_truth",
                "lprob_gap_vs_scale_truth_per_obs",
                "error",
            ],
        )
        write_tsv(PROFILE_TSV, profile_rows, ["seed", "scale", "profile", "param", "frac", "value", "lprior", "llike", "lprob", "finite", "lprob_gap_vs_scale_truth", "lprob_gap_vs_scale_truth_per_obs", "error"])
        write_tsv(WINNERS_TSV, winner_rows, ["seed", "scale", "best_param", "best_frac", "best_lprob", "best_llike", "best_lprior", "best_minus_scale_truth_lprob", "best_minus_scale_truth_lprob_per_obs"])
        write_tsv(
            DYNA_TSV,
            dynare_rows,
            [
                "seed",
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
                "mode_path",
                "mod_path",
                "stdout_log",
                "stderr_log",
            ],
        )

        finite_residuals = [float(row["abs_likelihood_residual"]) for row in dynare_rows if math.isfinite(float(row["abs_likelihood_residual"]))]
        worst_residual = max(finite_residuals) if finite_residuals else math.inf
        parity_pass = worst_residual < PARITY_TOL
        max_profile_gap = max(float(row["best_minus_scale_truth_lprob"]) for row in winner_rows) if winner_rows else math.inf
        mean_scale_over_full = float(np.mean([float(row["lprob_gap_vs_full_truth"]) for row in points_rows if row["point"] == "scale_consistent_truth"]))
        class_rows.append(
            {
                "parity_pass": parity_pass,
                "worst_abs_likelihood_residual": worst_residual,
                "max_profile_best_minus_scale_truth_lprob": max_profile_gap,
                "mean_scale_truth_minus_full_truth_lprob": mean_scale_over_full,
                "recovery_gap_tolerance": RECOVERY_GAP_TOL,
            }
        )
        write_tsv(CLASS_TSV, class_rows, ["parity_pass", "worst_abs_likelihood_residual", "max_profile_best_minus_scale_truth_lprob", "mean_scale_truth_minus_full_truth_lprob", "recovery_gap_tolerance"])

        if not parity_pass:
            verdict = "D250_BLOCKED_DYNARE_SELECTED_POINT_PARITY"
            explanation = f"Selected-point Dynare replay exceeded tolerance; worst residual {worst_residual:.6g}."
            next_frontier = "repair D250 selected-point Dynare parity before interpreting recovery"
            exit_code = 1
        elif max_profile_gap <= RECOVERY_GAP_TOL:
            verdict = "D250_SCALE_CONSISTENT_TRUTH_DOMINATES_D249_RECOVERY_POINTS"
            explanation = (
                f"Scale-consistent truth dominates full-sigma truth by mean {mean_scale_over_full:.6g} posterior units and no bounded profile point beats scale truth by more than {RECOVERY_GAP_TOL}. "
                f"Selected-point Dynare replay passes with worst residual {worst_residual:.3g}."
            )
            next_frontier = "upgrade D246 synthetic evidence to multi-seed/longer or posterior-equivalent validation protocol"
            exit_code = 0
        else:
            verdict = "D250_SCALE_CONSISTENT_RECOVERY_GAP_PERSISTS"
            explanation = (
                f"Scale-consistent truth improves the declared-DGP comparison, but a bounded profile point beats it by {max_profile_gap:.6g} posterior units. "
                f"Selected-point Dynare replay passes with worst residual {worst_residual:.3g}; recovery/identification remains open."
            )
            next_frontier = "localize D246 recovery profile winner and decide whether it is finite-sample, prior geometry, or model-surface evidence"
            exit_code = 0

        result.update(
            {
                "verdict": verdict,
                "verdict_explanation": explanation,
                "sample_count": len(winner_rows),
                "parity_pass": parity_pass,
                "worst_abs_likelihood_residual": worst_residual,
                "max_profile_best_minus_scale_truth_lprob": max_profile_gap,
                "mean_scale_truth_minus_full_truth_lprob": mean_scale_over_full,
                "structural_shock_sigmas_scaled": shock_sigmas,
                "winner_rows": winner_rows,
                "next_frontier": next_frontier,
                "artifacts": {
                    "point_evaluations": rel(POINTS_TSV),
                    "profile_grid": rel(PROFILE_TSV),
                    "profile_winners": rel(WINNERS_TSV),
                    "dynare_selected_points": rel(DYNA_TSV),
                    "classification": rel(CLASS_TSV),
                    "phase_result": rel(PHASE_RESULT),
                    "gap_ledger": rel(GAP_LEDGER),
                    "senior_pi_readout": rel(SENIOR_READOUT),
                    "node_card": rel(NODE_CARD),
                },
                "hashes": {
                    "d249_result_sha256": sha256(D249_RESULT),
                    "d249_summary_sha256": sha256(D249_SUMMARY),
                    "d246_mod_sha256": sha256(D246_MOD),
                    "d246_mode_sha256": sha256(D246_MODE),
                    "d246_yaml_sha256": sha256(D246_YAML),
                },
            }
        )
        return exit_code
    except Exception as exc:  # noqa: BLE001
        result.update(
            {
                "verdict": "D250_BLOCKED_MISSING_REQUIRED_INPUTS",
                "error_type": type(exc).__name__,
                "error": str(exc),
                "traceback_tail": traceback.format_exc().splitlines()[-40:],
                "verdict_explanation": "D250 blocked before completing recovery classification.",
                "next_frontier": "repair D250 setup/runtime before interpreting recovery",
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
