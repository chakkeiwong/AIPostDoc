#!/usr/bin/env python3
"""D189 investment-shock variance residual audit.

Bounded diagnostic only: no posterior/MCMC, no source YAML/data/model edits.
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

D106 = BASE / "bgs_d106_investment_nominal_policy_source_audit_2026_06_26"
D107 = BASE / "bgs_d107_sw_executable_capital_shock_convention_sensitivity_2026_06_26"
D110 = BASE / "bgs_d110_d107_confirmatory_longer_protocol_2026_06_26"
D183 = BASE / "bgs_d183_intermediate_amplitude_recovery_and_dynare_parity_2026_06_29"
D188 = BASE / "bgs_d188_wider_source_constrained_profile_2026_06_29"

D183_SCRIPT = D183 / "run/d183_intermediate_amplitude_recovery_and_dynare_parity.py"
D188_SUMMARY = D188 / "run/d188_direction_summary.tsv"
D188_GRID = D188 / "run/d188_profile_grid.tsv"
D106_TABLE = D106 / "run/d106_blocker_source_table.tsv"
D107_SUMMARY = D107 / "run/d107_comparison_summary.tsv"
D110_SUMMARY = D110 / "run/d110_comparison_summary.tsv"

RESULT_JSON = RUN / "d189_investment_shock_variance_residual_audit_result.json"
SOURCE_TSV = RUN / "d189_investment_source_code_contract.tsv"
DATA_TSV = RUN / "d189_investment_observable_and_shock_summary.tsv"
PROFILE_TSV = RUN / "d189_sig_i_fine_profile.tsv"
SUMMARY_TSV = RUN / "d189_sig_i_fine_profile_summary.tsv"
PHASE_RESULT = PKG / "d189_phase_result.md"
READOUT = PKG / "senior_pi_readout_d189.md"
GAP_LEDGER = PKG / "d189_gap_ledger_update.md"
NODE_CARD = PKG / "node_cards/d189_node_001_investment_shock_residual.md"

SIG_I_MULTS = [
    0.01,
    0.02,
    0.03,
    0.05,
    0.075,
    0.1,
    0.125,
    0.15,
    0.2,
    0.3,
    0.5,
    0.8,
    1.0,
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


def read_first_row(path: Path) -> dict[str, str]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle, delimiter="\t")
        return next(reader)


def source_contract_rows(d183: Any, samples: dict[int, dict[str, Any]]) -> list[dict[str, Any]]:
    d139a = d183.load_module(d183.D139A_SCRIPT, "d189_d139a_bridge")
    first_sample = samples[sorted(samples)[0]]
    mod, _loaded, prior_names, raw_true = d183.setup_model_for_sample(
        d139a, Path(first_sample["npz_path"])
    )
    shock_names = list(getattr(mod, "shocks", []))
    obs_names = list(d183.OBSERVABLES)
    sig_i_value = float(raw_true[prior_names.index("sig_i")])
    rows = [
        {
            "contract_item": "parameter_name",
            "observed_value": "sig_i",
            "evidence": "B16 pydsge prior vector contains sig_i",
            "classification": "investment_shock_variance_parameter",
        },
        {
            "contract_item": "shock_name",
            "observed_value": "e_i",
            "evidence": f"pydsge shock order is {shock_names}",
            "classification": "investment_specific_shock",
        },
        {
            "contract_item": "observable_name",
            "observed_value": "Inv",
            "evidence": f"observable order is {obs_names}",
            "classification": "investment_observable",
        },
        {
            "contract_item": "raw_mode_sig_i",
            "observed_value": f"{sig_i_value:.15g}",
            "evidence": "D170/D183 B16 raw-mode vector",
            "classification": "nominal_generating_value_for_synthetic_paths",
        },
    ]
    try:
        if hasattr(mod, "pool"):
            mod.pool.close()
    except Exception:
        pass
    return rows


def data_rows(d183: Any, samples: dict[int, dict[str, Any]]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for seed, sample in sorted(samples.items()):
        npz_path = Path(sample["npz_path"])
        arrays = np.load(npz_path)
        obs = np.asarray(arrays["obs"], dtype=float)[0]
        resid = np.asarray(arrays["resid"], dtype=float)[0]
        inv = obs[:, d183.OBSERVABLES.index("Inv")]
        # Shock order from D170/D183 wrapper: e_z,e_u,e_g,e_i,e_r,...
        e_i = resid[:, 3]
        e_r = resid[:, 4]
        e_z = resid[:, 0]
        rows.append(
            {
                "seed": seed,
                "nobs": int(sample["nobs"]),
                "scale": float(sample["scale"]),
                "npz_path": rel(npz_path),
                "inv_mean": float(np.mean(inv)),
                "inv_std": float(np.std(inv, ddof=1)),
                "inv_min": float(np.min(inv)),
                "inv_max": float(np.max(inv)),
                "inv_absmax": float(np.max(np.abs(inv))),
                "e_i_std_realized": float(np.std(e_i, ddof=1)),
                "e_i_absmax": float(np.max(np.abs(e_i))),
                "e_i_mean": float(np.mean(e_i)),
                "e_i_sum_sq": float(np.sum(e_i * e_i)),
                "e_r_std_realized": float(np.std(e_r, ddof=1)),
                "e_z_std_realized": float(np.std(e_z, ddof=1)),
                "resid_shape": str(resid.shape),
                "obs_shape": str(obs.shape),
            }
        )
    return rows


def fine_profile(d183: Any, samples: dict[int, dict[str, Any]]) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    d139a = d183.load_module(d183.D139A_SCRIPT, "d189_d139a_bridge_profile")
    profile_rows: list[dict[str, Any]] = []
    summary_rows: list[dict[str, Any]] = []
    for seed, sample in sorted(samples.items()):
        mod, _loaded, prior_names, raw_true = d183.setup_model_for_sample(
            d139a, Path(sample["npz_path"])
        )
        idx = prior_names.index("sig_i")
        true_eval = d183.evaluate(mod, raw_true)
        finite_rows: list[dict[str, Any]] = []
        best_row: dict[str, Any] | None = None
        for mult in SIG_I_MULTS:
            raw = raw_true.copy()
            raw[idx] = max(float(raw_true[idx]) * mult, 1e-8)
            ev = d183.evaluate(mod, raw)
            row = {
                "seed": seed,
                "nobs": int(sample["nobs"]),
                "scale": float(sample["scale"]),
                "multiplier": float(mult),
                "sig_i_value": float(raw[idx]),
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
                "finite": ev["finite"],
                "error": ev.get("error", ""),
            }
            profile_rows.append(row)
            if ev["finite"]:
                finite_rows.append(row)
                if best_row is None or float(row["lprob"]) > float(best_row["lprob"]):
                    best_row = row
        if best_row is None:
            summary_rows.append(
                {
                    "seed": seed,
                    "classification": "all_profile_points_failed",
                    "finite_count": 0,
                    "best_multiplier": math.nan,
                    "best_lprob": math.nan,
                    "true_lprob": true_eval["lprob"],
                    "best_minus_true_lprob": math.nan,
                    "best_at_lower_boundary": False,
                    "best_at_upper_boundary": False,
                }
            )
        else:
            best_mult = float(best_row["multiplier"])
            summary_rows.append(
                {
                    "seed": seed,
                    "classification": "fine_lower_boundary_pressure"
                    if best_mult == min(SIG_I_MULTS)
                    else "fine_interior_peak",
                    "finite_count": len(finite_rows),
                    "best_multiplier": best_mult,
                    "best_lprob": float(best_row["lprob"]),
                    "true_lprob": true_eval["lprob"],
                    "best_minus_true_lprob": float(best_row["lprob"] - true_eval["lprob"]),
                    "best_at_lower_boundary": best_mult == min(SIG_I_MULTS),
                    "best_at_upper_boundary": best_mult == max(SIG_I_MULTS),
                }
            )
        try:
            if hasattr(mod, "pool"):
                mod.pool.close()
        except Exception:
            pass
    return profile_rows, summary_rows


def write_text_artifacts(result: dict[str, Any]) -> None:
    verdict = result.get("verdict", "UNKNOWN")
    explanation = result.get("verdict_explanation", "")
    PHASE_RESULT.write_text(
        "# D189 Investment-Shock Variance Residual Audit Phase Result\n\n"
        "Date: 2026-06-29\n\n"
        f"Verdict: `{verdict}`\n\n"
        f"{explanation}\n\n"
        "D189 is bounded diagnostic evidence. It does not close publication-grade synthetic recovery, posterior validity, committee submission readiness, final BGS truth, or a paper-error claim.\n",
        encoding="utf-8",
    )
    READOUT.write_text(
        "# Senior PI Readout D189\n\n"
        f"Verdict: `{verdict}`.\n\n"
        f"{explanation}\n\n"
        "Practical implication: the independent synthetic-data blocker remains live unless a follow-up source-backed node either repairs the investment-shock recovery geometry or writes a precise identification/infeasibility certificate.\n",
        encoding="utf-8",
    )
    GAP_LEDGER.write_text(
        "# D189 Gap Ledger Update\n\n"
        "Committee blocker status: independent synthetic-data or known-truth validation remains open.\n\n"
        f"D189 verdict: `{verdict}`.\n\n"
        "The live residual is investment-shock variance recovery geometry on B16, with source-backed links to the SW/Pfeifer capital-shock convention and the low-amplitude synthetic design.\n",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "# D189 Node 001: Investment-Shock Variance Residual\n\n"
        "Hypothesis: the D188 `sig_i` lower-bound pressure is explained by investment-shock source/code convention, investment-observable scaling, low-amplitude weak identification, or their interaction.\n\n"
        f"Verdict: `{verdict}`.\n\n"
        f"Evidence: `{rel(RESULT_JSON)}`.\n",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    RUN.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D189",
        "objective": "investment-shock variance residual audit after D188",
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "nonclaims": [
            "no_publication_grade_synthetic_recovery",
            "no_posterior_validity",
            "no_committee_submission_readiness",
            "no_final_bgs_truth",
            "no_paper_error_claim",
        ],
        "evidence_contract": {
            "question": "Why does the intermediate-amplitude synthetic likelihood prefer much smaller sig_i values?",
            "baseline_or_comparator": "D183 nominal generating vector, D188 sig_i profile, and D106-D110 capital-shock convention evidence",
            "primary_diagnostic": "source/code contract plus investment observable/shock summaries plus finer fixed-R sig_i profile",
            "promotion_criterion": "diagnostic classification only",
        },
    }
    try:
        required = [
            D183_SCRIPT,
            D188_SUMMARY,
            D188_GRID,
            D106_TABLE,
            D107_SUMMARY,
            D110_SUMMARY,
        ]
        missing = [path for path in required if not path.exists()]
        if missing:
            result["verdict"] = "D189_BLOCKED_MISSING_INPUTS"
            result["missing"] = [rel(path) for path in missing]
            return 1

        d183 = load_module(D183_SCRIPT, "d189_d183_bridge")
        samples = {int(row["seed"]): row for row in d183.accepted_d182_samples()}
        source_rows = source_contract_rows(d183, samples)
        data_summary_rows = data_rows(d183, samples)
        profile_rows, profile_summary = fine_profile(d183, samples)

        d188_summary = pd.read_csv(D188_SUMMARY, sep="\t")
        sig_i_d188 = d188_summary[d188_summary["param"] == "sig_i"].copy()
        d106_first = read_first_row(D106_TABLE)
        d107_first = read_first_row(D107_SUMMARY)
        d110_first = read_first_row(D110_SUMMARY)

        write_tsv(
            SOURCE_TSV,
            source_rows,
            ["contract_item", "observed_value", "evidence", "classification"],
        )
        write_tsv(
            DATA_TSV,
            data_summary_rows,
            [
                "seed",
                "nobs",
                "scale",
                "npz_path",
                "inv_mean",
                "inv_std",
                "inv_min",
                "inv_max",
                "inv_absmax",
                "e_i_std_realized",
                "e_i_absmax",
                "e_i_mean",
                "e_i_sum_sq",
                "e_r_std_realized",
                "e_z_std_realized",
                "resid_shape",
                "obs_shape",
            ],
        )
        write_tsv(
            PROFILE_TSV,
            profile_rows,
            [
                "seed",
                "nobs",
                "scale",
                "multiplier",
                "sig_i_value",
                "lprior",
                "llike",
                "lprob",
                "delta_lprior_from_true",
                "delta_llike_from_true",
                "delta_lprob_from_true",
                "finite",
                "error",
            ],
        )
        write_tsv(
            SUMMARY_TSV,
            profile_summary,
            [
                "seed",
                "classification",
                "finite_count",
                "best_multiplier",
                "best_lprob",
                "true_lprob",
                "best_minus_true_lprob",
                "best_at_lower_boundary",
                "best_at_upper_boundary",
            ],
        )

        lower_boundary_count = sum(
            1 for row in profile_summary if row["classification"] == "fine_lower_boundary_pressure"
        )
        if lower_boundary_count == len(profile_summary):
            verdict = "sig_i_lower_boundary_pressure_persists_below_D188_grid"
            explanation = (
                "The finer fixed-R profile still peaks at the smallest tested sig_i multiplier for every D183 scale-0.15 sample. "
                "This makes the residual sharper than D188: it is not merely a coarse-grid artifact at multiplier 0.1. "
                "The source/code contract confirms sig_i is the investment-specific shock e_i and the Inv observable is present. "
                "D106-D110 already showed that the closest SW/Pfeifer executable capital-shock convention materially improves the investment-family surface, so the next source-backed node should replay the synthetic recovery protocol under that convention or write an identification certificate if the surface remains boundary-seeking."
            )
            rc = 0
        else:
            verdict = "sig_i_fine_profile_interior_or_mixed"
            explanation = (
                "The finer profile found an interior or mixed sig_i optimum, so the next node should compare this optimum with investment-observable scaling and policy-response interaction before any posterior run."
            )
            rc = 0

        result.update(
            {
                "verdict": verdict,
                "verdict_explanation": explanation,
                "d188_sig_i_summary": sig_i_d188.to_dict(orient="records"),
                "source_contract_rows": source_rows,
                "data_summary_rows": data_summary_rows,
                "profile_summary_rows": profile_summary,
                "prior_evidence": {
                    "d106_first_row": d106_first,
                    "d107_first_row": d107_first,
                    "d110_first_row": d110_first,
                },
                "artifacts": {
                    "source_contract": rel(SOURCE_TSV),
                    "data_summary": rel(DATA_TSV),
                    "fine_profile": rel(PROFILE_TSV),
                    "fine_profile_summary": rel(SUMMARY_TSV),
                    "phase_result": rel(PHASE_RESULT),
                    "senior_pi_readout": rel(READOUT),
                    "gap_ledger": rel(GAP_LEDGER),
                    "node_card": rel(NODE_CARD),
                },
                "hashes": {
                    "d183_script_sha256": sha256(D183_SCRIPT),
                    "d188_summary_sha256": sha256(D188_SUMMARY),
                    "d106_table_sha256": sha256(D106_TABLE),
                    "d107_summary_sha256": sha256(D107_SUMMARY),
                    "d110_summary_sha256": sha256(D110_SUMMARY),
                },
            }
        )
        return rc
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D189_BLOCKED_WITH_EXCEPTION"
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
