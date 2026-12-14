#!/usr/bin/env python3
"""D188 wider source-constrained profile for BGS endpoint-pressure directions."""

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
D187 = BASE / "bgs_d187_source_constrained_recovery_geometry_audit_2026_06_29"
D183_SCRIPT = D183 / "run/d183_intermediate_amplitude_recovery_and_dynare_parity.py"
D183_SEARCH = D183 / "run/d183_local_search_summary.tsv"
D187_RESULT = D187 / "run/d187_source_constrained_recovery_geometry_audit_result.json"

RESULT_JSON = RUN / "d188_wider_source_constrained_profile_result.json"
PROFILE_TSV = RUN / "d188_profile_grid.tsv"
SUMMARY_TSV = RUN / "d188_direction_summary.tsv"
PHASE_RESULT = PKG / "d188_phase_result.md"
READOUT = PKG / "senior_pi_readout_d188.md"
GAP_LEDGER = PKG / "d188_gap_ledger_update.md"
NODE_CARD = PKG / "node_cards/d188_node_001_wider_profile.md"

SHOCK_PARAMS = {"sig_i", "sig_r", "sig_z"}
SHOCK_MULTS = [0.1, 0.2, 0.3, 0.4, 0.5, 0.65, 0.8, 1.0, 1.25, 1.5, 2.0, 3.0, 4.0]
PHI_PI_MULTS = [0.75, 0.85, 0.9, 0.95, 1.0, 1.05, 1.1, 1.15, 1.2, 1.3, 1.5, 1.75, 2.0]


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


def choose_grid(param: str) -> list[float]:
    return SHOCK_MULTS if param in SHOCK_PARAMS else PHI_PI_MULTS


def raw_profile_value(
    raw_true: np.ndarray,
    prior_names: list[str],
    param: str,
    multiplier: float,
) -> np.ndarray:
    raw = raw_true.copy()
    idx = prior_names.index(param)
    true_value = float(raw_true[idx])
    raw[idx] = true_value * multiplier
    if param in SHOCK_PARAMS:
        raw[idx] = max(raw[idx], 1e-6)
    else:
        raw[idx] = min(max(raw[idx], 1.0), 3.0)
    return raw


def raw_local_best(raw_true: np.ndarray, prior_names: list[str], displacement_json: str, param: str) -> np.ndarray:
    raw = raw_true.copy()
    displacement = json.loads(displacement_json)
    if param in displacement and param in prior_names:
        raw[prior_names.index(param)] = float(displacement[param]["best_value"])
    return raw


