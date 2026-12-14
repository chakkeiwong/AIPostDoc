#!/usr/bin/env python3
"""D178 longer synthetic recovery geometry after D177."""

from __future__ import annotations

import csv
import hashlib
import importlib.util
import json
import math
import os
import platform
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
D177 = BASE / "bgs_d177_synthetic_known_truth_recovery_preflight_2026_06_29"

D139A_SCRIPT = D139A / "run/d139a_same_surface_replication_gate.py"
D170_MODE = D170 / "local_inputs/d170_b16_synthetic_true_mode.mat"
D170_MOD = D170 / "local_inputs/d170_b16_synthetic_dynare_replay.mod"
D177_RESULT = D177 / "run/d177_synthetic_known_truth_recovery_preflight_result.json"
D178_PROBE = RUN / "d178_simulate_probe.py"

RESULT_JSON = RUN / "d178_longer_synthetic_recovery_geometry_result.json"
GEN_TSV = RUN / "d178_generation_attempts.tsv"
TRUE_TSV = RUN / "d178_true_vector_reproduction.tsv"
PROFILE_TSV = RUN / "d178_profile_grid.tsv"
SEARCH_TSV = RUN / "d178_local_search_summary.tsv"
CLASS_TSV = RUN / "d178_recovery_comparison.tsv"
PHASE_RESULT = PKG / "d178_phase_result.md"
READOUT = PKG / "senior_pi_readout_d178.md"
GAP_LEDGER = PKG / "d178_gap_ledger_update.md"
NODE_CARD = PKG / "node_cards/d178_node_001_longer_synthetic_recovery_geometry.md"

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
SEED_LENGTHS = [(17801, 372), (17802, 372), (17803, 744)]
SCALE_LADDER = [0.10, 0.05, 0.02]
PROFILE_PARAMS = ["sig_z", "sig_i", "sig_r", "rho", "phi_pi", "mean_Pi", "trend"]
PROFILE_FRACS = [-0.05, -0.02, -0.01, 0.0, 0.01, 0.02, 0.05]
SEARCH_STEPS = [0.02, 0.01]
MAX_COORD_PASSES = 2
D177_BEST_MINUS_TRUE_LPROB_MEAN = 36.484791331936394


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
    import re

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


def evaluate(mod: Any, raw: np.ndarray) -> dict[str, Any]:
    try:
        lprior = float(mod.lprior(raw))
        llike = float(mod.llike(raw, mod.par_fix.copy(), True, False, mod.fdict["seed"]))
        lprob = float(mod.lprob(raw, linear=True, verbose=False, lprob_seed="set"))
        return {"lprior": lprior, "llike": llike, "lprob": lprob, "finite": bool(np.isfinite([lprior, llike, lprob]).all()), "error": ""}
    except Exception as exc:  # noqa: BLE001
        return {"lprior": math.nan, "llike": math.nan, "lprob": math.nan, "finite": False, "error": f"{type(exc).__name__}: {exc}"}


def accepted_longer_sample(seed: int, nobs: int) -> tuple[Path | None, list[dict[str, Any]]]:
    rows: list[dict[str, Any]] = []
    for scale in SCALE_LADDER:
        label = f"d178_seed{seed}_n{nobs}_scale{scale:g}".replace(".", "p")
        out_npz = LOCAL / f"{label}_arrays.npz"
        out_json = LOCAL / f"{label}_result.json"
        rc, seconds = run_logged([sys.executable, str(D178_PROBE), str(seed), str(nobs), str(scale), str(out_npz), str(out_json)], f"{label}_probe", 480, ROOT)
        probe = json.loads(out_json.read_text(encoding="utf-8")) if out_json.exists() else {"status": "REJECT_NO_JSON", "finite": False, "flag_any": "UNKNOWN", "error": f"returncode={rc}"}
        row = {
            "seed": seed,
            "nobs": nobs,
            "scale": scale,
            "status": probe.get("status", "UNKNOWN"),
            "finite": probe.get("finite", False),
            "flag_any": probe.get("flag_any", "UNKNOWN"),
            "max_abs_resid": probe.get("max_abs_resid", math.nan),
            "max_abs_obs": probe.get("max_abs_obs", math.nan),
            "error_type": probe.get("error_type", ""),
            "error": probe.get("error", ""),
            "returncode": rc,
            "seconds": round(seconds, 3),
            "npz_path": rel(out_npz),
            "json_path": rel(out_json),
        }
        rows.append(row)
        if rc == 0 and probe.get("status") == "ACCEPT_FINITE_NONZERO" and out_npz.exists():
            return out_npz, rows
    return None, rows


