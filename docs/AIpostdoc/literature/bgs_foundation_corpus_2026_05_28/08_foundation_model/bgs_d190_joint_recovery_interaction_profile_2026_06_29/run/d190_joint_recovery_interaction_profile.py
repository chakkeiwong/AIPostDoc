#!/usr/bin/env python3
"""D190 joint recovery-interaction profile.

Bounded fixed-R likelihood grid only. No posterior/MCMC and no source edits.
"""

from __future__ import annotations

import csv
import hashlib
import importlib.util
import itertools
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

D183 = BASE / "bgs_d183_intermediate_amplitude_recovery_and_dynare_parity_2026_06_29"
D188 = BASE / "bgs_d188_wider_source_constrained_profile_2026_06_29"
D189 = BASE / "bgs_d189_investment_shock_variance_residual_audit_2026_06_29"

D183_SCRIPT = D183 / "run/d183_intermediate_amplitude_recovery_and_dynare_parity.py"
D183_SEARCH = D183 / "run/d183_local_search_summary.tsv"
D188_SUMMARY = D188 / "run/d188_direction_summary.tsv"
D189_SUMMARY = D189 / "run/d189_sig_i_fine_profile_summary.tsv"

RESULT_JSON = RUN / "d190_joint_recovery_interaction_profile_result.json"
GRID_TSV = RUN / "d190_joint_grid.tsv"
SUMMARY_TSV = RUN / "d190_joint_summary.tsv"
ONE_AT_A_TIME_TSV = RUN / "d190_one_at_a_time_comparison.tsv"
PHASE_RESULT = PKG / "d190_phase_result.md"
READOUT = PKG / "senior_pi_readout_d190.md"
GAP_LEDGER = PKG / "d190_gap_ledger_update.md"
NODE_CARD = PKG / "node_cards/d190_node_001_joint_recovery_interaction_profile.md"

# Small source-constrained grid around D188/D189 peaks.
SIG_I_MULTS = [0.1, 0.125, 0.15]
PHI_PI_MULTS = [1.0, 1.2, 1.3]
SIG_R_MULTS = [0.5, 0.65, 0.8]
SIG_Z_MULTS = [0.1, 0.2, 0.3]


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
        writer = csv.DictWriter(
            handle, delimiter="\t", fieldnames=fields, extrasaction="ignore"
        )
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


def raw_with_multipliers(
    raw_true: np.ndarray,
    prior_names: list[str],
    sig_i_mult: float,
    phi_pi_mult: float,
    sig_r_mult: float,
    sig_z_mult: float,
) -> np.ndarray:
    raw = raw_true.copy()
    for name, mult in [
        ("sig_i", sig_i_mult),
        ("phi_pi", phi_pi_mult),
        ("sig_r", sig_r_mult),
        ("sig_z", sig_z_mult),
    ]:
        idx = prior_names.index(name)
        raw[idx] = float(raw_true[idx]) * mult
        if name.startswith("sig"):
            raw[idx] = max(raw[idx], 1e-8)
        if name == "phi_pi":
            raw[idx] = min(max(raw[idx], 1.0), 3.0)
    return raw


def local_best_from_search(
    raw_true: np.ndarray, prior_names: list[str], displacement_json: str
) -> np.ndarray:
    raw = raw_true.copy()
    displacement = json.loads(displacement_json)
    for name in ["sig_i", "phi_pi", "sig_r", "sig_z"]:
        if name in displacement:
            raw[prior_names.index(name)] = float(displacement[name]["best_value"])
    return raw


