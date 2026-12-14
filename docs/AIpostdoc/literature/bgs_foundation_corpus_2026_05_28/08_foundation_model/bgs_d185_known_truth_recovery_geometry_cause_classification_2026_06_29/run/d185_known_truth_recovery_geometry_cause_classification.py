#!/usr/bin/env python3
"""D185 classifier for the BGS synthetic known-truth recovery geometry."""

from __future__ import annotations

import csv
import hashlib
import json
import math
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

D177_SEARCH = (
    BASE
    / "bgs_d177_synthetic_known_truth_recovery_preflight_2026_06_29"
    / "run/d177_local_search_summary.tsv"
)
D178_SEARCH = (
    BASE
    / "bgs_d178_longer_synthetic_recovery_geometry_2026_06_29"
    / "run/d178_local_search_summary.tsv"
)
D183_SEARCH = (
    BASE
    / "bgs_d183_intermediate_amplitude_recovery_and_dynare_parity_2026_06_29"
    / "run/d183_local_search_summary.tsv"
)
D184_CLASS = (
    BASE
    / "bgs_d184_local_best_dynare_replay_and_recovery_blocker_classification_2026_06_29"
    / "run/d184_recovery_blocker_classification.tsv"
)
D184_PY = (
    BASE
    / "bgs_d184_local_best_dynare_replay_and_recovery_blocker_classification_2026_06_29"
    / "run/d184_pydsge_true_vs_local_best.tsv"
)
D184_DYNARE = (
    BASE
    / "bgs_d184_local_best_dynare_replay_and_recovery_blocker_classification_2026_06_29"
    / "run/d184_dynare_true_vs_local_best.tsv"
)

RESULT_JSON = RUN / "d185_known_truth_recovery_geometry_cause_classification_result.json"
GAP_TSV = RUN / "d185_gap_and_component_summary.tsv"
PARAM_TSV = RUN / "d185_parameter_movement_summary.tsv"
PHASE_RESULT = PKG / "d185_phase_result.md"
READOUT = PKG / "senior_pi_readout_d185.md"
GAP_LEDGER = PKG / "d185_gap_ledger_update.md"
NODE_CARD = PKG / "node_cards/d185_node_001_known_truth_recovery_geometry.md"

SHOCK_PARAMS = {"sig_i", "sig_r", "sig_z"}
STRUCTURAL_PARAMS = {"mean_Pi", "phi_pi", "rho", "trend"}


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
    proc = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=str(ROOT),
        check=False,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    return proc.stdout.strip() or "UNKNOWN"


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(
            handle, delimiter="\t", fieldnames=fields, extrasaction="ignore"
        )
        writer.writeheader()
        writer.writerows(rows)


def load_search(path: Path, phase: str, default_nobs: int | None = None) -> pd.DataFrame:
    frame = pd.read_csv(path, sep="\t")
    frame["phase"] = phase
    if "nobs" not in frame.columns:
        if default_nobs is None:
            raise RuntimeError(f"missing nobs in {path}")
        frame["nobs"] = default_nobs
    if "scale" not in frame.columns:
        frame["scale"] = np.nan
    return frame


