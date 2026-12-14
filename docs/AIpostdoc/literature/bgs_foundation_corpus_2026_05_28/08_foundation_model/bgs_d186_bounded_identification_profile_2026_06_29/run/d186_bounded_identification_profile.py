#!/usr/bin/env python3
"""D186 bounded identification profiles for the BGS synthetic recovery blocker."""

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

D183 = BASE / "bgs_d183_intermediate_amplitude_recovery_and_dynare_parity_2026_06_29"
D185 = BASE / "bgs_d185_known_truth_recovery_geometry_cause_classification_2026_06_29"
D183_SCRIPT = D183 / "run/d183_intermediate_amplitude_recovery_and_dynare_parity.py"
D183_SEARCH = D183 / "run/d183_local_search_summary.tsv"
D185_RESULT = D185 / "run/d185_known_truth_recovery_geometry_cause_classification_result.json"

RESULT_JSON = RUN / "d186_bounded_identification_profile_result.json"
PROFILE_TSV = RUN / "d186_direction_profile_grid.tsv"
DIRECTION_TSV = RUN / "d186_direction_classification.tsv"
PHASE_RESULT = PKG / "d186_phase_result.md"
READOUT = PKG / "senior_pi_readout_d186.md"
GAP_LEDGER = PKG / "d186_gap_ledger_update.md"
NODE_CARD = PKG / "node_cards/d186_node_001_bounded_identification_profile.md"

PROFILE_LAMBDAS = [-0.5, -0.25, 0.0, 0.25, 0.5, 0.75, 1.0, 1.25, 1.5, 2.0]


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


def vector_along_direction(
    true_raw: np.ndarray,
    prior_names: list[str],
    param: str,
    true_value: float,
    best_value: float,
    lam: float,
    d183: Any,
) -> np.ndarray:
    raw = true_raw.copy()
    idx = prior_names.index(param)
    raw[idx] = true_value + lam * (best_value - true_value)
    d183.support_adjust(raw, prior_names, idx)
    return raw


def classify_direction(rows: list[dict[str, Any]]) -> dict[str, Any]:
    finite = [row for row in rows if bool(row["finite"])]
    seed = int(rows[0]["seed"])
    param = str(rows[0]["param"])
    if not finite:
        return {
            "seed": seed,
            "param": param,
            "classification": "blocked_nonfinite_profile",
            "finite_count": 0,
            "best_lambda": math.nan,
            "best_delta_lprob": math.nan,
            "local_best_lambda_delta_lprob": math.nan,
            "true_lambda_delta_lprob": 0.0,
            "endpoint_pressure": False,
            "interior_improvement": False,
            "flat_near_true": False,
        }

    best = max(finite, key=lambda row: float(row["delta_lprob_from_true"]))
    lambda_to_delta = {float(row["lambda"]): float(row["delta_lprob_from_true"]) for row in finite}
    best_lambda = float(best["lambda"])
    best_delta = float(best["delta_lprob_from_true"])
    local_delta = lambda_to_delta.get(1.0, math.nan)
    near_true = [abs(lambda_to_delta.get(lam, math.nan)) for lam in [-0.25, 0.25]]
    finite_near_true = [value for value in near_true if math.isfinite(value)]
    flat_near_true = bool(finite_near_true and max(finite_near_true) < 0.25)
    endpoint_pressure = best_lambda in {PROFILE_LAMBDAS[0], PROFILE_LAMBDAS[-1]}
    interior_improvement = best_delta > 0.5 and not endpoint_pressure
    if endpoint_pressure and best_delta > 0.5:
        classification = "endpoint_pressure"
    elif interior_improvement:
        classification = "smooth_interior_improvement"
    elif flat_near_true and best_delta < 0.5:
        classification = "weak_or_flat_direction"
    else:
        classification = "mixed_or_small_profile"
    return {
        "seed": seed,
        "param": param,
        "classification": classification,
        "finite_count": len(finite),
        "best_lambda": best_lambda,
        "best_delta_lprob": best_delta,
        "best_delta_llike": float(best["delta_llike_from_true"]),
        "best_delta_lprior": float(best["delta_lprior_from_true"]),
        "local_best_lambda_delta_lprob": local_delta,
        "true_lambda_delta_lprob": lambda_to_delta.get(0.0, math.nan),
        "endpoint_pressure": endpoint_pressure,
        "interior_improvement": interior_improvement,
        "flat_near_true": flat_near_true,
    }


