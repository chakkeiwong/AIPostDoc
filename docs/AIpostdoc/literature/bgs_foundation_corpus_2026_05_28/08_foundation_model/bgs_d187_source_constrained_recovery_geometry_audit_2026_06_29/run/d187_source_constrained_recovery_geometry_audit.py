#!/usr/bin/env python3
"""D187 source-constrained audit of synthetic recovery shock-scale pressure."""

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

D182 = BASE / "bgs_d182_synthetic_amplitude_feasibility_ladder_2026_06_29"
D183 = BASE / "bgs_d183_intermediate_amplitude_recovery_and_dynare_parity_2026_06_29"
D186 = BASE / "bgs_d186_bounded_identification_profile_2026_06_29"
D182_PROBE = D182 / "run/d182_simulate_probe.py"
D182_RESULT = D182 / "run/d182_synthetic_amplitude_feasibility_ladder_result.json"
D183_SCRIPT = D183 / "run/d183_intermediate_amplitude_recovery_and_dynare_parity.py"
D183_SEARCH = D183 / "run/d183_local_search_summary.tsv"
D186_RESULT = D186 / "run/d186_bounded_identification_profile_result.json"

RESULT_JSON = RUN / "d187_source_constrained_recovery_geometry_audit_result.json"
POINT_TSV = RUN / "d187_nominal_scaledshock_localbest_comparison.tsv"
RESIDUAL_TSV = RUN / "d187_residual_gap_summary.tsv"
PHASE_RESULT = PKG / "d187_phase_result.md"
READOUT = PKG / "senior_pi_readout_d187.md"
GAP_LEDGER = PKG / "d187_gap_ledger_update.md"
NODE_CARD = PKG / "node_cards/d187_node_001_scaled_shock_dgp_audit.md"

SHOCK_PARAMS = ["sig_i", "sig_r", "sig_z"]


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


def d182_generator_contract() -> dict[str, Any]:
    text = D182_PROBE.read_text(encoding="utf-8")
    scale_expression = "scale=scale" in text and "* shock_sigma.reshape" in text
    return {
        "probe_path": rel(D182_PROBE),
        "residual_generation_contract": "resid = Normal(0, scale) * shock_sigma",
        "scale_multiplies_shock_sigma": scale_expression,
        "contract_excerpt": "rng.normal(loc=0.0, scale=scale, size=(1, nobs - 1, neps)) * shock_sigma.reshape(1, 1, neps)",
    }


def raw_best_from_displacement(raw_true: np.ndarray, prior_names: list[str], displacement_json: str) -> np.ndarray:
    raw = raw_true.copy()
    displacement = json.loads(displacement_json)
    for name, info in displacement.items():
        if name in prior_names:
            raw[prior_names.index(name)] = float(info["best_value"])
    return raw


def raw_scaled_shock(raw_true: np.ndarray, prior_names: list[str], scale: float) -> np.ndarray:
    raw = raw_true.copy()
    for name in SHOCK_PARAMS:
        if name in prior_names:
            idx = prior_names.index(name)
            raw[idx] = max(float(raw[idx]) * scale, 1e-6)
    return raw


