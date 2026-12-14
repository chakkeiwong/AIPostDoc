#!/usr/bin/env python3
"""D251 localize D250 recovery profile geometry for D246 paper-shadow."""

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

D249 = BASE / "bgs_d249_paper_shadow_nonzero_shock_synthetic_parity_ladder_2026_06_30"
D250 = BASE / "bgs_d250_paper_shadow_scale_consistent_synthetic_recovery_gate_2026_06_30"
D248_SCRIPT = BASE / "bgs_d248_paper_shadow_zero_shock_synthetic_known_truth_preflight_2026_06_30/run/d248_paper_shadow_zero_shock_synthetic_preflight.py"
D249_PROBE = D249 / "run/d249_simulate_probe.py"
D249_RESULT = D249 / "run/d249_nonzero_synthetic_parity_result.json"
D249_SUMMARY = D249 / "run/d249_nonzero_synthetic_parity_summary.tsv"
D250_SCRIPT = D250 / "run/d250_paper_shadow_scale_consistent_synthetic_recovery_gate.py"
D250_RESULT = D250 / "run/d250_scale_consistent_synthetic_recovery_result.json"
D250_PROFILE = D250 / "run/d250_profile_grid.tsv"
D246 = BASE / "bgs_d246_paper_shadow_omission_bounded_runtime_preflight_2026_06_30"
D246_YAML = D246 / "local_inputs/bgs_rnk_exo_l68a_d246_paper_shadow_omission.yaml"
D246_MODE = D246 / "local_inputs/d246_paper_shadow_mode.mat"
D246_MOD = D246 / "local_inputs/d246_paper_shadow_omission_runtime.mod"
PLAN = ROOT / "docs/plans/bgs_d251_paper_shadow_recovery_profile_localizer_plan_2026_06_30.md"

SYNTH_YAML = LOCAL / "bgs_rnk_exo_l68a_d251_paper_shadow_copy.yaml"
SYNTH_MODE = LOCAL / "d251_paper_shadow_true_mode.mat"
RESULT_JSON = RUN / "d251_recovery_profile_localizer_result.json"
SAMPLE_TSV = RUN / "d251_sample_manifest.tsv"
SHOCK_TSV = RUN / "d251_realized_shock_draw_summary.tsv"
PROFILE_TSV = RUN / "d251_sig_profile_grid.tsv"
WINNER_TSV = RUN / "d251_profile_winners.tsv"
DYNA_TSV = RUN / "d251_dynare_winner_replay.tsv"
CLASS_TSV = RUN / "d251_profile_classification.tsv"
PHASE_RESULT = PKG / "d251_phase_result.md"
GAP_LEDGER = PKG / "d251_gap_ledger_update.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d251.md"
NODE_CARD = NODE_DIR / "d251_node_001_recovery_profile_localizer.md"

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
BASE_SEEDS = [24901, 24902]
ADDED_SEEDS = [25101, 25102, 25103, 25104]
SCALE = 0.15
PROFILE_PARAMS = ["sig_i", "sig_r"]
PROFILE_FRACS = [-0.40, -0.30, -0.25, -0.20, -0.15, -0.10, -0.075, -0.05, -0.03, 0.0, 0.03, 0.05, 0.075, 0.10]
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


def configure_d250(d250: Any) -> None:
    d250.LOCAL = LOCAL
    d250.RUN = RUN
    d250.LOGS = LOGS


def support_adjust(vec: np.ndarray, names: list[str], idx: int) -> None:
    name = names[idx]
    if name.startswith("sig"):
        vec[idx] = max(float(vec[idx]), 1e-8)
    if name.startswith("rho") or name in {"h", "i_p", "i_w", "zeta_p", "zeta_w"}:
        vec[idx] = min(max(float(vec[idx]), 0.011), 0.989)


def profile_vec(raw_base: np.ndarray, names: list[str], param: str, frac: float) -> np.ndarray:
    out = raw_base.copy()
    idx = names.index(param)
    out[idx] = float(raw_base[idx]) * (1.0 + frac)
    support_adjust(out, names, idx)
    return out


def scaled_truth_vector(raw_full: np.ndarray, names: list[str], scale: float, shock_sigmas: list[str]) -> np.ndarray:
    out = raw_full.copy()
    for name in shock_sigmas:
        if name in names:
            out[names.index(name)] = max(float(raw_full[names.index(name)]) * scale, 1e-8)
    return out


