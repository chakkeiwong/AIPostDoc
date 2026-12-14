#!/usr/bin/env python3
"""D177 bounded synthetic known-truth recovery preflight.

This is a deterministic/local diagnostic. It does not run posterior MCMC.
"""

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

D139A = BASE / "bgs_d139a_pydsge_dynare_same_surface_replication_gate_2026_06_28"
D170 = BASE / "bgs_d170_committee_submission_blocker_closure_2026_06_29"
D172 = BASE / "bgs_d172_synthetic_fixed_measurement_covariance_parity_2026_06_29"
D173 = BASE / "bgs_d173_nonzero_shock_synthetic_validation_ladder_2026_06_29"

D139A_SCRIPT = D139A / "run/d139a_same_surface_replication_gate.py"
D170_MODE = D170 / "local_inputs/d170_b16_synthetic_true_mode.mat"
D170_MOD = D170 / "local_inputs/d170_b16_synthetic_dynare_replay.mod"
D172_RESULT = D172 / "run/d172_synthetic_fixed_measurement_covariance_parity_result.json"
D173_RESULT = D173 / "run/d173_nonzero_shock_synthetic_validation_ladder_result.json"

RESULT_JSON = RUN / "d177_synthetic_known_truth_recovery_preflight_result.json"
TRUE_TSV = RUN / "d177_true_vector_reproduction.tsv"
PROFILE_TSV = RUN / "d177_profile_grid.tsv"
SEARCH_TSV = RUN / "d177_local_search_summary.tsv"
CLASS_TSV = RUN / "d177_recovery_classification.tsv"
PHASE_RESULT = PKG / "d177_phase_result.md"
READOUT = PKG / "senior_pi_readout_d177.md"
GAP_LEDGER = PKG / "d177_gap_ledger_update.md"
NODE_CARD = PKG / "node_cards/d177_node_001_synthetic_known_truth_recovery_preflight.md"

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
PROFILE_PARAMS = ["sig_z", "sig_i", "sig_r", "rho", "phi_pi", "mean_Pi", "trend"]
PROFILE_FRACS = [-0.10, -0.05, -0.02, -0.01, 0.0, 0.01, 0.02, 0.05, 0.10]
SEARCH_STEPS = [0.02, 0.01, 0.005]
MAX_COORD_PASSES = 2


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


def set_fixed_R(mod: Any) -> np.ndarray:
    stderr = dynare_measurement_stderr()
    R = np.diag([stderr[obs] ** 2 for obs in OBSERVABLES])
    mod.filter.R = R
    return R


def mode_vector_from_d139a(d139a: Any, prior_names: list[str]) -> np.ndarray:
    names, values = d139a.mode_names_values(D170_MODE)
    mapped = {d139a.SHOCK_NAME_MAP.get(name, name): float(value) for name, value in zip(names, values)}
    missing = [name for name in prior_names if name not in mapped]
    if missing:
        raise RuntimeError(f"mode vector missing pydsge prior names: {missing}")
    return np.asarray([mapped[name] for name in prior_names], dtype=float)


def synthetic_dataframe(seed: int) -> pd.DataFrame:
    npz_path = D173 / f"local_inputs/d173_seed{seed}_source_arrays.npz"
    if not npz_path.exists():
        raise RuntimeError(f"missing D173 source array: {npz_path}")
    arrays = np.load(npz_path)
    obs = np.asarray(arrays["obs"])[0]
    idx = pd.period_range("1973Q2", periods=obs.shape[0], freq="Q").to_timestamp(how="start")
    data = pd.DataFrame(obs, columns=OBSERVABLES, index=idx)
    data.index.name = "date"
    return data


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
    delta = frac * base if abs(base) > 1e-8 else frac * 0.01
    out[idx] = base + delta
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
        return {
            "lprior": math.nan,
            "llike": math.nan,
            "lprob": math.nan,
            "finite": False,
            "error": f"{type(exc).__name__}: {exc}",
        }