def write_text_artifacts(result: dict[str, Any]) -> None:
    verdict = result.get("verdict", "UNKNOWN")
    explanation = result.get("verdict_explanation", "")
    PHASE_RESULT.write_text(
        "# D188 Wider Source-Constrained Profile Phase Result\n\n"
        "Date: 2026-06-29\n\n"
        f"Verdict: `{verdict}`\n\n"
        f"{explanation}\n\n"
        "D188 is a profile diagnostic. It does not close publication-grade known-truth recovery, posterior validity, committee readiness, final BGS truth, or any paper-error claim.\n",
        encoding="utf-8",
    )
    READOUT.write_text(
        "# Senior PI Readout D188\n\n"
        f"D188 verdict: `{verdict}`.\n\n"
        f"{explanation}\n\n"
        "Practical implication: the active directions still need a source-constrained explanation. The profile tells us whether the edge pressure is a local search artifact or a boundary-seeking recovery surface.\n",
        encoding="utf-8",
    )
    GAP_LEDGER.write_text(
        "# D188 Gap Ledger Update\n\n"
        f"Independent synthetic-data blocker status: still open.\n\nD188 verdict: `{verdict}`.\n\n"
        "The blocker remains a recovery-geometry problem after source-constrained widening.\n",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "# D188 Node 001: Wider Recovery Profile\n\n"
        "Hypothesis: the D186 endpoint-pressure directions either have a finite interior optimum or continue toward a boundary in the wider grid.\n\n"
        f"Verdict: `{verdict}`.\n\nEvidence: `{rel(RESULT_JSON)}`.\n",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    RUN.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D188",
        "objective": "wider source-constrained profile of endpoint-pressure directions",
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
            "question": "Do the D186 endpoint-pressure directions peak inside a wider grid or keep pressing toward support boundaries?",
            "baseline_or_comparator": "nominal truth, local-best point, and a wider bounded grid on D183 accepted scale-0.15 samples",
            "primary_diagnostic": "fixed-R pydsge likelihood/prior/posterior profiles",
            "promotion_criterion": "diagnostic classification only",
        },
    }
    profile_rows: list[dict[str, Any]] = []
    summary_rows: list[dict[str, Any]] = []
    try:
        missing = [path for path in [D183_SCRIPT, D183_SEARCH, D187_RESULT] if not path.exists()]
        if missing:
            result["verdict"] = "D188_BLOCKED_MISSING_INPUTS"
            result["missing"] = [rel(path) for path in missing]
            return 1
        d183 = load_module(D183_SCRIPT, "d188_d183_bridge")
        d139a = d183.load_module(d183.D139A_SCRIPT, "d188_d139a_bridge")
        samples = {int(row["seed"]): row for row in d183.accepted_d182_samples()}
        search = pd.read_csv(D183_SEARCH, sep="\t")

        for _, search_row in search.iterrows():
            seed = int(search_row["seed"])
            if seed not in samples:
                continue
            sample = samples[seed]
            mod, _loaded, prior_names, raw_true = d183.setup_model_for_sample(
                d139a, Path(sample["npz_path"])
            )
            true_eval = d183.evaluate(mod, raw_true)
            local_best_rows: dict[str, dict[str, Any]] = {}
            displacement = str(search_row["displacement_json"])
            for param in sorted(SHOCK_PARAMS | {"phi_pi"}):
                if param not in prior_names:
                    continue
                grid = choose_grid(param)
                best_row: dict[str, Any] | None = None
                grid_rows: list[dict[str, Any]] = []
                raw_best = raw_local_best(raw_true, prior_names, displacement, param)
                local_best_eval = d183.evaluate(mod, raw_best)
                for mult in grid:
                    raw = raw_profile_value(raw_true, prior_names, param, mult)
                    ev = d183.evaluate(mod, raw)
                    row = {
                        "seed": seed,
                        "nobs": int(sample["nobs"]),
                        "scale": float(sample["scale"]),
                        "param": param,
                        "multiplier": float(mult),
                        "profile_value": float(raw[prior_names.index(param)]),
                        "lprior": ev["lprior"],
                        "llike": ev["llike"],
                        "lprob": ev["lprob"],
                        "delta_lprior_from_true": ev["lprior"] - true_eval["lprior"] if ev["finite"] else math.nan,
                        "delta_llike_from_true": ev["llike"] - true_eval["llike"] if ev["finite"] else math.nan,
                        "delta_lprob_from_true": ev["lprob"] - true_eval["lprob"] if ev["finite"] else math.nan,
                        "delta_lprob_from_local_best": ev["lprob"] - local_best_eval["lprob"] if ev["finite"] else math.nan,
                        "finite": ev["finite"],
                        "error": ev.get("error", ""),
                    }
                    grid_rows.append(row)
                    profile_rows.append(row)
                    if ev["finite"] and (best_row is None or float(row["lprob"]) > float(best_row["lprob"])):
                        best_row = row

                finite_rows = [row for row in grid_rows if bool(row["finite"])]
                if not finite_rows:
                    summary_rows.append(
                        {
                            "seed": seed,
                            "param": param,
                            "classification": "profile_blocked_nonfinite",
                            "finite_count": 0,
                            "best_multiplier": math.nan,
                            "best_lprob": math.nan,
                            "nominal_lprob": float(true_eval["lprob"]),
                            "local_best_lprob": float(local_best_eval["lprob"]),
                            "best_minus_local_best_lprob": math.nan,
                            "best_minus_true_lprob": math.nan,
                            "best_at_boundary": False,
                        }
                    )
                    continue

                best_row = max(finite_rows, key=lambda row: float(row["lprob"]))
                best_index = finite_rows.index(best_row)
                best_at_boundary = best_index == 0 or best_index == len(finite_rows) - 1
                if best_index == 0:
                    classification = "lower_boundary_pressure"
                elif best_index == len(finite_rows) - 1:
                    classification = "upper_boundary_pressure"
                else:
                    classification = "interior_peak"
                summary_rows.append(
                    {
                        "seed": seed,
                        "param": param,
                        "classification": classification,
                        "finite_count": len(finite_rows),
                        "best_multiplier": float(best_row["multiplier"]),
                        "best_lprob": float(best_row["lprob"]),
                        "nominal_lprob": float(true_eval["lprob"]),
                        "local_best_lprob": float(local_best_eval["lprob"]),
                        "best_minus_local_best_lprob": float(best_row["lprob"] - local_best_eval["lprob"]),
                        "best_minus_true_lprob": float(best_row["lprob"] - true_eval["lprob"]),
                        "best_at_boundary": best_at_boundary,
                    }
                )

        write_tsv(
            PROFILE_TSV,
            profile_rows,
            [
                "seed",
                "nobs",
                "scale",
                "param",
                "multiplier",
                "profile_value",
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
                "param",
                "classification",
                "finite_count",
                "best_multiplier",
                "best_lprob",
                "nominal_lprob",
                "local_best_lprob",
                "best_minus_local_best_lprob",
                "best_minus_true_lprob",
                "best_at_boundary",
            ],
        )
        class_counts: dict[str, int] = {}
        for row in summary_rows:
            class_counts[str(row["classification"])] = class_counts.get(str(row["classification"]), 0) + 1
        boundary_count = sum(1 for row in summary_rows if bool(row["best_at_boundary"]))
        if boundary_count >= 9:
            verdict = "wider_profile_boundary_pressure_persists"
            explanation = (
                f"Nine or more of the twelve seed-by-parameter profiles still peak at a grid boundary. "
                "The active directions do not show a clean interior optimum even after widening, so the recovery surface remains boundary-seeking."
            )
        elif class_counts.get("interior_peak", 0) >= 6:
            verdict = "wider_profile_interior_optima_found"
            explanation = (
                "Several widened profiles now peak in the interior. That would mean the earlier D186 edge pressure was just an undersized grid."
            )
        else:
            verdict = "wider_profile_mixed_geometry"
            explanation = (
                "The widened profiles are mixed. The committee blocker remains a genuine recovery-geometry problem, but the exact boundary shape is still unresolved."
            )
        result.update(
            {
                "verdict": verdict,
                "verdict_explanation": explanation,
                "direction_class_counts": class_counts,
                "boundary_count": boundary_count,
                "summary_rows": summary_rows,
                "profile_row_count": len(profile_rows),
                "artifacts": {
                    "profile_grid": rel(PROFILE_TSV),
                    "direction_summary": rel(SUMMARY_TSV),
                    "phase_result": rel(PHASE_RESULT),
                    "senior_pi_readout": rel(READOUT),
                    "gap_ledger": rel(GAP_LEDGER),
                    "node_card": rel(NODE_CARD),
                },
                "hashes": {
                    "d183_search_sha256": sha256(D183_SEARCH),
                    "d187_result_sha256": sha256(D187_RESULT),
                },
            }
        )
        return 0
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D188_BLOCKED_EXCEPTION"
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
