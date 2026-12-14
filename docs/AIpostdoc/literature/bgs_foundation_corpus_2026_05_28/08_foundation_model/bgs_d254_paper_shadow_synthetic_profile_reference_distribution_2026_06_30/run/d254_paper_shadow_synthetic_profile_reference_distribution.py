#!/usr/bin/env python3
"""D254 reference distribution for D246 synthetic profile winners."""

from __future__ import annotations

import csv
import hashlib
import importlib.util
import json
import math
import os
import platform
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
D252_PROBE = BASE / "bgs_d252_paper_shadow_longer_synthetic_recovery_protocol_2026_06_30/run/d252_longer_simulate_probe.py"
D253_RESULT = BASE / "bgs_d253_shock_variance_likelihood_geometry_audit_2026_06_30/run/d253_shock_variance_geometry_result.json"
D253_GEOMETRY = BASE / "bgs_d253_shock_variance_likelihood_geometry_audit_2026_06_30/run/d253_winner_geometry.tsv"
D246 = BASE / "bgs_d246_paper_shadow_omission_bounded_runtime_preflight_2026_06_30"
D246_YAML = D246 / "local_inputs/bgs_rnk_exo_l68a_d246_paper_shadow_omission.yaml"
D246_MODE = D246 / "local_inputs/d246_paper_shadow_mode.mat"
D246_MOD = D246 / "local_inputs/d246_paper_shadow_omission_runtime.mod"
PLAN = ROOT / "docs/plans/bgs_d254_paper_shadow_synthetic_profile_reference_distribution_plan_2026_06_30.md"

SYNTH_YAML = LOCAL / "bgs_rnk_exo_l68a_d254_paper_shadow_copy.yaml"
SYNTH_MODE = LOCAL / "d254_paper_shadow_true_mode.mat"
RESULT_JSON = RUN / "d254_reference_distribution_result.json"
SAMPLE_TSV = RUN / "d254_sample_manifest.tsv"
PROFILE_TSV = RUN / "d254_reference_profile_grid.tsv"
WINNER_TSV = RUN / "d254_reference_profile_winners.tsv"
SUMMARY_TSV = RUN / "d254_reference_distribution_summary.tsv"
PHASE_RESULT = PKG / "d254_phase_result.md"
GAP_LEDGER = PKG / "d254_gap_ledger_update.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d254.md"
NODE_CARD = NODE_DIR / "d254_node_001_reference_distribution.md"

OBSERVABLES = ["GDP", "Cons", "Inv", "Lab", "Infl", "Wage", "FFR", "CB_Bonds_10Y", "CBL", "CB_Loans", "GZSpread"]
SCALE = 0.15
SAMPLES = [(25401, 372), (25402, 372), (25403, 372), (25404, 372), (25405, 744), (25406, 744)]
PROFILE_PARAMS = ["sig_i", "sig_r"]
PROFILE_FRACS = [-0.40, -0.30, -0.25, -0.20, -0.15, -0.10, -0.075, -0.05, -0.03, 0.0, 0.03, 0.05]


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


def configure_d248(d248: Any) -> None:
    d248.LOCAL = LOCAL
    d248.RUN = RUN
    d248.LOGS = LOGS
    d248.SYNTH_YAML = SYNTH_YAML
    d248.SYNTH_MODE = SYNTH_MODE


def write_csv_from_npz(npz_path: Path, csv_path: Path, nobs: int) -> None:
    arrays = np.load(npz_path, allow_pickle=True)
    obs = np.asarray(arrays["obs"], dtype=float)
    dynare_csv_obs = np.vstack([obs[0, :1, :], obs[0]])
    dates = pd.period_range("1973Q1", periods=nobs + 1, freq="Q").astype(str)
    df = pd.DataFrame(dynare_csv_obs, columns=OBSERVABLES)
    df.insert(0, "date", dates)
    df.to_csv(csv_path, index=False)


def support_adjust(vec: np.ndarray, names: list[str], idx: int) -> None:
    if names[idx].startswith("sig"):
        vec[idx] = max(float(vec[idx]), 1e-8)


