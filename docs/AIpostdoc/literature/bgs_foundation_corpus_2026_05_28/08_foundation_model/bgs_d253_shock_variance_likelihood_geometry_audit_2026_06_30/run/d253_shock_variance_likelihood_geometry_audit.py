#!/usr/bin/env python3
"""Audit D251-D252 shock-variance/profile-likelihood geometry."""

from __future__ import annotations

import csv
import hashlib
import json
import math
import platform
import subprocess
import sys
import time
import traceback
from pathlib import Path
from typing import Any

import numpy as np


ROOT = Path(__file__).resolve().parents[7]
BASE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
NODE_DIR = PKG / "node_cards"

D251 = BASE / "bgs_d251_paper_shadow_recovery_profile_localizer_2026_06_30"
D252 = BASE / "bgs_d252_paper_shadow_longer_synthetic_recovery_protocol_2026_06_30"
D251_RESULT = D251 / "run/d251_recovery_profile_localizer_result.json"
D252_RESULT = D252 / "run/d252_longer_synthetic_recovery_result.json"
D251_WINNERS = D251 / "run/d251_profile_winners.tsv"
D252_WINNERS = D252 / "run/d252_longer_profile_winners.tsv"
D251_SHOCKS = D251 / "run/d251_realized_shock_draw_summary.tsv"
D252_LOCAL = D252 / "local_inputs"
PLAN = ROOT / "docs/plans/bgs_d253_shock_variance_likelihood_geometry_audit_plan_2026_06_30.md"

RESULT_JSON = RUN / "d253_shock_variance_geometry_result.json"
GEOMETRY_TSV = RUN / "d253_winner_geometry.tsv"
SHOCK_TSV = RUN / "d253_realized_shock_summary.tsv"
PHASE_RESULT = PKG / "d253_phase_result.md"
GAP_LEDGER = PKG / "d253_gap_ledger_update.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d253.md"
NODE_CARD = NODE_DIR / "d253_node_001_shock_variance_geometry.md"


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


def git_commit() -> str:
    proc = subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), check=False, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    return proc.stdout.strip() or "UNKNOWN"


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def npz_shock_rows(npz_path: Path, seed: int, nobs_label: str) -> list[dict[str, Any]]:
    arrays = np.load(npz_path, allow_pickle=True)
    resid = np.asarray(arrays["resid"], dtype=float)
    mapping_json = str(np.asarray(arrays["mapping"], dtype=object).reshape(-1)[0])
    mapping_rows = json.loads(mapping_json)
    rows: list[dict[str, Any]] = []
    for idx, mapping in enumerate(mapping_rows):
        sigma_name = mapping["sigma_parameter"]
        sigma_value = float(mapping["sigma_value"])
        declared_scaled_sigma = 0.15 * sigma_value
        values = resid[0, :, idx]
        std0 = float(np.std(values, ddof=0))
        std1 = float(np.std(values, ddof=1)) if values.size > 1 else math.nan
        rows.append(
            {
                "source_phase": "D252",
                "seed": seed,
                "nobs_label": nobs_label,
                "shock": mapping["shock"],
                "sigma_parameter": sigma_name,
                "declared_scaled_sigma": declared_scaled_sigma,
                "realized_draw_std": std0,
                "realized_draw_std_ddof1": std1,
                "realized_over_declared_sigma": std0 / declared_scaled_sigma if declared_scaled_sigma else math.nan,
                "realized_over_declared_sigma_ddof1": std1 / declared_scaled_sigma if declared_scaled_sigma else math.nan,
            }
        )
    return rows


def build_shock_summary() -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for row in read_tsv(D251_SHOCKS):
        rows.append(
            {
                "source_phase": "D251",
                "seed": int(row["seed"]),
                "nobs_label": "186",
                "shock": row["shock"],
                "sigma_parameter": row["sigma_parameter"],
                "declared_scaled_sigma": float(row["declared_scaled_sigma"]),
                "realized_draw_std": float(row["realized_draw_std"]),
                "realized_draw_std_ddof1": math.nan,
                "realized_over_declared_sigma": float(row["realized_over_declared_sigma"]),
                "realized_over_declared_sigma_ddof1": math.nan,
            }
        )
    for npz_path in sorted(D252_LOCAL.glob("d252_seed*_n*_arrays.npz")):
        stem = npz_path.stem
        pieces = stem.split("_")
        seed = int(pieces[1].replace("seed", ""))
        nobs = pieces[2].replace("n", "")
        rows.extend(npz_shock_rows(npz_path, seed=seed, nobs_label=nobs))
    return rows