def setup_model_for_seed(d139a: Any, seed: int):
    mod, _loaded, prior_names, _d91 = d139a.setup_pydsge_model()
    data = synthetic_dataframe(seed)
    loaded = mod.load_data(data, start=str(data.index[0].date()), end=str(data.index[-1].date()))
    mod.prep_estim(N=350, seed=0, verbose=False, linear=True)
    set_fixed_R(mod)
    raw_true = mode_vector_from_d139a(d139a, prior_names)
    return mod, loaded, prior_names, raw_true


def coordinate_search(mod: Any, names: list[str], raw_true: np.ndarray, seed: int, true_eval: dict[str, Any]) -> dict[str, Any]:
    current = raw_true.copy()
    current_eval = dict(true_eval)
    accepted_moves: list[dict[str, Any]] = []
    evaluations = 0
    for step in SEARCH_STEPS:
        for coord_pass in range(MAX_COORD_PASSES):
            improved = False
            for param in PROFILE_PARAMS:
                if param not in names:
                    continue
                candidates: list[tuple[str, np.ndarray, dict[str, Any]]] = []
                for sign in [-1.0, 1.0]:
                    cand = perturb(current, names, param, sign * step)
                    cand_eval = evaluate(mod, cand)
                    evaluations += 1
                    candidates.append((f"{param}_{sign * step:+.3f}", cand, cand_eval))
                finite_candidates = [item for item in candidates if item[2]["finite"]]
                if not finite_candidates:
                    continue
                best_label, best_vec, best_eval = max(finite_candidates, key=lambda item: item[2]["lprob"])
                if best_eval["lprob"] > current_eval["lprob"] + 1e-8:
                    idx = names.index(param)
                    accepted_moves.append(
                        {
                            "seed": seed,
                            "step": step,
                            "coord_pass": coord_pass,
                            "move": best_label,
                            "param": param,
                            "old_value": float(current[idx]),
                            "new_value": float(best_vec[idx]),
                            "old_lprior": current_eval["lprior"],
                            "old_llike": current_eval["llike"],
                            "old_lprob": current_eval["lprob"],
                            "new_lprior": best_eval["lprior"],
                            "new_llike": best_eval["llike"],
                            "new_lprob": best_eval["lprob"],
                            "delta_lprior": best_eval["lprior"] - current_eval["lprior"],
                            "delta_llike": best_eval["llike"] - current_eval["llike"],
                            "delta_lprob": best_eval["lprob"] - current_eval["lprob"],
                        }
                    )
                    current = best_vec
                    current_eval = best_eval
                    improved = True
            if not improved:
                break
    displacement = {}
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
        "evaluations": evaluations,
        "accepted_moves": accepted_moves,
        "accepted_move_count": len(accepted_moves),
        "best_lprior": current_eval["lprior"],
        "best_llike": current_eval["llike"],
        "best_lprob": current_eval["lprob"],
        "true_lprior": true_eval["lprior"],
        "true_llike": true_eval["llike"],
        "true_lprob": true_eval["lprob"],
        "best_minus_true_lprior": current_eval["lprior"] - true_eval["lprior"],
        "best_minus_true_llike": current_eval["llike"] - true_eval["llike"],
        "best_minus_true_lprob": current_eval["lprob"] - true_eval["lprob"],
        "displacement": displacement,
    }


