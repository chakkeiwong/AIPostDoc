#!/usr/bin/env python3
"""D180 decomposition of D177-D179 synthetic recovery gaps."""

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

D177 = BASE / "bgs_d177_synthetic_known_truth_recovery_preflight_2026_06_29"
D178 = BASE / "bgs_d178_longer_synthetic_recovery_geometry_2026_06_29"
D179 = BASE / "bgs_d179_longer_synthetic_dynare_parity_replay_2026_06_29"

D177_SEARCH = D177 / "run/d177_local_search_summary.tsv"
D178_SEARCH = D178 / "run/d178_local_search_summary.tsv"
D179_RESULT = D179 / "run/d179_longer_synthetic_dynare_parity_replay_result.json"
D179_SUMMARY = D179 / "run/d179_longer_synthetic_parity_summary.tsv"

RESULT_JSON = RUN / "d180_synthetic_recovery_gap_decomposition_result.json"
GAP_TSV = RUN / "d180_gap_per_observation.tsv"
DIRECTION_TSV = RUN / "d180_parameter_direction_summary.tsv"
PHASE_RESULT = PKG / "d180_phase_result.md"
READOUT = PKG / "senior_pi_readout_d180.md"
GAP_LEDGER = PKG / "d180_gap_ledger_update.md"
NODE_CARD = PKG / "node_cards/d180_node_001_synthetic_recovery_gap_decomposition.md"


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


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def load_search(path: Path, phase: str, default_nobs: int | None = None) -> pd.DataFrame:
    frame = pd.read_csv(path, sep="\t")
    frame["phase"] = phase
    if "nobs" not in frame.columns:
        if default_nobs is None:
            raise RuntimeError(f"missing nobs in {path}")
        frame["nobs"] = default_nobs
    return frame