def evaluate(mod: Any, raw: np.ndarray) -> dict[str, Any]:
    try:
        lprior = float(mod.lprior(raw))
        llike = float(mod.llike(raw, mod.par_fix.copy(), True, False, mod.fdict["seed"]))
        lprob = float(mod.lprob(raw, linear=True, verbose=False, lprob_seed="set"))
        return {"lprior": lprior, "llike": llike, "lprob": lprob, "finite": bool(np.isfinite([lprior, llike, lprob]).all()), "error": ""}
    except Exception as exc:  # noqa: BLE001
        return {"lprior": math.nan, "llike": math.nan, "lprob": math.nan, "finite": False, "error": f"{type(exc).__name__}: {exc}"}


def setup_model_for_csv(d248: Any, csv_path: Path) -> tuple[Any, list[str], np.ndarray, Any]:
    mod, _loaded, prior_names, raw_mode, d139a = d248.setup_d246_model()
    raw = pd.read_csv(csv_path)
    data = raw.drop(columns=["date"])
    data.index = pd.PeriodIndex(raw["date"].astype(str), freq="Q").to_timestamp(how="start")
    data = data.iloc[1:].copy()
    loaded = mod.load_data(data, start=str(data.index[0].date()), end=str(data.index[-1].date()))
    if int(getattr(loaded, "shape", [0])[0]) != 186:
        raise RuntimeError(f"unexpected loaded rows for {csv_path}: {getattr(loaded, 'shape', None)}")
    mod.prep_estim(N=350, seed=0, verbose=False, linear=True)
    d248.set_fixed_R_from_dynare(mod, D246_MOD.read_text(encoding="utf-8"))
    return mod, prior_names, raw_mode, d139a


def write_csv_from_npz(npz_path: Path, csv_path: Path) -> None:
    arrays = np.load(npz_path, allow_pickle=True)
    obs = np.asarray(arrays["obs"], dtype=float)
    dynare_csv_obs = np.vstack([obs[0, :1, :], obs[0]])
    dates = pd.period_range("1973Q1", periods=obs.shape[1] + 1, freq="Q").astype(str)
    df = pd.DataFrame(dynare_csv_obs, columns=OBSERVABLES)
    df.insert(0, "date", dates)
    df.to_csv(csv_path, index=False)


def generate_added_sample(seed: int) -> dict[str, Any]:
    label = f"d251_seed{seed}_scale0p15"
    out_npz = LOCAL / f"{label}_probe_arrays.npz"
    out_json = LOCAL / f"{label}_probe_result.json"
    rc, seconds = run_logged(
        [sys.executable, str(D249_PROBE), str(seed), "186", str(SCALE), str(out_npz), str(out_json)],
        f"{label}_simulate_probe",
        360,
        ROOT,
    )
    probe = json.loads(out_json.read_text(encoding="utf-8")) if out_json.exists() else {"status": "NO_JSON", "finite": False, "flag_any": "UNKNOWN"}
    csv_path = LOCAL / f"{label}_synthetic.csv"
    if rc == 0 and probe.get("status") == "ACCEPT_FINITE_NONZERO" and out_npz.exists():
        write_csv_from_npz(out_npz, csv_path)
    return {"seed": seed, "source": "D251_ADDED", "scale": SCALE, "returncode": rc, "seconds": round(seconds, 3), "status": probe.get("status"), "finite": probe.get("finite"), "flag_any": probe.get("flag_any"), "npz_path": rel(out_npz), "csv_path": rel(csv_path) if csv_path.exists() else "none", "max_abs_resid": probe.get("max_abs_resid", math.nan), "max_abs_obs": probe.get("max_abs_obs", math.nan)}


def realized_shock_rows(seed: int, npz_path: Path, scale_truth: np.ndarray, names: list[str], d139a: Any) -> list[dict[str, Any]]:
    arrays = np.load(npz_path, allow_pickle=True)
    resid = np.asarray(arrays["resid"], dtype=float)
    mapping_json = str(np.asarray(arrays["mapping"], dtype=object).reshape(-1)[0])
    mapping_rows = json.loads(mapping_json)
    rows = []
    for idx, row in enumerate(mapping_rows):
        sig_name = row["sigma_parameter"]
        values = resid[0, :, idx]
        declared_scaled_sigma = float(scale_truth[names.index(sig_name)]) if sig_name in names else math.nan
        rows.append(
            {
                "seed": seed,
                "shock": row["shock"],
                "sigma_parameter": sig_name,
                "declared_scaled_sigma": declared_scaled_sigma,
                "realized_draw_std": float(np.std(values)),
                "realized_minus_declared_sigma": float(np.std(values) - declared_scaled_sigma),
                "realized_over_declared_sigma": float(np.std(values) / declared_scaled_sigma) if declared_scaled_sigma > 0 else math.nan,
            }
        )
    return rows