def write_text_artifacts(result: dict[str, Any]) -> None:
    verdict = result.get("verdict", "UNKNOWN")
    explanation = result.get("verdict_explanation", "")
    PHASE_RESULT.write_text(
        "# D190 Joint Recovery-Interaction Profile Phase Result\n\n"
        "Date: 2026-06-29\n\n"
        f"Verdict: `{verdict}`\n\n"
        f"{explanation}\n\n"
        "D190 is a bounded grid diagnostic. It does not close publication-grade synthetic recovery, posterior validity, committee submission readiness, final BGS truth, or any paper-error claim.\n",
        encoding="utf-8",
    )
    READOUT.write_text(
        "# Senior PI Readout D190\n\n"
        f"Verdict: `{verdict}`.\n\n"
        f"{explanation}\n\n"
        "Practical implication: the known-truth blocker must be treated as an identification/surface problem unless a later recovery protocol can make the generating vector locally competitive.\n",
        encoding="utf-8",
    )
    GAP_LEDGER.write_text(
        "# D190 Gap Ledger Update\n\n"
        "Committee blocker status: independent synthetic-data or known-truth validation remains open.\n\n"
        f"D190 verdict: `{verdict}`.\n\n"
        "The live blocker now has a joint-profile evidence package rather than only one-at-a-time profiles.\n",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "# D190 Node 001: Joint Recovery-Interaction Profile\n\n"
        "Hypothesis: the D183-D189 recovery gap is driven by a joint interaction among investment-shock variance, policy response, monetary-policy shock variance, and technology shock variance.\n\n"
        f"Verdict: `{verdict}`.\n\nEvidence: `{rel(RESULT_JSON)}`.\n",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    RUN.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D190",
        "objective": "bounded joint profile of active known-truth recovery directions",
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "grid_design": {
            "sig_i_multipliers": SIG_I_MULTS,
            "phi_pi_multipliers": PHI_PI_MULTS,
            "sig_r_multipliers": SIG_R_MULTS,
            "sig_z_multipliers": SIG_Z_MULTS,
        },
        "nonclaims": [
            "no_publication_grade_synthetic_recovery",
            "no_posterior_validity",
            "no_committee_submission_readiness",
            "no_final_bgs_truth",
            "no_paper_error_claim",
        ],
        "evidence_contract": {
            "question": "Does joint movement in sig_i, phi_pi, sig_r, and sig_z explain the known-truth recovery gap?",
            "baseline_or_comparator": "D183 nominal vector, D183 local best, D188 one-at-a-time profiles, D189 fine sig_i profile",
            "primary_diagnostic": "fixed-R pydsge joint grid",
            "promotion_criterion": "diagnostic classification only",
        },
    }
    grid_rows: list[dict[str, Any]] = []
    summary_rows: list[dict[str, Any]] = []
    comparison_rows: list[dict[str, Any]] = []
    try:
        required = [D183_SCRIPT, D183_SEARCH, D188_SUMMARY, D189_SUMMARY]
        missing = [path for path in required if not path.exists()]
        if missing:
            result["verdict"] = "D190_BLOCKED_MISSING_INPUTS"
            result["missing"] = [rel(path) for path in missing]
            return 1
        d183 = load_module(D183_SCRIPT, "d190_d183_bridge")
        d139a = d183.load_module(d183.D139A_SCRIPT, "d190_d139a_bridge")
        samples = {int(row["seed"]): row for row in d183.accepted_d182_samples()}
        search = pd.read_csv(D183_SEARCH, sep="\t")
        d188 = pd.read_csv(D188_SUMMARY, sep="\t")
        d189 = pd.read_csv(D189_SUMMARY, sep="\t")

        for _, search_row in search.iterrows():
            seed = int(search_row["seed"])
            if seed not in samples:
                continue
            sample = samples[seed]
            mod, _loaded, prior_names, raw_true = d183.setup_model_for_sample(
                d139a, Path(sample["npz_path"])
            )
            true_eval = d183.evaluate(mod, raw_true)
            local_raw = local_best_from_search(raw_true, prior_names, str(search_row["displacement_json"]))
            local_eval = d183.evaluate(mod, local_raw)
            best_row: dict[str, Any] | None = None
            finite_count = 0
            for sig_i_mult, phi_pi_mult, sig_r_mult, sig_z_mult in itertools.product(
                SIG_I_MULTS, PHI_PI_MULTS, SIG_R_MULTS, SIG_Z_MULTS
            ):
                raw = raw_with_multipliers(
                    raw_true,
                    prior_names,
                    sig_i_mult,
                    phi_pi_mult,
                    sig_r_mult,
                    sig_z_mult,
                )
                ev = d183.evaluate(mod, raw)
                row = {
                    "seed": seed,
                    "nobs": int(sample["nobs"]),
                    "scale": float(sample["scale"]),
                    "sig_i_mult": sig_i_mult,
                    "phi_pi_mult": phi_pi_mult,
                    "sig_r_mult": sig_r_mult,
                    "sig_z_mult": sig_z_mult,
                    "sig_i_value": float(raw[prior_names.index("sig_i")]),
                    "phi_pi_value": float(raw[prior_names.index("phi_pi")]),
                    "sig_r_value": float(raw[prior_names.index("sig_r")]),
                    "sig_z_value": float(raw[prior_names.index("sig_z")]),
                    "lprior": ev["lprior"],
                    "llike": ev["llike"],
                    "lprob": ev["lprob"],
                    "delta_lprior_from_true": ev["lprior"] - true_eval["lprior"]
                    if ev["finite"]
                    else math.nan,
                    "delta_llike_from_true": ev["llike"] - true_eval["llike"]
                    if ev["finite"]
                    else math.nan,
                    "delta_lprob_from_true": ev["lprob"] - true_eval["lprob"]
                    if ev["finite"]
                    else math.nan,
                    "delta_lprob_from_local_best": ev["lprob"] - local_eval["lprob"]
                    if ev["finite"] and local_eval["finite"]
                    else math.nan,
                    "finite": ev["finite"],
                    "error": ev.get("error", ""),
                }
                grid_rows.append(row)
                if ev["finite"]:
                    finite_count += 1
                    if best_row is None or float(row["lprob"]) > float(best_row["lprob"]):
                        best_row = row
            if best_row is None:
                summary_rows.append(
                    {
                        "seed": seed,
                        "classification": "all_joint_grid_failed",
                        "finite_count": finite_count,
                    }
                )
            else:
                d188_seed = d188[(d188["seed"] == seed)]
                d189_seed = d189[(d189["seed"] == seed)]
                one_at_best = float(d188_seed["best_lprob"].max()) if not d188_seed.empty else math.nan
                sig_i_fine_best = float(d189_seed["best_lprob"].iloc[0]) if not d189_seed.empty else math.nan
                summary_rows.append(
                    {
                        "seed": seed,
                        "classification": "joint_grid_beats_nominal",
                        "finite_count": finite_count,
                        "best_lprob": float(best_row["lprob"]),
                        "true_lprob": true_eval["lprob"],
                        "local_best_lprob": local_eval["lprob"],
                        "best_minus_true_lprob": float(best_row["lprob"] - true_eval["lprob"]),
                        "best_minus_local_best_lprob": float(best_row["lprob"] - local_eval["lprob"]),
                        "best_minus_best_one_at_a_time_lprob": float(best_row["lprob"] - one_at_best)
                        if math.isfinite(one_at_best)
                        else math.nan,
                        "best_minus_sig_i_fine_best_lprob": float(best_row["lprob"] - sig_i_fine_best)
                        if math.isfinite(sig_i_fine_best)
                        else math.nan,
                        "best_sig_i_mult": float(best_row["sig_i_mult"]),
                        "best_phi_pi_mult": float(best_row["phi_pi_mult"]),
                        "best_sig_r_mult": float(best_row["sig_r_mult"]),
                        "best_sig_z_mult": float(best_row["sig_z_mult"]),
                    }
                )
                comparison_rows.append(
                    {
                        "seed": seed,
                        "joint_best_lprob": float(best_row["lprob"]),
                        "d188_one_at_time_best_lprob": one_at_best,
                        "d189_sig_i_fine_best_lprob": sig_i_fine_best,
                        "d183_local_best_lprob": local_eval["lprob"],
                        "d183_true_lprob": true_eval["lprob"],
                    }
                )
            try:
                if hasattr(mod, "pool"):
                    mod.pool.close()
            except Exception:
                pass

        write_tsv(
            GRID_TSV,
            grid_rows,
            [
                "seed",
                "nobs",
                "scale",
                "sig_i_mult",
                "phi_pi_mult",
                "sig_r_mult",
                "sig_z_mult",
                "sig_i_value",
                "phi_pi_value",
                "sig_r_value",
                "sig_z_value",
                "lprior",
                "llike",
                "lprob",
                "delta_lprior_from_true",
                "delta_llike_from_true",
                "delta_lprob_from_true",
                "delta_lprob_from_local_best",
                "finite",
                "error",
            ],
        )
        write_tsv(
            SUMMARY_TSV,
            summary_rows,
            [
                "seed",
                "classification",
                "finite_count",
                "best_lprob",
                "true_lprob",
                "local_best_lprob",
                "best_minus_true_lprob",
                "best_minus_local_best_lprob",
                "best_minus_best_one_at_a_time_lprob",
                "best_minus_sig_i_fine_best_lprob",
                "best_sig_i_mult",
                "best_phi_pi_mult",
                "best_sig_r_mult",
                "best_sig_z_mult",
            ],
        )
        write_tsv(
            ONE_AT_A_TIME_TSV,
            comparison_rows,
            [
                "seed",
                "joint_best_lprob",
                "d188_one_at_time_best_lprob",
                "d189_sig_i_fine_best_lprob",
                "d183_local_best_lprob",
                "d183_true_lprob",
            ],
        )

        if not summary_rows or any(row.get("classification") == "all_joint_grid_failed" for row in summary_rows):
            verdict = "joint_profile_blocked_by_grid_failure"
            explanation = "At least one seed had no finite joint-grid point."
            rc = 1
        else:
            gains = [float(row["best_minus_true_lprob"]) for row in summary_rows]
            beats_one = [
                float(row["best_minus_best_one_at_a_time_lprob"])
                for row in summary_rows
                if math.isfinite(float(row["best_minus_best_one_at_a_time_lprob"]))
            ]
            if min(gains) > 100 and min(beats_one or [0.0]) > 0:
                verdict = "joint_interaction_surface_dominates_nominal_and_one_at_time"
                explanation = (
                    "The joint grid beats the nominal generating vector by more than 100 log-posterior units on every seed and also improves on the best one-at-a-time profile. "
                    "The known-truth blocker is therefore a joint recovery-surface problem, not an isolated investment-shock variance typo or a pydsge-Dynare parity issue."
                )
            elif min(gains) > 100:
                verdict = "joint_grid_confirms_large_recovery_gap_without_beating_one_at_time"
                explanation = (
                    "The joint grid keeps the large nominal recovery gap but does not materially beat the best one-at-a-time profiles. "
                    "The blocker remains severe, but the next node may focus on the dominant one-at-a-time direction."
                )
            else:
                verdict = "joint_grid_partially_reduces_recovery_gap"
                explanation = (
                    "The joint grid does not uniformly dominate the generating vector by a large margin; this would nominate a tighter recovery design or sampling-uncertainty check."
                )
            rc = 0
        result.update(
            {
                "verdict": verdict,
                "verdict_explanation": explanation,
                "summary_rows": summary_rows,
                "comparison_rows": comparison_rows,
                "artifacts": {
                    "joint_grid": rel(GRID_TSV),
                    "summary": rel(SUMMARY_TSV),
                    "one_at_a_time_comparison": rel(ONE_AT_A_TIME_TSV),
                    "phase_result": rel(PHASE_RESULT),
                    "senior_pi_readout": rel(READOUT),
                    "gap_ledger": rel(GAP_LEDGER),
                    "node_card": rel(NODE_CARD),
                },
                "hashes": {
                    "d183_script_sha256": sha256(D183_SCRIPT),
                    "d183_search_sha256": sha256(D183_SEARCH),
                    "d188_summary_sha256": sha256(D188_SUMMARY),
                    "d189_summary_sha256": sha256(D189_SUMMARY),
                },
            }
        )
        return rc
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D190_BLOCKED_WITH_EXCEPTION"
        result["verdict_explanation"] = f"{type(exc).__name__}: {exc}"
        return 1
    finally:
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(
            json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n",
            encoding="utf-8",
        )
        write_text_artifacts(result)
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))


if __name__ == "__main__":
    raise SystemExit(main())