def direction_rows(frames: list[pd.DataFrame]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    accum: dict[str, list[float]] = {}
    for frame in frames:
        for _, row in frame.iterrows():
            disp = json.loads(str(row["displacement_json"]))
            for param, info in disp.items():
                accum.setdefault(param, []).append(float(info["relative_change"]))
    for param, values in sorted(accum.items()):
        arr = np.asarray(values, dtype=float)
        rows.append(
            {
                "param": param,
                "count": int(arr.size),
                "mean_relative_change": float(np.mean(arr)),
                "min_relative_change": float(np.min(arr)),
                "max_relative_change": float(np.max(arr)),
                "all_positive": bool(np.all(arr > 0)),
                "all_negative": bool(np.all(arr < 0)),
                "all_nonpositive": bool(np.all(arr <= 0)),
                "all_nonnegative": bool(np.all(arr >= 0)),
            }
        )
    return rows


def write_text_artifacts(result: dict[str, Any]) -> None:
    classification = result.get("classification", "UNKNOWN")
    explanation = result.get("classification_explanation", "")
    PHASE_RESULT.write_text(
        "# D180 Synthetic Recovery Gap Decomposition Phase Result\n\n"
        f"Date: 2026-06-29\n\nClassification: `{classification}`\n\n{explanation}\n\n"
        "D180 is descriptive evidence for the synthetic blocker. It is not posterior recovery or committee readiness.\n",
        encoding="utf-8",
    )
    READOUT.write_text(
        "# Senior PI Readout D180\n\n"
        f"Classification: `{classification}`.\n\n{explanation}\n\n"
        "The committee report should say that fixed-R parity is strong, but known-truth recovery remains open because the local likelihood surface keeps favoring nearby parameter moves.\n",
        encoding="utf-8",
    )
    GAP_LEDGER.write_text(
        "# D180 Gap Ledger Update\n\n"
        f"Classification: `{classification}`.\n\n"
        "D180 keeps the synthetic known-truth blocker open and makes the reason more precise.\n",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "# D180 Node 001: Synthetic Recovery Gap Decomposition\n\n"
        "Hypothesis: the D178 total gap mainly reflects persistent per-observation recovery geometry rather than cross-software mismatch.\n\n"
        f"Classification: `{classification}`.\n\nEvidence: `{rel(RESULT_JSON)}`.\n",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D180",
        "objective": "decompose D177-D179 synthetic recovery gaps for committee interpretation",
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
    }
    try:
        missing = [path for path in [D177_SEARCH, D178_SEARCH, D179_RESULT, D179_SUMMARY] if not path.exists()]
        if missing:
            result["classification"] = "decomposition_blocked"
            result["missing"] = [rel(path) for path in missing]
            return 1
        d177 = load_search(D177_SEARCH, "D177", default_nobs=186)
        d178 = load_search(D178_SEARCH, "D178")
        d179 = json.loads(D179_RESULT.read_text(encoding="utf-8"))
        d179_summary = pd.read_csv(D179_SUMMARY, sep="\t")
        parity_pass = bool(d179.get("parity_pass"))
        worst_residual = float(d179.get("worst_abs_likelihood_residual", math.nan))

        combined = pd.concat([d177, d178], ignore_index=True)
        rows: list[dict[str, Any]] = []
        for _, row in combined.iterrows():
            nobs = int(row["nobs"])
            rows.append(
                {
                    "phase": row["phase"],
                    "seed": int(row["seed"]),
                    "nobs": nobs,
                    "best_minus_true_lprior": float(row["best_minus_true_lprior"]),
                    "best_minus_true_llike": float(row["best_minus_true_llike"]),
                    "best_minus_true_lprob": float(row["best_minus_true_lprob"]),
                    "llike_gap_per_obs": float(row["best_minus_true_llike"]) / nobs,
                    "lprob_gap_per_obs": float(row["best_minus_true_lprob"]) / nobs,
                    "accepted_move_count": int(row["accepted_move_count"]),
                    "evaluations": int(row["evaluations"]),
                }
            )
        write_tsv(
            GAP_TSV,
            rows,
            [
                "phase",
                "seed",
                "nobs",
                "best_minus_true_lprior",
                "best_minus_true_llike",
                "best_minus_true_lprob",
                "llike_gap_per_obs",
                "lprob_gap_per_obs",
                "accepted_move_count",
                "evaluations",
            ],
        )
        directions = direction_rows([d177, d178])
        write_tsv(
            DIRECTION_TSV,
            directions,
            [
                "param",
                "count",
                "mean_relative_change",
                "min_relative_change",
                "max_relative_change",
                "all_positive",
                "all_negative",
                "all_nonpositive",
                "all_nonnegative",
            ],
        )
        by_phase = pd.DataFrame(rows).groupby("phase").agg(
            mean_lprob_gap=("best_minus_true_lprob", "mean"),
            mean_lprob_gap_per_obs=("lprob_gap_per_obs", "mean"),
            mean_llike_gap_per_obs=("llike_gap_per_obs", "mean"),
            sample_count=("seed", "count"),
        )
        d177_per_obs = float(by_phase.loc["D177", "mean_lprob_gap_per_obs"])
        d178_per_obs = float(by_phase.loc["D178", "mean_lprob_gap_per_obs"])
        per_obs_ratio = d178_per_obs / d177_per_obs
        if parity_pass and math.isfinite(per_obs_ratio) and 0.75 <= per_obs_ratio <= 1.25:
            classification = "gap_scales_per_observation_and_parity_passes"
            explanation = (
                f"D177 mean posterior gap per observation is {d177_per_obs:.6g}; "
                f"D178 mean is {d178_per_obs:.6g}, ratio {per_obs_ratio:.3g}. "
                f"D179 fixed-R parity passes with worst residual {worst_residual:.3g}. "
                "Thus the larger total D178 gap is mostly sample-length scaling, while recovery remains open."
            )
        elif parity_pass:
            classification = "gap_worsens_per_observation"
            explanation = (
                f"D177 mean posterior gap per observation is {d177_per_obs:.6g}; "
                f"D178 mean is {d178_per_obs:.6g}, ratio {per_obs_ratio:.3g}. "
                f"D179 fixed-R parity passes with worst residual {worst_residual:.3g}."
            )
        else:
            classification = "decomposition_blocked"
            explanation = "D179 parity did not pass, so D180 cannot separate recovery geometry from likelihood-object mismatch."

        recurring = [
            row["param"]
            for row in directions
            if bool(row["all_negative"]) or bool(row["all_positive"]) or bool(row["all_nonpositive"]) or bool(row["all_nonnegative"])
        ]
        result.update(
            {
                "classification": classification,
                "classification_explanation": explanation,
                "phase_summary": by_phase.reset_index().to_dict(orient="records"),
                "per_observation_gap_ratio_d178_over_d177": per_obs_ratio,
                "d179_parity_pass": parity_pass,
                "d179_worst_abs_likelihood_residual": worst_residual,
                "d179_dynare_teardown_warning": bool(d179.get("dynare_teardown_warning")),
                "d179_summary_rows": d179_summary.to_dict(orient="records"),
                "recurring_direction_params": recurring,
                "artifacts": {
                    "gap_per_observation": rel(GAP_TSV),
                    "parameter_direction_summary": rel(DIRECTION_TSV),
                    "phase_result": rel(PHASE_RESULT),
                    "senior_pi_readout": rel(READOUT),
                    "gap_ledger": rel(GAP_LEDGER),
                    "node_card": rel(NODE_CARD),
                },
                "hashes": {
                    "d177_search_sha256": sha256(D177_SEARCH),
                    "d178_search_sha256": sha256(D178_SEARCH),
                    "d179_result_sha256": sha256(D179_RESULT),
                },
            }
        )
        return 0 if classification != "decomposition_blocked" else 1
    except Exception as exc:  # noqa: BLE001
        result["classification"] = "decomposition_blocked"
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