def winner_rows() -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for row in read_tsv(D251_WINNERS):
        rows.append(
            {
                "source_phase": "D251",
                "seed": int(row["seed"]),
                "nobs": 186,
                "best_param": row["best_param"],
                "best_frac": float(row["best_frac"]),
                "best_delta_lprior": float(row["best_delta_lprior"]),
                "best_delta_llike": float(row["best_delta_llike"]),
                "best_delta_lprob": float(row["best_delta_lprob"]),
                "best_delta_lprob_per_obs": float(row["best_delta_lprob_per_obs"]),
            }
        )
    for row in read_tsv(D252_WINNERS):
        rows.append(
            {
                "source_phase": "D252",
                "seed": int(row["seed"]),
                "nobs": int(row["nobs"]),
                "best_param": row["best_param"],
                "best_frac": float(row["best_frac"]),
                "best_delta_lprior": float(row["best_delta_lprior"]),
                "best_delta_llike": float(row["best_delta_llike"]),
                "best_delta_lprob": float(row["best_delta_lprob"]),
                "best_delta_lprob_per_obs": float(row["best_delta_lprob_per_obs"]),
            }
        )
    return rows


def classify_geometry(winners: list[dict[str, Any]], shocks: list[dict[str, Any]]) -> list[dict[str, Any]]:
    shock_by_seed_param = {(int(row["seed"]), row["sigma_parameter"]): row for row in shocks}
    out: list[dict[str, Any]] = []
    for row in winners:
        shock = shock_by_seed_param.get((int(row["seed"]), row["best_param"]))
        if shock is None:
            raise RuntimeError(f"missing shock summary for seed {row['seed']} param {row['best_param']}")
        ratio = float(shock["realized_over_declared_sigma"])
        ddof1_raw = shock.get("realized_over_declared_sigma_ddof1", math.nan)
        ddof1 = float(ddof1_raw) if ddof1_raw not in ("", None) else math.nan
        lower_winner = float(row["best_frac"]) < 0
        realized_lower = ratio < 1.0
        likelihood_driven = float(row["best_delta_llike"]) > abs(float(row["best_delta_lprior"]))
        direct_variance_match = lower_winner and realized_lower
        if direct_variance_match and likelihood_driven:
            classification = "direct_finite_sample_variance_match"
        elif lower_winner and likelihood_driven:
            classification = "likelihood_driven_profile_interaction_not_direct_raw_variance"
        elif lower_winner:
            classification = "lower_sigma_prior_or_mixed_driver"
        else:
            classification = "not_lower_sigma_winner"
        out.append(
            {
                **row,
                "winner_shock": shock["shock"],
                "declared_scaled_sigma": shock["declared_scaled_sigma"],
                "realized_draw_std": shock["realized_draw_std"],
                "realized_over_declared_sigma": ratio,
                "realized_over_declared_sigma_ddof1": ddof1,
                "lower_winner": lower_winner,
                "realized_lower_than_declared": realized_lower,
                "likelihood_driven": likelihood_driven,
                "direct_variance_match": direct_variance_match,
                "classification": classification,
            }
        )
    return out