def component_rows(frames: list[pd.DataFrame]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for frame in frames:
        for _, row in frame.iterrows():
            nobs = int(row["nobs"])
            lprior = float(row["best_minus_true_lprior"])
            llike = float(row["best_minus_true_llike"])
            lprob = float(row["best_minus_true_lprob"])
            prior_share_abs = abs(lprior) / max(abs(lprob), 1e-12)
            like_share_abs = abs(llike) / max(abs(lprob), 1e-12)
            rows.append(
                {
                    "phase": row["phase"],
                    "seed": int(row["seed"]),
                    "nobs": nobs,
                    "scale": "" if pd.isna(row["scale"]) else float(row["scale"]),
                    "best_minus_true_lprior": lprior,
                    "best_minus_true_llike": llike,
                    "best_minus_true_lprob": lprob,
                    "lprior_gap_per_obs": lprior / nobs,
                    "llike_gap_per_obs": llike / nobs,
                    "lprob_gap_per_obs": lprob / nobs,
                    "prior_share_abs_of_lprob_gap": prior_share_abs,
                    "likelihood_share_abs_of_lprob_gap": like_share_abs,
                    "accepted_move_count": int(row["accepted_move_count"]),
                    "evaluations": int(row["evaluations"]),
                }
            )
    return rows


def parameter_rows(frames: list[pd.DataFrame]) -> list[dict[str, Any]]:
    accum: dict[str, list[dict[str, Any]]] = {}
    for frame in frames:
        for _, row in frame.iterrows():
            disp = json.loads(str(row["displacement_json"]))
            for param, info in disp.items():
                accum.setdefault(param, []).append(
                    {
                        "phase": row["phase"],
                        "seed": int(row["seed"]),
                        "relative_change": float(info["relative_change"]),
                        "true_value": float(info["true_value"]),
                        "best_value": float(info["best_value"]),
                    }
                )

    rows: list[dict[str, Any]] = []
    for param, values in sorted(accum.items()):
        arr = np.asarray([v["relative_change"] for v in values], dtype=float)
        sign_consistency = max(np.mean(arr > 0.0), np.mean(arr < 0.0), np.mean(arr == 0.0))
        by_phase: dict[str, list[float]] = {}
        for value in values:
            by_phase.setdefault(str(value["phase"]), []).append(float(value["relative_change"]))
        rows.append(
            {
                "param": param,
                "family": "shock_scale" if param in SHOCK_PARAMS else "structural_or_mean",
                "count": int(arr.size),
                "mean_relative_change": float(np.mean(arr)),
                "median_relative_change": float(np.median(arr)),
                "min_relative_change": float(np.min(arr)),
                "max_relative_change": float(np.max(arr)),
                "mean_abs_relative_change": float(np.mean(np.abs(arr))),
                "positive_count": int(np.sum(arr > 0.0)),
                "negative_count": int(np.sum(arr < 0.0)),
                "zero_count": int(np.sum(arr == 0.0)),
                "sign_consistency_share": float(sign_consistency),
                "d177_mean_relative_change": float(np.mean(by_phase.get("D177", [math.nan]))),
                "d178_mean_relative_change": float(np.mean(by_phase.get("D178", [math.nan]))),
                "d183_mean_relative_change": float(np.mean(by_phase.get("D183", [math.nan]))),
            }
        )
    return rows


def classify(
    gap_rows: list[dict[str, Any]],
    param_rows_: list[dict[str, Any]],
    d184_class: pd.DataFrame,
) -> tuple[str, str, dict[str, Any]]:
    gap_frame = pd.DataFrame(gap_rows)
    by_phase = (
        gap_frame.groupby("phase")
        .agg(
            sample_count=("seed", "count"),
            mean_lprior_gap=("best_minus_true_lprior", "mean"),
            mean_llike_gap=("best_minus_true_llike", "mean"),
            mean_lprob_gap=("best_minus_true_lprob", "mean"),
            mean_llike_gap_per_obs=("llike_gap_per_obs", "mean"),
            mean_lprob_gap_per_obs=("lprob_gap_per_obs", "mean"),
            mean_prior_share_abs=("prior_share_abs_of_lprob_gap", "mean"),
            mean_likelihood_share_abs=("likelihood_share_abs_of_lprob_gap", "mean"),
        )
        .reset_index()
    )
    summary_by_phase = by_phase.to_dict(orient="records")
    prior_share_max = float(gap_frame["prior_share_abs_of_lprob_gap"].max())
    prior_share_mean = float(gap_frame["prior_share_abs_of_lprob_gap"].mean())
    likelihood_share_mean = float(gap_frame["likelihood_share_abs_of_lprob_gap"].mean())
    d177 = by_phase.loc[by_phase["phase"] == "D177"]
    d178 = by_phase.loc[by_phase["phase"] == "D178"]
    d183 = by_phase.loc[by_phase["phase"] == "D183"]
    d178_over_d177 = (
        float(d178["mean_lprob_gap_per_obs"].iloc[0])
        / float(d177["mean_lprob_gap_per_obs"].iloc[0])
        if not d177.empty and not d178.empty
        else math.nan
    )
    d183_over_d177 = (
        float(d183["mean_lprob_gap_per_obs"].iloc[0])
        / float(d177["mean_lprob_gap_per_obs"].iloc[0])
        if not d177.empty and not d183.empty
        else math.nan
    )
    d184_sign_confirmed = bool(d184_class["sign_confirmed"].all())
    d184_local_parity_ok = bool(d184_class["local_parity_ok"].all())
    d184_count = int(len(d184_class))

    nonshock = [r for r in param_rows_ if r["family"] == "structural_or_mean"]
    shock = [r for r in param_rows_ if r["family"] == "shock_scale"]
    nonshock_active = [
        r
        for r in nonshock
        if float(r["mean_abs_relative_change"]) >= 0.005
        and float(r["sign_consistency_share"]) >= 0.75
    ]
    shock_active = [
        r
        for r in shock
        if float(r["mean_abs_relative_change"]) >= 0.005
        and float(r["sign_consistency_share"]) >= 0.75
    ]

    persistent_per_obs = (
        math.isfinite(d178_over_d177)
        and 0.65 <= d178_over_d177 <= 1.35
        and math.isfinite(d183_over_d177)
        and 0.65 <= d183_over_d177 <= 1.35
    )
    likelihood_dominated = prior_share_mean < 0.10 and likelihood_share_mean > 0.90
    cross_implementation_confirmed = d184_count >= 3 and d184_sign_confirmed and d184_local_parity_ok
    structural_movement = len(nonshock_active) >= 2
    shock_only = len(nonshock_active) == 0 and len(shock_active) > 0

    metrics = {
        "summary_by_phase": summary_by_phase,
        "prior_share_abs_mean": prior_share_mean,
        "prior_share_abs_max": prior_share_max,
        "likelihood_share_abs_mean": likelihood_share_mean,
        "d178_over_d177_lprob_per_obs_ratio": d178_over_d177,
        "d183_over_d177_lprob_per_obs_ratio": d183_over_d177,
        "d184_sign_confirmed_count": int(d184_class["sign_confirmed"].sum()),
        "d184_local_parity_ok_count": int(d184_class["local_parity_ok"].sum()),
        "d184_row_count": d184_count,
        "active_nonshock_params": [str(r["param"]) for r in nonshock_active],
        "active_shock_params": [str(r["param"]) for r in shock_active],
        "persistent_per_obs_gap": persistent_per_obs,
        "likelihood_dominated_gap": likelihood_dominated,
        "cross_implementation_confirmed": cross_implementation_confirmed,
        "structural_or_mean_movement_present": structural_movement,
        "shock_only_movement": shock_only,
    }

    if (
        cross_implementation_confirmed
        and likelihood_dominated
        and persistent_per_obs
        and structural_movement
    ):
        classification = "model_surface_or_identification_recovery_blocker_likely"
        explanation = (
            "The recovery failure is cross-implementation, likelihood-dominated, "
            "persistent per observation across the low-amplitude and longer-sample "
            "checks, and not confined to shock-standard-deviation moves. This "
            "points to a model-surface or identification geometry problem on the "
            "current B16 candidate surface, not a pydsge-only bug or a prior-only artifact."
        )
    elif likelihood_dominated and shock_only and not persistent_per_obs:
        classification = "finite_sample_identification_likely"
        explanation = (
            "The local-best movement is likelihood-dominated and mostly shock-scale "
            "movement, while the per-observation gap shrinks materially. That pattern "
            "would be consistent with finite-sample weak identification."
        )
    elif prior_share_mean >= 0.25 or prior_share_max >= 0.35:
        classification = "prior_parameterization_geometry_likely"
        explanation = (
            "The local-best gap has a material prior component, so the next frontier "
            "should isolate prior or transformed-parameter geometry before posterior claims."
        )
    else:
        classification = "classification_inconclusive"
        explanation = (
            "The existing artifacts do not uniquely separate finite-sample, prior, "
            "and model-surface explanations. The next required diagnostic is a named "
            "identification profile around the active nonshock directions."
        )
    return classification, explanation, metrics


def write_text_artifacts(result: dict[str, Any]) -> None:
    classification = result.get("classification", "UNKNOWN")
    explanation = result.get("classification_explanation", "")
    metrics = result.get("metrics", {})
    phase_rows = metrics.get("summary_by_phase", [])
    lines = [
        "# D185 Known-Truth Recovery Geometry Cause Classification Phase Result",
        "",
        "Date: 2026-06-29",
        "",
        f"Verdict: `{classification}`",
        "",
        explanation,
        "",
        "Key evidence:",
    ]
    for row in phase_rows:
        lines.append(
            "- {phase}: mean log-posterior gap per observation `{lprob:.6g}`, "
            "mean likelihood gap per observation `{llike:.6g}`, mean absolute "
            "prior share `{prior:.4g}`.".format(
                phase=row.get("phase"),
                lprob=float(row.get("mean_lprob_gap_per_obs", math.nan)),
                llike=float(row.get("mean_llike_gap_per_obs", math.nan)),
                prior=float(row.get("mean_prior_share_abs", math.nan)),
            )
        )
    lines.extend(
        [
            "",
            "Active non-shock directions: "
            + ", ".join(metrics.get("active_nonshock_params", []) or ["none"]),
            "Active shock-scale directions: "
            + ", ".join(metrics.get("active_shock_params", []) or ["none"]),
            "",
            "D185 is a classifier for the independent synthetic-data blocker. "
            "It does not close publication-grade recovery, posterior validity, "
            "committee submission readiness, final BGS truth, or any paper-error claim.",
        ]
    )
    PHASE_RESULT.write_text("\n".join(lines) + "\n", encoding="utf-8")

    READOUT.write_text(
        "# Senior PI Readout D185\n\n"
        f"D185 verdict: `{classification}`.\n\n"
        f"{explanation}\n\n"
        "Practical implication: the next step should be a bounded identification/profile "
        "diagnostic around the active non-shock directions before posterior MCMC. A "
        "posterior run without this would likely produce a long but ambiguous artifact.\n",
        encoding="utf-8",
    )
    GAP_LEDGER.write_text(
        "# D185 Gap Ledger Update\n\n"
        f"Independent synthetic-data blocker status: still open.\n\n"
        f"D185 classification: `{classification}`.\n\n"
        "The blocker is narrowed from software parity to known-truth recovery geometry. "
        "The next evidence must explain whether the active surface directions are "
        "identification features of the selected candidate or symptoms of a model-design "
        "surface mismatch.\n",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "# D185 Node 001: Known-Truth Recovery Geometry\n\n"
        "Hypothesis: the current B16 candidate surface has local likelihood geometry "
        "that favors nearby non-shock and shock-scale movements away from the generating "
        "vector on accepted synthetic paths.\n\n"
        f"Verdict: `{classification}`.\n\n"
        f"Evidence: `{rel(RESULT_JSON)}`.\n",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D185",
        "objective": "classify cause of BGS synthetic known-truth local recovery geometry",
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
            "question": "Which explanation best fits D177-D184 known-truth recovery failures?",
            "baseline_or_comparator": "D177/D178/D183 pydsge local search plus D184 Dynare replay of D183 local best points",
            "promotion_criterion": "classification only; no committee-ready recovery claim",
            "veto_diagnostics": [
                "missing upstream tables",
                "unparseable displacement JSON",
                "D184 cross-implementation confirmation absent",
            ],
            "explanatory_only": [
                "per-observation local-best gaps",
                "parameter movement summaries",
                "prior-vs-likelihood gap shares",
            ],
        },
    }
    try:
        required = [D177_SEARCH, D178_SEARCH, D183_SEARCH, D184_CLASS, D184_PY, D184_DYNARE]
        missing = [path for path in required if not path.exists()]
        if missing:
            result["classification"] = "classification_blocked_missing_inputs"
            result["missing"] = [rel(path) for path in missing]
            return 1

        d177 = load_search(D177_SEARCH, "D177", default_nobs=186)
        d178 = load_search(D178_SEARCH, "D178")
        d183 = load_search(D183_SEARCH, "D183")
        d184_class = pd.read_csv(D184_CLASS, sep="\t")
        d184_py = pd.read_csv(D184_PY, sep="\t")
        d184_dynare = pd.read_csv(D184_DYNARE, sep="\t")

        gaps = component_rows([d177, d178, d183])
        params = parameter_rows([d177, d178, d183])
        write_tsv(
            GAP_TSV,
            gaps,
            [
                "phase",
                "seed",
                "nobs",
                "scale",
                "best_minus_true_lprior",
                "best_minus_true_llike",
                "best_minus_true_lprob",
                "lprior_gap_per_obs",
                "llike_gap_per_obs",
                "lprob_gap_per_obs",
                "prior_share_abs_of_lprob_gap",
                "likelihood_share_abs_of_lprob_gap",
                "accepted_move_count",
                "evaluations",
            ],
        )
        write_tsv(
            PARAM_TSV,
            params,
            [
                "param",
                "family",
                "count",
                "mean_relative_change",
                "median_relative_change",
                "min_relative_change",
                "max_relative_change",
                "mean_abs_relative_change",
                "positive_count",
                "negative_count",
                "zero_count",
                "sign_consistency_share",
                "d177_mean_relative_change",
                "d178_mean_relative_change",
                "d183_mean_relative_change",
            ],
        )

        classification, explanation, metrics = classify(gaps, params, d184_class)
        result.update(
            {
                "classification": classification,
                "classification_explanation": explanation,
                "metrics": metrics,
                "d184_pydsge_rows": d184_py.to_dict(orient="records"),
                "d184_dynare_rows": d184_dynare.to_dict(orient="records"),
                "artifacts": {
                    "gap_and_component_summary": rel(GAP_TSV),
                    "parameter_movement_summary": rel(PARAM_TSV),
                    "phase_result": rel(PHASE_RESULT),
                    "senior_pi_readout": rel(READOUT),
                    "gap_ledger": rel(GAP_LEDGER),
                    "node_card": rel(NODE_CARD),
                },
                "hashes": {
                    "d177_search_sha256": sha256(D177_SEARCH),
                    "d178_search_sha256": sha256(D178_SEARCH),
                    "d183_search_sha256": sha256(D183_SEARCH),
                    "d184_class_sha256": sha256(D184_CLASS),
                    "d184_pydsge_sha256": sha256(D184_PY),
                    "d184_dynare_sha256": sha256(D184_DYNARE),
                },
                "next_recommended_protocol": {
                    "name": "bounded_identification_profile_before_posterior",
                    "rationale": "D185 indicates local recovery geometry is not a pydsge-only or prior-only artifact.",
                    "profile_directions": metrics.get("active_nonshock_params", [])
                    + metrics.get("active_shock_params", []),
                    "nonclaim": "profile diagnostics do not by themselves prove posterior recovery or paper replication",
                },
            }
        )
        return 0 if not classification.startswith("classification_blocked") else 1
    except Exception as exc:  # noqa: BLE001
        result["classification"] = "classification_blocked_exception"
        result["error_type"] = type(exc).__name__
        result["error"] = str(exc)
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