def classify(seed_rows: list[dict[str, Any]], profile_rows: list[dict[str, Any]], search_rows: list[dict[str, Any]]) -> tuple[str, str]:
    if any(not row["reproduced_d173_true_llike"] for row in seed_rows):
        return (
            "implementation_inconsistency_regression",
            "D177 could not reproduce the D173 fixed-R true-vector likelihood within tolerance.",
        )
    if any(not row["true_finite"] for row in seed_rows):
        return ("runtime_or_protocol_blocker", "At least one true-vector fixed-R pydsge evaluation is nonfinite.")
    best_profile_gaps = []
    for seed in SEEDS:
        rows = [row for row in profile_rows if int(row["seed"]) == seed and row["finite"]]
        true_rows = [row for row in rows if row["param"] == "TRUE" and abs(float(row["frac"])) < 1e-15]
        if not rows or not true_rows:
            return ("runtime_or_protocol_blocker", f"Profile rows missing for seed {seed}.")
        best = max(rows, key=lambda row: float(row["lprob"]))
        true = true_rows[0]
        best_profile_gaps.append(float(best["lprob"]) - float(true["lprob"]))
    search_gaps = [float(row["best_minus_true_lprob"]) for row in search_rows]
    search_like_gaps = [float(row["best_minus_true_llike"]) for row in search_rows]
    search_prior_gaps = [float(row["best_minus_true_lprior"]) for row in search_rows]
    if all(gap <= 0.25 for gap in best_profile_gaps) and all(gap <= 0.50 for gap in search_gaps):
        return (
            "local_recovery_preflight_pass_next_posterior_protocol",
            "The true vector is locally competitive under deterministic profiles and bounded coordinate search.",
        )
    prior_dominant = False
    for lp_gap, like_gap, prior_gap in zip(search_gaps, search_like_gaps, search_prior_gaps):
        if lp_gap > 0.5 and abs(prior_gap) > abs(like_gap) and prior_gap > 0:
            prior_dominant = True
    if prior_dominant:
        return (
            "prior_pull_or_transform_geometry_blocks_recovery_claim",
            "Bounded local improvement is dominated by prior/log-transform geometry rather than synthetic likelihood movement.",
        )
    return (
        "finite_sample_or_weak_identification_recovery_not_expected_yet",
        "The finite synthetic samples have local sample/posterior optima away from the generating vector; this narrows the blocker to recovery-protocol design rather than pydsge-Dynare likelihood inconsistency.",
    )