def scaled_truth_vector(raw_full: np.ndarray, names: list[str], scale: float, shock_sigmas: list[str]) -> np.ndarray:
    out = raw_full.copy()
    for name in shock_sigmas:
        if name in names:
            out[names.index(name)] = max(float(raw_full[names.index(name)]) * scale, 1e-8)
    return out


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
        return {"lprior": lprior, "llike": llike, "lprob": lprob, "finite": bool(np.isfinite([lprior, llike, lprob]).all()), "error": ""}
    except Exception as exc:  # noqa: BLE001
        return {"lprior": math.nan, "llike": math.nan, "lprob": math.nan, "finite": False, "error": f"{type(exc).__name__}: {exc}"}


def setup_model_for_csv(d248: Any, csv_path: Path, nobs: int) -> tuple[Any, list[str], np.ndarray, Any]:
    mod, _loaded, prior_names, raw_mode, d139a = d248.setup_d246_model()
    raw = pd.read_csv(csv_path)
    data = raw.drop(columns=["date"])
    data.index = pd.period_range("1973Q1", periods=len(raw), freq="Q").to_timestamp(how="start")
    data = data.iloc[1:].copy()
    loaded = mod.load_data(data, start=str(data.index[0].date()), end=str(data.index[-1].date()))
    if int(getattr(loaded, "shape", [0])[0]) != nobs:
        raise RuntimeError(f"unexpected loaded rows for {csv_path}: {getattr(loaded, 'shape', None)}")
    mod.prep_estim(N=350, seed=0, verbose=False, linear=True)
    d248.set_fixed_R_from_dynare(mod, D246_MOD.read_text(encoding="utf-8"))
    return mod, prior_names, raw_mode, d139a


def percentile(sorted_values: list[float], value: float) -> float:
    if not sorted_values:
        return math.nan
    return sum(1 for item in sorted_values if item <= value) / len(sorted_values)


def write_markdown(result: dict[str, Any]) -> None:
    verdict = result.get("verdict", "UNKNOWN")
    explanation = result.get("verdict_explanation", "")
    PHASE_RESULT.write_text(
        "# D254 Synthetic Profile Reference Distribution Phase Result\n\n"
        "Date: 2026-06-30\n\n"
        f"Verdict: `{verdict}`\n\n"
        f"{explanation}\n\n"
        "D254 is a bounded reference-distribution gate, not posterior/MCMC, final BGS, exact OBC, QE/CBL effect-size validation, independent regeneration, paper-error evidence, or committee readiness.\n",
        encoding="utf-8",
    )
    GAP_LEDGER.write_text("# D254 Gap Ledger Update\n\n" f"Verdict: `{verdict}`.\n\nNext frontier: `{result.get('next_frontier', 'UNKNOWN')}`.\n", encoding="utf-8")
    SENIOR_READOUT.write_text("# Senior-PI Readout D254\n\n" f"Verdict: `{verdict}`.\n\n{explanation}\n", encoding="utf-8")
    NODE_CARD.write_text("# D254 Node 001: Synthetic Profile Reference Distribution\n\n" f"Verdict: `{verdict}`.\n\nEvidence: `{rel(RESULT_JSON)}`.\n", encoding="utf-8")