def dataframe_from_npz(npz_path: Path) -> pd.DataFrame:
    arrays = np.load(npz_path)
    obs = np.asarray(arrays["obs"])[0]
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


def coordinate_search(mod: Any, names: list[str], raw_true: np.ndarray, seed: int, nobs: int, true_eval: dict[str, Any]) -> dict[str, Any]:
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
    return {
        "seed": seed,
        "nobs": nobs,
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
        "best_minus_true_lprob": current_eval["lprob"] - true_eval["lprob"],
        "displacement_json": json.dumps(displacement, sort_keys=True),
    }


def write_text_artifacts(result: dict[str, Any]) -> None:
    verdict = result.get("verdict", "UNKNOWN")
    classification = result.get("recovery_geometry_classification", "UNKNOWN")
    explanation = result.get("classification_explanation", "")
    PHASE_RESULT.write_text(
        "# D178 Longer Synthetic Recovery Geometry Phase Result\n\n"
        f"Date: 2026-06-29\n\nVerdict: `{verdict}`\n\nClassification: `{classification}`\n\n{explanation}\n\n"
        "D178 is a bounded local-geometry diagnostic. It is not posterior MCMC or publication-grade recovery.\n",
        encoding="utf-8",
    )
    READOUT.write_text(
        "# Senior PI Readout D178\n\n"
        f"D178 classification: `{classification}`.\n\n{explanation}\n\n"
        "The synthetic blocker remains open unless a later full recovery/posterior protocol passes.\n",
        encoding="utf-8",
    )
    GAP_LEDGER.write_text(
        "# D178 Gap Ledger Update\n\n"
        f"Classification: `{classification}`.\n\n"
        "D178 updates the synthetic blocker by comparing longer-sample local recovery geometry to D177.\n",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "# D178 Node 001: Longer Synthetic Recovery Geometry\n\n"
        "Hypothesis: longer synthetic samples reduce the local posterior improvement available away from the generating vector.\n\n"
        f"Classification: `{classification}`.\n\nEvidence: `{rel(RESULT_JSON)}`.\n",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    RUN.mkdir(parents=True, exist_ok=True)
    LOCAL.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D178",
        "objective": "longer synthetic recovery geometry after D177",
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "nonclaims": ["no_publication_grade_synthetic_recovery", "no_posterior_mcmc", "no_committee_submission_readiness", "no_final_bgs_truth", "no_source_yaml_data_model_edit"],
    }
    gen_rows: list[dict[str, Any]] = []
    true_rows: list[dict[str, Any]] = []
    profile_rows: list[dict[str, Any]] = []
    search_rows: list[dict[str, Any]] = []
    class_rows: list[dict[str, Any]] = []
    try:
        if not D177_RESULT.exists():
            raise RuntimeError(f"missing D177 result: {D177_RESULT}")
        d177 = json.loads(D177_RESULT.read_text(encoding="utf-8"))
        if d177.get("recovery_classification") != "finite_sample_or_weak_identification_recovery_not_expected_yet":
            raise RuntimeError(f"D177 classification not expected for D178: {d177.get('recovery_classification')}")
        d139a = load_module(D139A_SCRIPT, "d178_d139a_bridge")

        accepted: list[tuple[int, int, Path]] = []
        for seed, nobs in SEED_LENGTHS:
            npz_path, rows = accepted_longer_sample(seed, nobs)
            gen_rows.extend(rows)
            if npz_path is not None:
                accepted.append((seed, nobs, npz_path))
        write_tsv(GEN_TSV, gen_rows, ["seed", "nobs", "scale", "status", "finite", "flag_any", "max_abs_resid", "max_abs_obs", "error_type", "error", "returncode", "seconds", "npz_path", "json_path"])
        if not accepted:
            classification = "runtime_generation_blocker"
            explanation = "No longer synthetic sample passed finite/no-flag generation."
        else:
            for seed, nobs, npz_path in accepted:
                mod, loaded, prior_names, raw_true = setup_model_for_sample(d139a, npz_path)
                true_eval = evaluate(mod, raw_true)
                true_rows.append(
                    {
                        "seed": seed,
                        "nobs": nobs,
                        "npz_path": rel(npz_path),
                        "loaded_rows": int(getattr(loaded, "shape", [0])[0]),
                        "true_lprior": true_eval["lprior"],
                        "true_llike": true_eval["llike"],
                        "true_lprob": true_eval["lprob"],
                        "true_finite": true_eval["finite"],
                    }
                )
                profile_rows.append(
                    {
                        "seed": seed,
                        "nobs": nobs,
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
                search_rows.append(coordinate_search(mod, prior_names, raw_true, seed, nobs, true_eval))
            if any(not row["true_finite"] for row in true_rows):
                classification = "fixed_R_evaluation_blocker"
                explanation = "Generated longer samples exist, but at least one fixed-R true-vector evaluation is nonfinite."
            else:
                gaps = [float(row["best_minus_true_lprob"]) for row in search_rows]
                mean_gap = float(np.mean(gaps)) if gaps else math.nan
                ratio = mean_gap / D177_BEST_MINUS_TRUE_LPROB_MEAN if math.isfinite(mean_gap) else math.nan
                if math.isfinite(ratio) and ratio < 0.5:
                    classification = "longer_sample_recovery_geometry_improves"
                    explanation = f"Mean best-minus-true local posterior gap fell to {mean_gap:.6g}, ratio {ratio:.3g} versus D177."
                else:
                    classification = "longer_sample_recovery_still_not_local"
                    explanation = f"Mean best-minus-true local posterior gap is {mean_gap:.6g}, ratio {ratio:.3g} versus D177; longer samples did not make the true vector locally dominant."

        write_tsv(TRUE_TSV, true_rows, ["seed", "nobs", "npz_path", "loaded_rows", "true_lprior", "true_llike", "true_lprob", "true_finite"])
        write_tsv(PROFILE_TSV, profile_rows, ["seed", "nobs", "param", "frac", "lprior", "llike", "lprob", "delta_lprob_from_true", "finite", "error"])
        write_tsv(SEARCH_TSV, search_rows, ["seed", "nobs", "evaluations", "accepted_move_count", "true_lprior", "true_llike", "true_lprob", "best_lprior", "best_llike", "best_lprob", "best_minus_true_lprior", "best_minus_true_llike", "best_minus_true_lprob", "displacement_json"])
        class_rows.append(
            {
                "classification": classification,
                "explanation": explanation,
                "accepted_sample_count": len(accepted),
                "committee_blocker_status": "open",
                "next_frontier": "full synthetic recovery/posterior protocol only if justified by D178; otherwise candidate/identification repair",
            }
        )
        write_tsv(CLASS_TSV, class_rows, ["classification", "explanation", "accepted_sample_count", "committee_blocker_status", "next_frontier"])
        result.update(
            {
                "verdict": "D178_LONGER_SYNTHETIC_RECOVERY_GEOMETRY_CLASSIFIED",
                "recovery_geometry_classification": classification,
                "classification_explanation": explanation,
                "accepted_samples": [{"seed": seed, "nobs": nobs, "npz_path": rel(path)} for seed, nobs, path in accepted],
                "search_rows": search_rows,
                "artifacts": {
                    "generation_attempts": rel(GEN_TSV),
                    "true_vector_reproduction": rel(TRUE_TSV),
                    "profile_grid": rel(PROFILE_TSV),
                    "local_search_summary": rel(SEARCH_TSV),
                    "recovery_comparison": rel(CLASS_TSV),
                    "phase_result": rel(PHASE_RESULT),
                    "senior_pi_readout": rel(READOUT),
                    "gap_ledger": rel(GAP_LEDGER),
                    "node_card": rel(NODE_CARD),
                },
                "hashes": {"d177_result_sha256": sha256(D177_RESULT), "d170_mode_sha256": sha256(D170_MODE), "d170_mod_sha256": sha256(D170_MOD)},
            }
        )
        return 0
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D178_LONGER_SYNTHETIC_RECOVERY_GEOMETRY_BLOCKED_WITH_EXCEPTION"
        result["recovery_geometry_classification"] = "runtime_or_protocol_blocker"
        result["error_type"] = type(exc).__name__
        result["error"] = str(exc)
        return 1
    finally:
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        write_text_artifacts(result)
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))


if __name__ == "__main__":
    raise SystemExit(main())