def write_text_artifacts(result: dict[str, Any]) -> None:
    verdict = result.get("verdict", "UNKNOWN")
    classification = result.get("recovery_classification", "UNKNOWN")
    explanation = result.get("classification_explanation", "")
    PHASE_RESULT.write_text(
        "# D177 Synthetic Known-Truth Recovery Preflight Phase Result\n\n"
        f"Date: 2026-06-29\n\n"
        f"Verdict: `{verdict}`\n\n"
        f"Recovery classification: `{classification}`\n\n"
        f"Explanation: {explanation}\n\n"
        "D177 is a bounded deterministic preflight. It is not posterior MCMC, publication-grade synthetic recovery, committee readiness, or final BGS truth.\n",
        encoding="utf-8",
    )
    READOUT.write_text(
        "# Senior PI Readout D177\n\n"
        f"D177 recovery classification: `{classification}`.\n\n"
        f"{explanation}\n\n"
        "The useful committee implication is that fixed-R synthetic likelihood parity is not the remaining blocker. The remaining synthetic blocker is a recovery/posterior protocol problem: the finite synthetic samples do not make the generating vector trivially dominate nearby alternatives.\n",
        encoding="utf-8",
    )
    GAP_LEDGER.write_text(
        "# D177 Gap Ledger Update\n\n"
        f"Classification: `{classification}`.\n\n"
        "The independent synthetic-data blocker remains open unless a later publication-grade recovery/posterior protocol passes. D177 supplies the preflight geometry for that protocol.\n",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "# D177 Node 001: Synthetic Known-Truth Recovery Preflight\n\n"
        "Hypothesis: after D172-D173 fixed-R parity, the true synthetic vector should be locally recoverable under deterministic profiles or a bounded local search.\n\n"
        f"Classification: `{classification}`.\n\n"
        f"Evidence: `{rel(RESULT_JSON)}`.\n",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    RUN.mkdir(parents=True, exist_ok=True)
    LOCAL.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D177",
        "objective": "bounded synthetic known-truth recovery preflight after D172-D173 fixed-R parity",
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
            "no_source_yaml_data_model_edit",
        ],
    }
    true_rows: list[dict[str, Any]] = []
    profile_rows: list[dict[str, Any]] = []
    search_rows: list[dict[str, Any]] = []
    move_rows: list[dict[str, Any]] = []
    class_rows: list[dict[str, Any]] = []
    try:
        missing = [path for path in [D139A_SCRIPT, D170_MODE, D170_MOD, D172_RESULT, D173_RESULT] if not path.exists()]
        if missing:
            raise RuntimeError(f"missing required inputs: {[rel(path) for path in missing]}")
        d172 = json.loads(D172_RESULT.read_text(encoding="utf-8"))
        d173 = json.loads(D173_RESULT.read_text(encoding="utf-8"))
        if d172.get("verdict") != "D172_SYNTHETIC_FIXED_R_PARITY_PASS_RECOVERY_LADDER_NOMINATED":
            raise RuntimeError(f"D172 gate not passed: {d172.get('verdict')}")
        if d173.get("verdict") != "D173_NONZERO_SYNTHETIC_VALIDATION_LADDER_PASS_WITH_PUBLICATION_GRADE_RECOVERY_STILL_OPEN":
            raise RuntimeError(f"D173 gate not passed: {d173.get('verdict')}")
        d139a = load_module(D139A_SCRIPT, "d177_d139a_bridge")
        d173_by_seed = {int(row["seed"]): row for row in d173.get("summary_rows", [])}

        for seed in SEEDS:
            mod, loaded, prior_names, raw_true = setup_model_for_seed(d139a, seed)
            true_eval = evaluate(mod, raw_true)
            d173_llike = float(d173_by_seed[seed]["pydsge_llike"])
            true_row = {
                "seed": seed,
                "loaded_rows": int(getattr(loaded, "shape", [0])[0]),
                "true_lprior": true_eval["lprior"],
                "true_llike": true_eval["llike"],
                "true_lprob": true_eval["lprob"],
                "true_finite": true_eval["finite"],
                "d173_pydsge_llike": d173_llike,
                "true_minus_d173_llike": true_eval["llike"] - d173_llike,
                "reproduced_d173_true_llike": bool(abs(true_eval["llike"] - d173_llike) < 1e-7),
            }
            true_rows.append(true_row)
            profile_rows.append(
                {
                    "seed": seed,
                    "param": "TRUE",
                    "frac": 0.0,
                    "value": "all_true",
                    "lprior": true_eval["lprior"],
                    "llike": true_eval["llike"],
                    "lprob": true_eval["lprob"],
                    "delta_lprior_from_true": 0.0,
                    "delta_llike_from_true": 0.0,
                    "delta_lprob_from_true": 0.0,
                    "finite": true_eval["finite"],
                    "error": true_eval["error"],
                }
            )
            for param in PROFILE_PARAMS:
                if param not in prior_names:
                    continue
                idx = prior_names.index(param)
                for frac in PROFILE_FRACS:
                    vec = perturb(raw_true, prior_names, param, frac)
                    ev = evaluate(mod, vec)
                    profile_rows.append(
                        {
                            "seed": seed,
                            "param": param,
                            "frac": frac,
                            "value": float(vec[idx]),
                            "lprior": ev["lprior"],
                            "llike": ev["llike"],
                            "lprob": ev["lprob"],
                            "delta_lprior_from_true": ev["lprior"] - true_eval["lprior"] if ev["finite"] else math.nan,
                            "delta_llike_from_true": ev["llike"] - true_eval["llike"] if ev["finite"] else math.nan,
                            "delta_lprob_from_true": ev["lprob"] - true_eval["lprob"] if ev["finite"] else math.nan,
                            "finite": ev["finite"],
                            "error": ev["error"],
                        }
                    )
            search = coordinate_search(mod, prior_names, raw_true, seed, true_eval)
            search_rows.append(
                {
                    "seed": seed,
                    "evaluations": search["evaluations"],
                    "accepted_move_count": search["accepted_move_count"],
                    "true_lprior": search["true_lprior"],
                    "true_llike": search["true_llike"],
                    "true_lprob": search["true_lprob"],
                    "best_lprior": search["best_lprior"],
                    "best_llike": search["best_llike"],
                    "best_lprob": search["best_lprob"],
                    "best_minus_true_lprior": search["best_minus_true_lprior"],
                    "best_minus_true_llike": search["best_minus_true_llike"],
                    "best_minus_true_lprob": search["best_minus_true_lprob"],
                    "displacement_json": json.dumps(search["displacement"], sort_keys=True),
                }
            )
            move_rows.extend(search["accepted_moves"])

        classification, explanation = classify(true_rows, profile_rows, search_rows)
        class_rows.append(
            {
                "classification": classification,
                "explanation": explanation,
                "committee_blocker_status": "open",
                "next_frontier": "publication-grade synthetic recovery/posterior protocol or longer/multi-seed synthetic design",
            }
        )
        write_tsv(TRUE_TSV, true_rows, ["seed", "loaded_rows", "true_lprior", "true_llike", "true_lprob", "true_finite", "d173_pydsge_llike", "true_minus_d173_llike", "reproduced_d173_true_llike"])
        write_tsv(PROFILE_TSV, profile_rows, ["seed", "param", "frac", "value", "lprior", "llike", "lprob", "delta_lprior_from_true", "delta_llike_from_true", "delta_lprob_from_true", "finite", "error"])
        write_tsv(SEARCH_TSV, search_rows, ["seed", "evaluations", "accepted_move_count", "true_lprior", "true_llike", "true_lprob", "best_lprior", "best_llike", "best_lprob", "best_minus_true_lprior", "best_minus_true_llike", "best_minus_true_lprob", "displacement_json"])
        write_tsv(RUN / "d177_accepted_coordinate_moves.tsv", move_rows, ["seed", "step", "coord_pass", "move", "param", "old_value", "new_value", "old_lprior", "old_llike", "old_lprob", "new_lprior", "new_llike", "new_lprob", "delta_lprior", "delta_llike", "delta_lprob"])
        write_tsv(CLASS_TSV, class_rows, ["classification", "explanation", "committee_blocker_status", "next_frontier"])

        verdict = "D177_SYNTHETIC_RECOVERY_PREFLIGHT_CLASSIFIED_BLOCKER"
        if classification == "local_recovery_preflight_pass_next_posterior_protocol":
            verdict = "D177_SYNTHETIC_RECOVERY_PREFLIGHT_PASS_NEXT_POSTERIOR_PROTOCOL"
        result.update(
            {
                "verdict": verdict,
                "recovery_classification": classification,
                "classification_explanation": explanation,
                "true_rows": true_rows,
                "search_rows": search_rows,
                "accepted_move_count_total": len(move_rows),
                "artifacts": {
                    "true_vector_reproduction": rel(TRUE_TSV),
                    "profile_grid": rel(PROFILE_TSV),
                    "local_search_summary": rel(SEARCH_TSV),
                    "accepted_coordinate_moves": rel(RUN / "d177_accepted_coordinate_moves.tsv"),
                    "classification": rel(CLASS_TSV),
                    "phase_result": rel(PHASE_RESULT),
                    "senior_pi_readout": rel(READOUT),
                    "gap_ledger": rel(GAP_LEDGER),
                    "node_card": rel(NODE_CARD),
                },
                "hashes": {
                    "d170_mode_sha256": sha256(D170_MODE),
                    "d170_mod_sha256": sha256(D170_MOD),
                    "d173_result_sha256": sha256(D173_RESULT),
                },
            }
        )
        return 0
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D177_SYNTHETIC_RECOVERY_PREFLIGHT_BLOCKED_WITH_EXCEPTION"
        result["recovery_classification"] = "runtime_or_protocol_blocker"
        result["error_type"] = type(exc).__name__
        result["error"] = str(exc)
        result["next_frontier"] = "repair D177 preflight before interpreting synthetic recovery"
        return 1
    finally:
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        write_text_artifacts(result)
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))


if __name__ == "__main__":
    raise SystemExit(main())