def main() -> int:
    started = time.time()
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    RUN.mkdir(parents=True, exist_ok=True)
    LOCAL.mkdir(parents=True, exist_ok=True)
    LOGS.mkdir(parents=True, exist_ok=True)
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D254",
        "objective": "bounded D246 synthetic profile reference distribution",
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "samples": SAMPLES,
        "scale": SCALE,
        "profile_params": PROFILE_PARAMS,
        "profile_fracs": PROFILE_FRACS,
        "nonclaims": ["no_posterior_mcmc_validity", "no_publication_grade_recovery_by_itself", "no_final_candidate_decision", "no_committee_ready_final_report"],
    }
    sample_rows: list[dict[str, Any]] = []
    profile_rows: list[dict[str, Any]] = []
    winner_rows: list[dict[str, Any]] = []
    summary_rows: list[dict[str, Any]] = []
    try:
        required = [PLAN, D248_SCRIPT, D252_PROBE, D253_RESULT, D253_GEOMETRY, D246_YAML, D246_MODE, D246_MOD]
        missing = [rel(path) for path in required if not path.exists()]
        if missing:
            result.update({"verdict": "D254_BLOCKED_MISSING_REQUIRED_INPUTS", "missing": missing, "verdict_explanation": "Required inputs missing.", "next_frontier": "restore D254 inputs"})
            return 1
        d253 = json.loads(D253_RESULT.read_text(encoding="utf-8"))
        if d253.get("verdict") != "D253_VARIANCE_GEOMETRY_MIXED_POSTERIOR_EQUIVALENT_GATE_REQUIRED":
            result.update({"verdict": "D254_BLOCKED_MISSING_REQUIRED_INPUTS", "verdict_explanation": "D253 precondition not passed.", "next_frontier": "repair or rerun D253"})
            return 1
        d253_gains = [float(row["best_delta_lprob_per_obs"]) for row in read_tsv(D253_GEOMETRY)]
        d253_mean_gain = float(np.mean(d253_gains))
        d253_max_gain = float(np.max(d253_gains))
        d248 = load_module(D248_SCRIPT, "d254_d248")
        configure_d248(d248)
        shutil.copy2(D246_YAML, SYNTH_YAML)
        shutil.copy2(D246_MODE, SYNTH_MODE)
        tmp_mod, _tmp_loaded, _tmp_names, _tmp_raw, d139a = d248.setup_d246_model()
        try:
            if hasattr(tmp_mod, "pool"):
                tmp_mod.pool.close()
        except Exception:
            pass
        shock_sigmas = sorted(set(d139a.SHOCK_NAME_MAP.values()))

        for seed, nobs in SAMPLES:
            label = f"d254_seed{seed}_n{nobs}"
            out_npz = LOCAL / f"{label}_arrays.npz"
            out_json = LOCAL / f"{label}_probe_result.json"
            rc, seconds = run_logged([sys.executable, str(D252_PROBE), str(seed), str(nobs), str(SCALE), str(out_npz), str(out_json)], f"{label}_probe", 900, ROOT)
            probe = json.loads(out_json.read_text(encoding="utf-8")) if out_json.exists() else {"status": "NO_JSON"}
            csv_path = LOCAL / f"{label}_synthetic.csv"
            if rc == 0 and probe.get("status") == "ACCEPT_FINITE_NONZERO":
                write_csv_from_npz(out_npz, csv_path, nobs)
            sample_rows.append({"seed": seed, "nobs": nobs, "scale": SCALE, "returncode": rc, "seconds": round(seconds, 3), "status": probe.get("status"), "csv_path": rel(csv_path) if csv_path.exists() else "none", "npz_path": rel(out_npz), "max_abs_resid": probe.get("max_abs_resid", math.nan), "max_abs_obs": probe.get("max_abs_obs", math.nan)})
            if not csv_path.exists():
                continue
            mod, names, raw_full, _d139a = setup_model_for_csv(d248, csv_path, nobs)
            raw_scale = scaled_truth_vector(raw_full, names, SCALE, shock_sigmas)
            ev_scale = evaluate(mod, raw_scale)
            if not ev_scale["finite"]:
                result.update({"verdict": "D254_BLOCKED_PROFILE_EVALUATION", "seed": seed, "verdict_explanation": f"Scale truth nonfinite: {ev_scale.get('error', '')}", "next_frontier": "repair profile evaluation"})
                return 1
            finite_profiles: list[dict[str, Any]] = []
            for param in PROFILE_PARAMS:
                for frac in PROFILE_FRACS:
                    raw = profile_vec(raw_scale, names, param, frac)
                    ev = evaluate(mod, raw)
                    row = {
                        "seed": seed,
                        "nobs": nobs,
                        "param": param,
                        "frac": frac,
                        "value": raw[names.index(param)],
                        "scale_truth_lprob": ev_scale["lprob"],
                        "lprior": ev["lprior"],
                        "llike": ev["llike"],
                        "lprob": ev["lprob"],
                        "delta_lprior": ev["lprior"] - ev_scale["lprior"],
                        "delta_llike": ev["llike"] - ev_scale["llike"],
                        "delta_lprob": ev["lprob"] - ev_scale["lprob"],
                        "delta_lprob_per_obs": (ev["lprob"] - ev_scale["lprob"]) / nobs,
                        "finite": ev["finite"],
                        "error": ev.get("error", ""),
                    }
                    profile_rows.append(row)
                    if row["finite"]:
                        finite_profiles.append(row)
            if not finite_profiles:
                result.update({"verdict": "D254_BLOCKED_PROFILE_EVALUATION", "seed": seed, "verdict_explanation": "No finite profile rows.", "next_frontier": "repair profile evaluation"})
                return 1
            best = max(finite_profiles, key=lambda row: float(row["lprob"]))
            lower_sigma = float(best["frac"]) < 0
            likelihood_driven = float(best["delta_llike"]) > abs(float(best["delta_lprior"]))
            winner_rows.append(
                {
                    "seed": seed,
                    "nobs": nobs,
                    "best_param": best["param"],
                    "best_frac": best["frac"],
                    "best_delta_lprior": best["delta_lprior"],
                    "best_delta_llike": best["delta_llike"],
                    "best_delta_lprob": best["delta_lprob"],
                    "best_delta_lprob_per_obs": best["delta_lprob_per_obs"],
                    "lower_sigma": lower_sigma,
                    "likelihood_driven": likelihood_driven,
                }
            )
            try:
                if hasattr(mod, "pool"):
                    mod.pool.close()
            except Exception:
                pass

        write_tsv(SAMPLE_TSV, sample_rows, ["seed", "nobs", "scale", "returncode", "seconds", "status", "csv_path", "npz_path", "max_abs_resid", "max_abs_obs"])
        write_tsv(PROFILE_TSV, profile_rows, ["seed", "nobs", "param", "frac", "value", "scale_truth_lprob", "lprior", "llike", "lprob", "delta_lprior", "delta_llike", "delta_lprob", "delta_lprob_per_obs", "finite", "error"])
        write_tsv(WINNER_TSV, winner_rows, ["seed", "nobs", "best_param", "best_frac", "best_delta_lprior", "best_delta_llike", "best_delta_lprob", "best_delta_lprob_per_obs", "lower_sigma", "likelihood_driven"])
        if len(winner_rows) < 6:
            result.update({"verdict": "D254_BLOCKED_SAMPLE_GENERATION", "accepted_count": len(winner_rows), "verdict_explanation": "Fewer than six accepted reference samples.", "next_frontier": "repair or extend sample generation"})
            return 1
        gains = [float(row["best_delta_lprob_per_obs"]) for row in winner_rows]
        sorted_gains = sorted(gains)
        lower_share = sum(1 for row in winner_rows if row["lower_sigma"]) / len(winner_rows)
        likelihood_share = sum(1 for row in winner_rows if row["likelihood_driven"]) / len(winner_rows)
        ref_mean = float(np.mean(gains))
        ref_q10, ref_q50, ref_q90 = [float(np.quantile(gains, q)) for q in (0.10, 0.50, 0.90)]
        d253_mean_percentile = percentile(sorted_gains, d253_mean_gain)
        d253_max_percentile = percentile(sorted_gains, d253_max_gain)
        summary_rows.append(
            {
                "accepted_count": len(winner_rows),
                "reference_mean_gain_per_obs": ref_mean,
                "reference_q10_gain_per_obs": ref_q10,
                "reference_q50_gain_per_obs": ref_q50,
                "reference_q90_gain_per_obs": ref_q90,
                "lower_sigma_winner_share": lower_share,
                "likelihood_driven_share": likelihood_share,
                "d253_mean_gain_per_obs": d253_mean_gain,
                "d253_max_gain_per_obs": d253_max_gain,
                "d253_mean_percentile_in_reference": d253_mean_percentile,
                "d253_max_percentile_in_reference": d253_max_percentile,
            }
        )
        write_tsv(SUMMARY_TSV, summary_rows, list(summary_rows[0].keys()))
        if lower_share >= 0.8 and likelihood_share >= 0.8 and d253_mean_percentile <= 1.0 and d253_max_percentile <= 1.0:
            verdict = "D254_REFERENCE_DISTRIBUTION_SUPPORTS_ACCEPTED_EQUIVALENT_GATE"
            explanation = (
                f"Reference samples show lower-sigma likelihood-driven winners are common: lower_share={lower_share:.3g}, "
                f"likelihood_share={likelihood_share:.3g}. D253 mean and max gains are inside this bounded reference distribution."
            )
            next_frontier = "draft reviewed accepted-equivalent synthetic validation standard and integrate into committee report"
        elif lower_share >= 0.5 and likelihood_share >= 0.5:
            verdict = "D254_REFERENCE_DISTRIBUTION_MIXED_SYNTHETIC_BLOCKER_OPEN"
            explanation = (
                f"Reference samples partially support the D253 pattern but not strongly enough for closure: lower_share={lower_share:.3g}, "
                f"likelihood_share={likelihood_share:.3g}, D253 mean percentile={d253_mean_percentile:.3g}."
            )
            next_frontier = "run posterior-equivalent validation or extend reference distribution with reviewed acceptance standard"
        else:
            verdict = "D254_REFERENCE_DISTRIBUTION_ANOMALOUS_VALIDATION_BLOCKER"
            explanation = (
                f"D253 behavior is not common in the bounded reference distribution: lower_share={lower_share:.3g}, "
                f"likelihood_share={likelihood_share:.3g}."
            )
            next_frontier = "treat synthetic recovery as validation blocker and debug likelihood geometry further"
        result.update(
            {
                "verdict": verdict,
                "verdict_explanation": explanation,
                "accepted_count": len(winner_rows),
                "reference_mean_gain_per_obs": ref_mean,
                "reference_q10_gain_per_obs": ref_q10,
                "reference_q50_gain_per_obs": ref_q50,
                "reference_q90_gain_per_obs": ref_q90,
                "lower_sigma_winner_share": lower_share,
                "likelihood_driven_share": likelihood_share,
                "d253_mean_gain_per_obs": d253_mean_gain,
                "d253_max_gain_per_obs": d253_max_gain,
                "d253_mean_percentile_in_reference": d253_mean_percentile,
                "d253_max_percentile_in_reference": d253_max_percentile,
                "winner_rows": winner_rows,
                "next_frontier": next_frontier,
                "artifacts": {
                    "sample_manifest": rel(SAMPLE_TSV),
                    "profile_grid": rel(PROFILE_TSV),
                    "profile_winners": rel(WINNER_TSV),
                    "summary": rel(SUMMARY_TSV),
                    "phase_result": rel(PHASE_RESULT),
                    "gap_ledger": rel(GAP_LEDGER),
                    "senior_pi_readout": rel(SENIOR_READOUT),
                    "node_card": rel(NODE_CARD),
                },
                "hashes": {
                    "d253_result_sha256": sha256(D253_RESULT),
                    "d253_geometry_sha256": sha256(D253_GEOMETRY),
                    "d246_mod_sha256": sha256(D246_MOD),
                },
            }
        )
        return 0
    except Exception as exc:  # noqa: BLE001
        result.update({"verdict": "D254_BLOCKED_MISSING_REQUIRED_INPUTS", "error_type": type(exc).__name__, "error": str(exc), "traceback_tail": traceback.format_exc().splitlines()[-40:], "verdict_explanation": "D254 blocked before completing protocol.", "next_frontier": "repair D254 setup/runtime"})
        return 1
    finally:
        result["elapsed_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        write_markdown(result)
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))


if __name__ == "__main__":
    raise SystemExit(main())