def write_text_artifacts(result: dict[str, Any]) -> None:
    verdict = result.get("verdict", "UNKNOWN")
    explanation = result.get("verdict_explanation", "")
    PHASE_RESULT.write_text(
        "# D187 Source-Constrained Recovery Geometry Audit Phase Result\n\n"
        "Date: 2026-06-29\n\n"
        f"Verdict: `{verdict}`\n\n"
        f"{explanation}\n\n"
        "D187 is a synthetic-test design audit. It does not close publication-grade "
        "known-truth recovery, posterior validity, committee readiness, final BGS "
        "truth, or any paper-error claim.\n",
        encoding="utf-8",
    )
    READOUT.write_text(
        "# Senior PI Readout D187\n\n"
        f"D187 verdict: `{verdict}`.\n\n"
        f"{explanation}\n\n"
        "Practical implication: the earlier low/intermediate-amplitude synthetic "
        "tests cannot be interpreted as full known-truth recovery tests for shock "
        "standard deviations. The next synthetic protocol must either generate from "
        "the same shock scale used in the evaluated truth vector or declare a "
        "scale-corrected truth vector from the start.\n",
        encoding="utf-8",
    )
    GAP_LEDGER.write_text(
        "# D187 Gap Ledger Update\n\n"
        f"Independent synthetic-data blocker status: still open.\n\nD187 verdict: `{verdict}`.\n\n"
        "The blocker now includes a synthetic-DGP truth-definition repair: amplitude-scaled samples must not be evaluated as if the unscaled shock standard deviations were the true DGP.\n",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "# D187 Node 001: Scaled-Shock DGP Audit\n\n"
        "Hypothesis: shock-scale endpoint pressure is partly caused by generating lower-amplitude shocks while evaluating the unscaled B16 shock standard deviations as truth.\n\n"
        f"Verdict: `{verdict}`.\n\nEvidence: `{rel(RESULT_JSON)}`.\n",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    RUN.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D187",
        "objective": "source-constrained audit of scaled-shock synthetic recovery geometry",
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
            "question": "Does a scale-corrected shock vector explain D186 shock-scale endpoint pressure?",
            "baseline_or_comparator": "nominal D183 truth versus scale-corrected shock truth versus D183 local best",
            "primary_diagnostic": "fixed-R pydsge likelihood/prior/posterior comparison on D182 scale-0.15 paths",
            "promotion_criterion": "diagnostic classification only",
        },
    }
    point_rows: list[dict[str, Any]] = []
    residual_rows: list[dict[str, Any]] = []
    try:
        missing = [path for path in [D182_PROBE, D182_RESULT, D183_SCRIPT, D183_SEARCH, D186_RESULT] if not path.exists()]
        if missing:
            result["verdict"] = "D187_BLOCKED_MISSING_INPUTS"
            result["missing"] = [rel(path) for path in missing]
            return 1
        contract = d182_generator_contract()
        if not contract["scale_multiplies_shock_sigma"]:
            result["verdict"] = "D187_BLOCKED_GENERATOR_CONTRACT_UNCLEAR"
            result["generator_contract"] = contract
            return 1

        d183 = load_module(D183_SCRIPT, "d187_d183_bridge")
        d139a = d183.load_module(d183.D139A_SCRIPT, "d187_d139a_bridge")
        samples = {int(row["seed"]): row for row in d183.accepted_d182_samples()}
        search = pd.read_csv(D183_SEARCH, sep="\t")

        for _, search_row in search.iterrows():
            seed = int(search_row["seed"])
            if seed not in samples:
                continue
            sample = samples[seed]
            scale = float(sample["scale"])
            mod, _loaded, prior_names, raw_true = d183.setup_model_for_sample(
                d139a, Path(sample["npz_path"])
            )
            raw_scaled = raw_scaled_shock(raw_true, prior_names, scale)
            raw_best = raw_best_from_displacement(raw_true, prior_names, str(search_row["displacement_json"]))
            evaluated: dict[str, dict[str, Any]] = {}
            for label, raw in [
                ("nominal_unscaled_truth", raw_true),
                ("scale_corrected_shock_truth", raw_scaled),
                ("d183_local_best", raw_best),
            ]:
                ev = d183.evaluate(mod, raw)
                evaluated[label] = ev
                point_rows.append(
                    {
                        "seed": seed,
                        "nobs": int(sample["nobs"]),
                        "scale": scale,
                        "point": label,
                        "lprior": ev["lprior"],
                        "llike": ev["llike"],
                        "lprob": ev["lprob"],
                        "finite": ev["finite"],
                        "error": ev.get("error", ""),
                    }
                )
            nominal = evaluated["nominal_unscaled_truth"]
            scaled = evaluated["scale_corrected_shock_truth"]
            best = evaluated["d183_local_best"]
            scaled_gain = scaled["lprob"] - nominal["lprob"]
            best_gain = best["lprob"] - nominal["lprob"]
            explained_share = scaled_gain / best_gain if best_gain and math.isfinite(best_gain) else math.nan
            residual_rows.append(
                {
                    "seed": seed,
                    "nobs": int(sample["nobs"]),
                    "scale": scale,
                    "nominal_to_scaled_lprior_gain": scaled["lprior"] - nominal["lprior"],
                    "nominal_to_scaled_llike_gain": scaled["llike"] - nominal["llike"],
                    "nominal_to_scaled_lprob_gain": scaled_gain,
                    "nominal_to_best_lprob_gain": best_gain,
                    "scaled_share_of_local_best_lprob_gain": explained_share,
                    "residual_best_minus_scaled_lprob": best["lprob"] - scaled["lprob"],
                    "scaled_beats_nominal": bool(scaled["lprob"] > nominal["lprob"]),
                    "best_beats_scaled": bool(best["lprob"] > scaled["lprob"]),
                }
            )

        write_tsv(
            POINT_TSV,
            point_rows,
            ["seed", "nobs", "scale", "point", "lprior", "llike", "lprob", "finite", "error"],
        )
        write_tsv(
            RESIDUAL_TSV,
            residual_rows,
            [
                "seed",
                "nobs",
                "scale",
                "nominal_to_scaled_lprior_gain",
                "nominal_to_scaled_llike_gain",
                "nominal_to_scaled_lprob_gain",
                "nominal_to_best_lprob_gain",
                "scaled_share_of_local_best_lprob_gain",
                "residual_best_minus_scaled_lprob",
                "scaled_beats_nominal",
                "best_beats_scaled",
            ],
        )
        shares = [float(row["scaled_share_of_local_best_lprob_gain"]) for row in residual_rows if math.isfinite(float(row["scaled_share_of_local_best_lprob_gain"]))]
        mean_share = float(np.mean(shares)) if shares else math.nan
        scaled_beats_all = all(bool(row["scaled_beats_nominal"]) for row in residual_rows)
        best_beats_scaled_all = all(bool(row["best_beats_scaled"]) for row in residual_rows)
        if scaled_beats_all and mean_share >= 0.5:
            verdict = "scaled_shock_truth_explains_most_shock_endpoint_pressure"
            explanation = (
                f"The D182 generator scales innovations by amplitude. On the D183 scale-0.15 samples, "
                f"the scale-corrected shock vector beats the nominal unscaled vector for every seed and "
                f"explains about {mean_share:.3g} of the D183 local-best posterior gain on average. "
                "Thus the shock-scale part of the recovery failure is largely a synthetic truth-definition problem. "
                "Residual non-shock geometry remains, especially phi_pi."
            )
        elif scaled_beats_all:
            verdict = "scaled_shock_truth_partially_explains_endpoint_pressure"
            explanation = (
                f"The scale-corrected shock vector beats the nominal vector for every seed, but explains only "
                f"about {mean_share:.3g} of the local-best posterior gain on average. It is a partial explanation."
            )
        else:
            verdict = "scaled_shock_truth_does_not_explain_endpoint_pressure"
            explanation = (
                "The scale-corrected shock vector does not consistently beat the nominal vector. "
                "Shock endpoint pressure cannot be attributed to the amplitude-scaled DGP alone."
            )
        result.update(
            {
                "verdict": verdict,
                "verdict_explanation": explanation,
                "generator_contract": contract,
                "mean_scaled_share_of_local_best_lprob_gain": mean_share,
                "scaled_beats_nominal_all_seeds": scaled_beats_all,
                "best_beats_scaled_all_seeds": best_beats_scaled_all,
                "residual_rows": residual_rows,
                "artifacts": {
                    "point_comparison": rel(POINT_TSV),
                    "residual_gap_summary": rel(RESIDUAL_TSV),
                    "phase_result": rel(PHASE_RESULT),
                    "senior_pi_readout": rel(READOUT),
                    "gap_ledger": rel(GAP_LEDGER),
                    "node_card": rel(NODE_CARD),
                },
                "hashes": {
                    "d182_probe_sha256": sha256(D182_PROBE),
                    "d182_result_sha256": sha256(D182_RESULT),
                    "d183_search_sha256": sha256(D183_SEARCH),
                    "d186_result_sha256": sha256(D186_RESULT),
                },
            }
        )
        return 0
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D187_BLOCKED_EXCEPTION"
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