def write_markdown(result: dict[str, Any]) -> None:
    verdict = result.get("verdict", "UNKNOWN")
    explanation = result.get("verdict_explanation", "")
    PHASE_RESULT.write_text(
        "# D253 Shock-Variance Likelihood Geometry Audit Phase Result\n\n"
        "Date: 2026-06-30\n\n"
        f"Verdict: `{verdict}`\n\n"
        f"{explanation}\n\n"
        "D253 is a geometry audit, not posterior/MCMC, final BGS, exact OBC, QE/CBL effect-size validation, independent regeneration, paper-error evidence, or committee readiness.\n",
        encoding="utf-8",
    )
    GAP_LEDGER.write_text(
        "# D253 Gap Ledger Update\n\n"
        f"Verdict: `{verdict}`.\n\n"
        f"Next frontier: `{result.get('next_frontier', 'UNKNOWN')}`.\n",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        "# Senior-PI Readout D253\n\n"
        f"Verdict: `{verdict}`.\n\n"
        f"{explanation}\n",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "# D253 Node 001: Shock-Variance Likelihood Geometry\n\n"
        f"Verdict: `{verdict}`.\n\n"
        f"Evidence: `{rel(RESULT_JSON)}`.\n",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D253",
        "objective": "shock-variance likelihood geometry audit for D246 synthetic blocker",
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "nonclaims": [
            "no_posterior_mcmc_validity",
            "no_publication_grade_synthetic_recovery",
            "no_final_candidate_decision",
            "no_committee_ready_final_report",
        ],
    }
    try:
        required = [PLAN, D251_RESULT, D252_RESULT, D251_WINNERS, D252_WINNERS, D251_SHOCKS]
        missing = [rel(path) for path in required if not path.exists()]
        if missing:
            result.update(
                {
                    "verdict": "D253_BLOCKED_MISSING_REQUIRED_INPUTS",
                    "missing": missing,
                    "verdict_explanation": "Required D253 inputs are missing.",
                    "next_frontier": "restore D251-D252 inputs",
                }
            )
            return 1
        d251_result = json.loads(D251_RESULT.read_text(encoding="utf-8"))
        d252_result = json.loads(D252_RESULT.read_text(encoding="utf-8"))
        if d252_result.get("verdict") != "D252_LONGER_SYNTHETIC_RECOVERY_PRESSURE_PERSISTS":
            result.update(
                {
                    "verdict": "D253_BLOCKED_MISSING_REQUIRED_INPUTS",
                    "verdict_explanation": "D252 did not have the expected persistent-pressure verdict.",
                    "next_frontier": "rerun or inspect D252",
                }
            )
            return 1
        shocks = build_shock_summary()
        winners = winner_rows()
        geometry = classify_geometry(winners, shocks)
        write_tsv(
            SHOCK_TSV,
            shocks,
            [
                "source_phase",
                "seed",
                "nobs_label",
                "shock",
                "sigma_parameter",
                "declared_scaled_sigma",
                "realized_draw_std",
                "realized_draw_std_ddof1",
                "realized_over_declared_sigma",
                "realized_over_declared_sigma_ddof1",
            ],
        )
        write_tsv(
            GEOMETRY_TSV,
            geometry,
            [
                "source_phase",
                "seed",
                "nobs",
                "best_param",
                "best_frac",
                "winner_shock",
                "declared_scaled_sigma",
                "realized_draw_std",
                "realized_over_declared_sigma",
                "realized_over_declared_sigma_ddof1",
                "best_delta_lprior",
                "best_delta_llike",
                "best_delta_lprob",
                "best_delta_lprob_per_obs",
                "lower_winner",
                "realized_lower_than_declared",
                "likelihood_driven",
                "direct_variance_match",
                "classification",
            ],
        )
        n = len(geometry)
        direct = sum(1 for row in geometry if row["classification"] == "direct_finite_sample_variance_match")
        profile_interaction = sum(1 for row in geometry if row["classification"] == "likelihood_driven_profile_interaction_not_direct_raw_variance")
        likelihood_driven = sum(1 for row in geometry if row["likelihood_driven"])
        lower = sum(1 for row in geometry if row["lower_winner"])
        direct_share = direct / n if n else math.nan
        profile_share = profile_interaction / n if n else math.nan
        if n == 0:
            verdict = "D253_BLOCKED_MISSING_REQUIRED_INPUTS"
            explanation = "No winner rows could be audited."
            next_frontier = "restore profile winner rows"
        elif lower == n and likelihood_driven == n and direct_share >= 0.8:
            verdict = "D253_VARIANCE_GEOMETRY_NARROWS_SYNTHETIC_BLOCKER"
            explanation = f"All winners are lower-sigma and likelihood-driven; {direct}/{n} directly match lower realized shock variance."
            next_frontier = "write reviewed accepted-equivalent synthetic validation standard"
        elif lower == n and likelihood_driven == n and direct + profile_interaction == n:
            verdict = "D253_VARIANCE_GEOMETRY_MIXED_POSTERIOR_EQUIVALENT_GATE_REQUIRED"
            explanation = (
                f"All {n} winners are lower-sigma and likelihood-driven, but only {direct}/{n} directly match lower raw realized shock variance. "
                "The remaining rows are profile-likelihood interactions, so posterior-equivalent validation is still required."
            )
            next_frontier = "run posterior-equivalent or broader profile-validation gate before committee closure"
        else:
            verdict = "D253_VARIANCE_GEOMETRY_UNEXPLAINED_VALIDATION_BUG"
            explanation = f"Winner geometry is not consistently lower-sigma likelihood pressure: lower={lower}/{n}, likelihood_driven={likelihood_driven}/{n}."
            next_frontier = "debug likelihood/profile surface before further synthetic claims"
        result.update(
            {
                "verdict": verdict,
                "verdict_explanation": explanation,
                "winner_count": n,
                "lower_winner_count": lower,
                "likelihood_driven_count": likelihood_driven,
                "direct_variance_match_count": direct,
                "profile_interaction_count": profile_interaction,
                "direct_variance_match_share": direct_share,
                "profile_interaction_share": profile_share,
                "d251_verdict": d251_result.get("verdict"),
                "d252_verdict": d252_result.get("verdict"),
                "next_frontier": next_frontier,
                "artifacts": {
                    "winner_geometry": rel(GEOMETRY_TSV),
                    "realized_shock_summary": rel(SHOCK_TSV),
                    "phase_result": rel(PHASE_RESULT),
                    "gap_ledger": rel(GAP_LEDGER),
                    "senior_pi_readout": rel(SENIOR_READOUT),
                    "node_card": rel(NODE_CARD),
                },
                "hashes": {
                    "d251_result_sha256": sha256(D251_RESULT),
                    "d252_result_sha256": sha256(D252_RESULT),
                    "d251_winners_sha256": sha256(D251_WINNERS),
                    "d252_winners_sha256": sha256(D252_WINNERS),
                },
            }
        )
        return 0 if verdict != "D253_BLOCKED_MISSING_REQUIRED_INPUTS" else 1
    except Exception as exc:  # noqa: BLE001
        result.update(
            {
                "verdict": "D253_BLOCKED_MISSING_REQUIRED_INPUTS",
                "error_type": type(exc).__name__,
                "error": str(exc),
                "traceback_tail": traceback.format_exc().splitlines()[-40:],
                "verdict_explanation": "D253 blocked before completing the geometry audit.",
                "next_frontier": "repair D253 inputs or parser",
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