def write_markdown(result: dict[str, Any]) -> None:
    verdict = result.get("verdict", "UNKNOWN")
    explanation = result.get("verdict_explanation", "")
    PHASE_RESULT.write_text(
        "# D251 Recovery Profile Localizer Phase Result\n\n"
        "Date: 2026-06-30\n\n"
        f"Verdict: `{verdict}`\n\n"
        f"{explanation}\n\n"
        "D251 is a bounded profile localizer, not posterior/MCMC, final BGS, exact OBC, effect-size validation, independent regeneration, paper-error evidence, or committee readiness.\n",
        encoding="utf-8",
    )
    GAP_LEDGER.write_text(
        "# D251 Gap Ledger Update\n\n"
        f"Verdict: `{verdict}`.\n\n"
        f"Next frontier: `{result.get('next_frontier', 'UNKNOWN')}`.\n",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text("# Senior-PI Readout D251\n\n" f"Verdict: `{verdict}`.\n\n{explanation}\n", encoding="utf-8")
    NODE_CARD.write_text(
        "# D251 Node 001: Recovery Profile Localizer\n\n"
        "Hypothesis: D250 lower-shock-sigma winners are classifiable as finite-sample variance pressure, prior geometry, or model-surface evidence.\n\n"
        f"Verdict: `{verdict}`.\n\nEvidence: `{rel(RESULT_JSON)}`.\n",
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
        "phase": "D251",
        "objective": "localize D250 lower shock-sigma recovery profile",
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "base_seeds": BASE_SEEDS,
        "added_seeds": ADDED_SEEDS,
        "scale": SCALE,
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
    sample_rows: list[dict[str, Any]] = []
    shock_rows: list[dict[str, Any]] = []
    profile_rows: list[dict[str, Any]] = []
    winner_rows: list[dict[str, Any]] = []
    dynare_rows: list[dict[str, Any]] = []
    class_rows: list[dict[str, Any]] = []
    try:
        required = [PLAN, D248_SCRIPT, D249_PROBE, D249_RESULT, D249_SUMMARY, D250_SCRIPT, D250_RESULT, D250_PROFILE, D246_YAML, D246_MODE, D246_MOD]
        missing = [rel(path) for path in required if not path.exists()]
        if missing:
            result.update({"verdict": "D251_BLOCKED_MISSING_REQUIRED_INPUTS", "missing": missing, "verdict_explanation": "Required inputs are missing.", "next_frontier": "restore D251 inputs"})
            return 1
        d250_result = json.loads(D250_RESULT.read_text(encoding="utf-8"))
        if d250_result.get("verdict") != "D250_SCALE_CONSISTENT_RECOVERY_GAP_PERSISTS" or not d250_result.get("parity_pass"):
            result.update({"verdict": "D251_BLOCKED_MISSING_REQUIRED_INPUTS", "d250_verdict": d250_result.get("verdict"), "verdict_explanation": "D250 repaired recovery-gap result is not available.", "next_frontier": "repair D250 first"})
            return 1

        d248 = load_module(D248_SCRIPT, "d251_d248")
        d250 = load_module(D250_SCRIPT, "d251_d250")
        configure_d248(d248)
        configure_d250(d250)
        shutil.copy2(D246_YAML, SYNTH_YAML)
        shutil.copy2(D246_MODE, SYNTH_MODE)
        _tmp_mod, _tmp_loaded, _tmp_names, _tmp_raw, d139a = d248.setup_d246_model()
        try:
            if hasattr(_tmp_mod, "pool"):
                _tmp_mod.pool.close()
        except Exception:
            pass
        shock_sigmas = sorted(set(d139a.SHOCK_NAME_MAP.values()))
        mod_source = D246_MOD.read_text(encoding="utf-8")

        for row in read_tsv(D249_SUMMARY):
            seed = int(row["seed"])
            if seed not in BASE_SEEDS or row.get("status") != "EVALUATED":
                continue
            label = "d249s1" if seed == 24901 else "d249s2"
            csv_path = D249 / "local_inputs" / f"{label}_synthetic.csv"
            npz_path = D249 / "local_inputs" / f"d249_seed{seed}_scale0p15_probe_arrays.npz"
            sample_rows.append({"seed": seed, "source": "D249_BASE", "scale": SCALE, "returncode": 0, "seconds": "existing", "status": "ACCEPT_FINITE_NONZERO", "finite": True, "flag_any": False, "npz_path": rel(npz_path), "csv_path": rel(csv_path), "max_abs_resid": "existing", "max_abs_obs": "existing"})
        for seed in ADDED_SEEDS:
            sample_rows.append(generate_added_sample(seed))
        accepted = [row for row in sample_rows if row["status"] == "ACCEPT_FINITE_NONZERO" and row["csv_path"] != "none"]
        if len(accepted) < 4:
            result.update({"verdict": "D251_BLOCKED_SAMPLE_GENERATION", "accepted_count": len(accepted), "verdict_explanation": "Too few accepted same-scale synthetic samples for localization.", "next_frontier": "repair sample generation or lower scale"})
            return 1

        selected_dynare_points: list[dict[str, Any]] = []
        for sample in accepted:
            seed = int(sample["seed"])
            csv_path = ROOT / sample["csv_path"]
            npz_path = ROOT / sample["npz_path"]
            mod, names, raw_full, _d139a = setup_model_for_csv(d248, csv_path)
            raw_scale = scaled_truth_vector(raw_full, names, SCALE, shock_sigmas)
            ev_scale = evaluate(mod, raw_scale)
            if not ev_scale["finite"]:
                raise RuntimeError(f"nonfinite scale truth for seed {seed}: {ev_scale.get('error', '')}")
            if npz_path.exists():
                shock_rows.extend(realized_shock_rows(seed, npz_path, raw_scale, names, d139a))
            finite_profiles: list[dict[str, Any]] = []
            for param in PROFILE_PARAMS:
                if param not in names:
                    continue
                for frac in PROFILE_FRACS:
                    raw = profile_vec(raw_scale, names, param, frac)
                    ev = evaluate(mod, raw)
                    row = {
                        "seed": seed,
                        "source": sample["source"],
                        "param": param,
                        "frac": frac,
                        "value": raw[names.index(param)],
                        "scale_truth_lprior": ev_scale["lprior"],
                        "scale_truth_llike": ev_scale["llike"],
                        "scale_truth_lprob": ev_scale["lprob"],
                        "lprior": ev["lprior"],
                        "llike": ev["llike"],
                        "lprob": ev["lprob"],
                        "delta_lprior": ev["lprior"] - ev_scale["lprior"],
                        "delta_llike": ev["llike"] - ev_scale["llike"],
                        "delta_lprob": ev["lprob"] - ev_scale["lprob"],
                        "finite": ev["finite"],
                        "error": ev.get("error", ""),
                    }
                    profile_rows.append(row)
                    if row["finite"]:
                        finite_profiles.append(row)
            best = max(finite_profiles, key=lambda row: float(row["lprob"]))
            winner_rows.append(
                {
                    "seed": seed,
                    "source": sample["source"],
                    "best_param": best["param"],
                    "best_frac": best["frac"],
                    "best_delta_lprior": best["delta_lprior"],
                    "best_delta_llike": best["delta_llike"],
                    "best_delta_lprob": best["delta_lprob"],
                    "best_delta_lprob_per_obs": best["delta_lprob"] / 186.0,
                    "scale_truth_lprob": best["scale_truth_lprob"],
                    "best_lprob": best["lprob"],
                }
            )
            selected_dynare_points.append({"seed": seed, "source": sample["source"], "point": f"profile_best_{best['param']}_{best['frac']}", "raw": profile_vec(raw_scale, names, str(best["param"]), float(best["frac"])), "ev": {"llike": best["llike"]}, "names": names, "csv_path": csv_path})
            try:
                if hasattr(mod, "pool"):
                    mod.pool.close()
            except Exception:
                pass

        # Replay all base winners and at most two added winners, enough to verify
        # the profile object after the D250 prior-probe repair.
        replay_items = selected_dynare_points[:4]
        for item in replay_items:
            seed = int(item["seed"])
            label = f"d251s{seed}_{len(dynare_rows) + 1}"
            local_csv = LOCAL / f"{label}_synthetic.csv"
            shutil.copy2(item["csv_path"], local_csv)
            mode_path = LOCAL / f"{label}_mode.mat"
            d139a.write_dynare_mode(mode_path, item["raw"], item["names"], SYNTH_MODE)
            mod_path = LOCAL / f"{label}.mod"
            mod_path.write_text(d248.patch_dynare_mod(mod_source, data_stem=local_csv.stem, mode_stem=mode_path.stem, nobs=186), encoding="utf-8")
            drow = d250.run_dynare_selected(label, mod_path, mode_path, float(item["ev"]["llike"]))
            drow.update({"seed": seed, "source": item["source"], "point": item["point"], "synthetic_csv": rel(local_csv), "mode_path": rel(mode_path), "mod_path": rel(mod_path)})
            dynare_rows.append(drow)

        write_tsv(SAMPLE_TSV, sample_rows, ["seed", "source", "scale", "returncode", "seconds", "status", "finite", "flag_any", "npz_path", "csv_path", "max_abs_resid", "max_abs_obs"])
        write_tsv(SHOCK_TSV, shock_rows, ["seed", "shock", "sigma_parameter", "declared_scaled_sigma", "realized_draw_std", "realized_minus_declared_sigma", "realized_over_declared_sigma"])
        write_tsv(PROFILE_TSV, profile_rows, ["seed", "source", "param", "frac", "value", "scale_truth_lprior", "scale_truth_llike", "scale_truth_lprob", "lprior", "llike", "lprob", "delta_lprior", "delta_llike", "delta_lprob", "finite", "error"])
        write_tsv(WINNER_TSV, winner_rows, ["seed", "source", "best_param", "best_frac", "best_delta_lprior", "best_delta_llike", "best_delta_lprob", "best_delta_lprob_per_obs", "scale_truth_lprob", "best_lprob"])
        write_tsv(DYNA_TSV, dynare_rows, ["seed", "source", "point", "label", "parser_returncode", "parser_seconds", "dynare_returncode", "dynare_seconds", "dynare_initial_log_posterior_or_likelihood", "prior_definition_exists", "dynare_prior_returncode", "dynare_prior_seconds", "dynare_prior_dim", "dynare_prior_logdensity", "dynare_prior_info", "dynare_prior_status", "dynare_implied_likelihood", "pydsge_llike", "pydsge_minus_dynare_likelihood", "abs_likelihood_residual", "synthetic_csv", "mode_path", "mod_path", "stdout_log", "stderr_log"])

        residuals = [float(row["abs_likelihood_residual"]) for row in dynare_rows if math.isfinite(float(row["abs_likelihood_residual"]))]
        worst_residual = max(residuals) if residuals else math.inf
        parity_pass = worst_residual < PARITY_TOL
        best_positive = [row for row in winner_rows if float(row["best_delta_lprob"]) > 0.5]
        lower_sig_winners = [row for row in best_positive if float(row["best_frac"]) < 0 and row["best_param"] in PROFILE_PARAMS]
        likelihood_driven = [row for row in best_positive if abs(float(row["best_delta_llike"])) > abs(float(row["best_delta_lprior"])) and float(row["best_delta_llike"]) > 0]
        frac_positive = len(best_positive) / len(winner_rows) if winner_rows else 0.0
        frac_lower_sig = len(lower_sig_winners) / len(best_positive) if best_positive else 0.0
        frac_like = len(likelihood_driven) / len(best_positive) if best_positive else 0.0
        mean_gain = float(np.mean([float(row["best_delta_lprob"]) for row in best_positive])) if best_positive else 0.0
        class_rows.append({"accepted_count": len(accepted), "positive_winner_count": len(best_positive), "positive_winner_fraction": frac_positive, "lower_sig_fraction_among_positive": frac_lower_sig, "likelihood_driven_fraction_among_positive": frac_like, "mean_positive_delta_lprob": mean_gain, "parity_pass": parity_pass, "worst_abs_likelihood_residual": worst_residual})
        write_tsv(CLASS_TSV, class_rows, ["accepted_count", "positive_winner_count", "positive_winner_fraction", "lower_sig_fraction_among_positive", "likelihood_driven_fraction_among_positive", "mean_positive_delta_lprob", "parity_pass", "worst_abs_likelihood_residual"])

        if not parity_pass:
            verdict = "D251_BLOCKED_SELECTED_POINT_PARITY"
            explanation = f"Selected winner Dynare replay exceeded tolerance; worst residual {worst_residual:.6g}."
            next_frontier = "repair D251 selected-point parity before classifying recovery"
            exit_code = 1
        elif frac_positive >= 0.75 and frac_lower_sig >= 0.75 and frac_like >= 0.75:
            verdict = "D251_RECOVERY_PROFILE_LOCALIZED_AS_FINITE_SAMPLE_VARIANCE_PRESSURE"
            explanation = (
                f"Across {len(winner_rows)} accepted samples, {len(best_positive)} have material positive profile winners; "
                f"{frac_lower_sig:.0%} of those are lower `sig_i`/`sig_r` moves and {frac_like:.0%} are likelihood-driven. "
                f"Selected Dynare replay passes with worst residual {worst_residual:.3g}. This localizes D250 as finite-sample shock-variance pressure, not a pydsge-Dynare likelihood mismatch."
            )
            next_frontier = "design longer/more-seed synthetic recovery or posterior-equivalent validation standard"
            exit_code = 0
        elif frac_positive >= 0.75 and frac_like < 0.5:
            verdict = "D251_RECOVERY_PROFILE_LOCALIZED_AS_PRIOR_GEOMETRY"
            explanation = "Material profile winners are mostly prior/log-transform driven rather than likelihood-driven."
            next_frontier = "audit prior geometry before posterior/MCMC"
            exit_code = 0
        elif frac_positive >= 0.75:
            verdict = "D251_RECOVERY_PROFILE_LOCALIZED_AS_MODEL_SURFACE_BLOCKER"
            explanation = "Material profile winners persist but are not cleanly lower-shock finite-sample pressure."
            next_frontier = "inspect model/measurement surface around winner parameters"
            exit_code = 0
        else:
            verdict = "D251_RECOVERY_PROFILE_INCONCLUSIVE_NEEDS_LONGER_OR_MORE_SEEDS"
            explanation = "The added same-scale sample panel is too mixed to classify the recovery profile."
            next_frontier = "extend sample length or seeds under same D246 fixed-R contract"
            exit_code = 0

        result.update(
            {
                "verdict": verdict,
                "verdict_explanation": explanation,
                "accepted_count": len(accepted),
                "positive_winner_count": len(best_positive),
                "positive_winner_fraction": frac_positive,
                "lower_sig_fraction_among_positive": frac_lower_sig,
                "likelihood_driven_fraction_among_positive": frac_like,
                "mean_positive_delta_lprob": mean_gain,
                "parity_pass": parity_pass,
                "worst_abs_likelihood_residual": worst_residual,
                "winner_rows": winner_rows,
                "next_frontier": next_frontier,
                "artifacts": {
                    "sample_manifest": rel(SAMPLE_TSV),
                    "realized_shock_draw_summary": rel(SHOCK_TSV),
                    "profile_grid": rel(PROFILE_TSV),
                    "profile_winners": rel(WINNER_TSV),
                    "dynare_winner_replay": rel(DYNA_TSV),
                    "classification": rel(CLASS_TSV),
                    "phase_result": rel(PHASE_RESULT),
                    "gap_ledger": rel(GAP_LEDGER),
                    "senior_pi_readout": rel(SENIOR_READOUT),
                    "node_card": rel(NODE_CARD),
                },
                "hashes": {
                    "d249_result_sha256": sha256(D249_RESULT),
                    "d250_result_sha256": sha256(D250_RESULT),
                    "d246_mod_sha256": sha256(D246_MOD),
                },
            }
        )
        return exit_code
    except Exception as exc:  # noqa: BLE001
        result.update({"verdict": "D251_BLOCKED_MISSING_REQUIRED_INPUTS", "error_type": type(exc).__name__, "error": str(exc), "traceback_tail": traceback.format_exc().splitlines()[-40:], "verdict_explanation": "D251 blocked before completing localization.", "next_frontier": "repair D251 setup/runtime"})
        return 1
    finally:
        result["elapsed_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        write_markdown(result)
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))


if __name__ == "__main__":
    raise SystemExit(main())