def aggregate_verdict(direction_rows: list[dict[str, Any]]) -> tuple[str, str]:
    classes = [str(row["classification"]) for row in direction_rows]
    endpoint_count = classes.count("endpoint_pressure")
    interior_count = classes.count("smooth_interior_improvement")
    blocked_count = classes.count("blocked_nonfinite_profile")
    if blocked_count > len(classes) // 2:
        return (
            "profile_blocked_by_nonfinite_evaluations",
            "More than half of the direction profiles were non-finite, so D186 cannot classify the recovery geometry.",
        )
    if endpoint_count >= max(3, len(classes) // 3):
        return (
            "bounded_profile_endpoint_pressure",
            "Many active-direction profiles keep improving at the edge of the bounded grid. This suggests that the D183 local-best coordinate search did not exhaust the recovery geometry and that a wider or source-constrained model-surface review is needed before posterior claims.",
        )
    if interior_count >= max(3, len(classes) // 3):
        return (
            "bounded_profile_smooth_identification_ridge",
            "Many active-direction profiles show smooth interior improvements away from the generating vector. This supports an identification-geometry interpretation and calls for a formal profile/identification protocol before posterior MCMC.",
        )
    return (
        "bounded_profile_mixed_geometry",
        "The active-direction profiles are mixed. D186 narrows the problem but does not justify a publication-grade posterior run without a follow-up bundled profile or source-backed model-surface review.",
    )


def write_text_artifacts(result: dict[str, Any]) -> None:
    verdict = result.get("verdict", "UNKNOWN")
    explanation = result.get("verdict_explanation", "")
    counts = result.get("direction_class_counts", {})
    PHASE_RESULT.write_text(
        "# D186 Bounded Identification Profile Phase Result\n\n"
        "Date: 2026-06-29\n\n"
        f"Verdict: `{verdict}`\n\n"
        f"{explanation}\n\n"
        f"Direction class counts: `{json.dumps(counts, sort_keys=True)}`.\n\n"
        "D186 is a bounded identification diagnostic. It does not close synthetic "
        "known-truth recovery, posterior validity, committee submission readiness, "
        "final BGS truth, or any paper-error claim.\n",
        encoding="utf-8",
    )
    READOUT.write_text(
        "# Senior PI Readout D186\n\n"
        f"D186 verdict: `{verdict}`.\n\n"
        f"{explanation}\n\n"
        "Practical implication: do not launch publication-grade posterior work yet. "
        "The next step should either widen/profile the active surface under source "
        "constraints or inspect whether the current restricted candidate surface is "
        "missing a model feature needed for known-truth recovery.\n",
        encoding="utf-8",
    )
    GAP_LEDGER.write_text(
        "# D186 Gap Ledger Update\n\n"
        f"Independent synthetic-data blocker status: still open.\n\nD186 verdict: `{verdict}`.\n\n"
        "The blocker is now a profiled recovery-geometry problem rather than a pydsge-Dynare parity problem.\n",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "# D186 Node 001: Bounded Identification Profile\n\n"
        "Hypothesis: the D185 active directions reveal whether the synthetic recovery blocker is a ridge, endpoint pressure, or mixed geometry.\n\n"
        f"Verdict: `{verdict}`.\n\nEvidence: `{rel(RESULT_JSON)}`.\n",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    RUN.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D186",
        "objective": "bounded profile of D185 active known-truth recovery directions",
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
            "question": "Do D185 active directions show ridge, endpoint pressure, or mixed recovery geometry?",
            "baseline_or_comparator": "D183 generating vector and D183 local-best displacement on scale-0.15 samples",
            "primary_diagnostic": "one-dimensional profiles along active D185 directions",
            "promotion_criterion": "diagnostic classification only",
        },
    }
    profile_rows: list[dict[str, Any]] = []
    direction_rows: list[dict[str, Any]] = []
    try:
        missing = [path for path in [D183_SCRIPT, D183_SEARCH, D185_RESULT] if not path.exists()]
        if missing:
            result["verdict"] = "D186_BLOCKED_MISSING_INPUTS"
            result["missing"] = [rel(path) for path in missing]
            return 1

        d185_result = json.loads(D185_RESULT.read_text(encoding="utf-8"))
        active_params = list(d185_result["metrics"]["active_nonshock_params"]) + list(
            d185_result["metrics"]["active_shock_params"]
        )
        d183_module = load_module(D183_SCRIPT, "d186_d183_bridge")
        d139a = d183_module.load_module(d183_module.D139A_SCRIPT, "d186_d139a_bridge")
        samples = {int(row["seed"]): row for row in d183_module.accepted_d182_samples()}
        search = pd.read_csv(D183_SEARCH, sep="\t")

        for _, search_row in search.iterrows():
            seed = int(search_row["seed"])
            if seed not in samples:
                continue
            sample = samples[seed]
            mod, _loaded, prior_names, raw_true = d183_module.setup_model_for_sample(
                d139a, Path(sample["npz_path"])
            )
            true_eval = d183_module.evaluate(mod, raw_true)
            if not true_eval["finite"]:
                raise RuntimeError(f"true vector non-finite for seed {seed}: {true_eval}")
            displacement = json.loads(str(search_row["displacement_json"]))
            for param in active_params:
                if param not in prior_names or param not in displacement:
                    continue
                true_value = float(displacement[param]["true_value"])
                best_value = float(displacement[param]["best_value"])
                rows_for_direction: list[dict[str, Any]] = []
                for lam in PROFILE_LAMBDAS:
                    raw = vector_along_direction(
                        raw_true, prior_names, param, true_value, best_value, lam, d183_module
                    )
                    ev = d183_module.evaluate(mod, raw)
                    row = {
                        "seed": seed,
                        "nobs": int(sample["nobs"]),
                        "scale": float(sample["scale"]),
                        "param": param,
                        "lambda": lam,
                        "true_value": true_value,
                        "local_best_value": best_value,
                        "profile_value": float(raw[prior_names.index(param)]),
                        "lprior": ev["lprior"],
                        "llike": ev["llike"],
                        "lprob": ev["lprob"],
                        "delta_lprior_from_true": ev["lprior"] - true_eval["lprior"] if ev["finite"] else math.nan,
                        "delta_llike_from_true": ev["llike"] - true_eval["llike"] if ev["finite"] else math.nan,
                        "delta_lprob_from_true": ev["lprob"] - true_eval["lprob"] if ev["finite"] else math.nan,
                        "finite": ev["finite"],
                        "error": ev.get("error", ""),
                    }
                    rows_for_direction.append(row)
                    profile_rows.append(row)
                direction_rows.append(classify_direction(rows_for_direction))

        write_tsv(
            PROFILE_TSV,
            profile_rows,
            [
                "seed",
                "nobs",
                "scale",
                "param",
                "lambda",
                "true_value",
                "local_best_value",
                "profile_value",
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
            DIRECTION_TSV,
            direction_rows,
            [
                "seed",
                "param",
                "classification",
                "finite_count",
                "best_lambda",
                "best_delta_lprob",
                "best_delta_llike",
                "best_delta_lprior",
                "local_best_lambda_delta_lprob",
                "true_lambda_delta_lprob",
                "endpoint_pressure",
                "interior_improvement",
                "flat_near_true",
            ],
        )

        class_counts: dict[str, int] = {}
        for row in direction_rows:
            class_counts[str(row["classification"])] = class_counts.get(str(row["classification"]), 0) + 1
        verdict, explanation = aggregate_verdict(direction_rows)
        result.update(
            {
                "verdict": verdict,
                "verdict_explanation": explanation,
                "active_params": active_params,
                "direction_class_counts": class_counts,
                "direction_rows": direction_rows,
                "profile_row_count": len(profile_rows),
                "direction_row_count": len(direction_rows),
                "artifacts": {
                    "profile_grid": rel(PROFILE_TSV),
                    "direction_classification": rel(DIRECTION_TSV),
                    "phase_result": rel(PHASE_RESULT),
                    "senior_pi_readout": rel(READOUT),
                    "gap_ledger": rel(GAP_LEDGER),
                    "node_card": rel(NODE_CARD),
                },
                "hashes": {
                    "d183_search_sha256": sha256(D183_SEARCH),
                    "d185_result_sha256": sha256(D185_RESULT),
                },
            }
        )
        return 0 if not verdict.startswith("D186_BLOCKED") else 1
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D186_BLOCKED_EXCEPTION"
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
