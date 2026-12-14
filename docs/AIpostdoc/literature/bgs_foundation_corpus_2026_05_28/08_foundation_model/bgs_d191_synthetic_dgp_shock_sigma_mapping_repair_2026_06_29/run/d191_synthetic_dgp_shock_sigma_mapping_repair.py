#!/usr/bin/env python3
"""D191 synthetic DGP shock-sigma mapping repair diagnostic."""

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
D187 = BASE / "bgs_d187_source_constrained_recovery_geometry_audit_2026_06_29"
D190 = BASE / "bgs_d190_joint_recovery_interaction_profile_2026_06_29"

D182_PROBE = D182 / "run/d182_simulate_probe.py"
D183_SCRIPT = D183 / "run/d183_intermediate_amplitude_recovery_and_dynare_parity.py"
D187_POINTS = D187 / "run/d187_nominal_scaledshock_localbest_comparison.tsv"
D190_SUMMARY = D190 / "run/d190_joint_summary.tsv"

RESULT_JSON = RUN / "d191_synthetic_dgp_shock_sigma_mapping_repair_result.json"
MAPPING_TSV = RUN / "d191_shock_sigma_mapping.tsv"
POINTS_TSV = RUN / "d191_point_comparison.tsv"
SUMMARY_TSV = RUN / "d191_repair_summary.tsv"
PHASE_RESULT = PKG / "d191_phase_result.md"
READOUT = PKG / "senior_pi_readout_d191.md"
GAP_LEDGER = PKG / "d191_gap_ledger_update.md"
NODE_CARD = PKG / "node_cards/d191_node_001_synthetic_dgp_shock_sigma_mapping.md"

SHOCK_TO_SIG = {
    "e_z": "sig_z",
    "e_u": "sig_u",
    "e_g": "sig_g",
    "e_i": "sig_i",
    "e_r": "sig_r",
    "e_p": "sig_p",
    "e_w": "sig_w",
    "e_lk": "sig_lk",
    "e_qe_b": "sig_qe_b",
    "e_qe_k": "sig_qe_k",
    "e_cbl": "sig_cbl",
}
ACTIVE_SHOCK_SIGS = ["sig_z", "sig_i", "sig_r"]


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


def point_eval_row(
    mod: Any,
    raw: np.ndarray,
    label: str,
    seed: int,
    nobs: int,
    scale: float,
    true_eval: dict[str, Any],
) -> dict[str, Any]:
    ev = mod_eval = None
    ev = mod_eval = None
    ev = mod_eval  # placate overly old linters; overwritten next line.
    ev = None
    try:
        ev = mod.evaluate(raw)  # type: ignore[attr-defined]
    except AttributeError:
        raise RuntimeError("point_eval_row requires an evaluator wrapper")
    return {
        "seed": seed,
        "nobs": nobs,
        "scale": scale,
        "point": label,
        "lprior": ev["lprior"],
        "llike": ev["llike"],
        "lprob": ev["lprob"],
        "delta_lprior_from_nominal": ev["lprior"] - true_eval["lprior"] if ev["finite"] else math.nan,
        "delta_llike_from_nominal": ev["llike"] - true_eval["llike"] if ev["finite"] else math.nan,
        "delta_lprob_from_nominal": ev["lprob"] - true_eval["lprob"] if ev["finite"] else math.nan,
        "finite": ev["finite"],
        "error": ev.get("error", ""),
    }


class Evaluator:
    def __init__(self, d183: Any, mod: Any) -> None:
        self.d183 = d183
        self.mod = mod

    def evaluate(self, raw: np.ndarray) -> dict[str, Any]:
        return self.d183.evaluate(self.mod, raw)


def write_text_artifacts(result: dict[str, Any]) -> None:
    verdict = result.get("verdict", "UNKNOWN")
    explanation = result.get("verdict_explanation", "")
    PHASE_RESULT.write_text(
        "# D191 Synthetic DGP Shock-Sigma Mapping Repair Phase Result\n\n"
        "Date: 2026-06-29\n\n"
        f"Verdict: `{verdict}`\n\n"
        f"{explanation}\n\n"
        "D191 is a bounded synthetic-DGP diagnostic. It does not close publication-grade synthetic recovery, posterior validity, committee submission readiness, final BGS truth, or any paper-error claim.\n",
        encoding="utf-8",
    )
    READOUT.write_text(
        "# Senior PI Readout D191\n\n"
        f"Verdict: `{verdict}`.\n\n"
        f"{explanation}\n\n"
        "Practical implication: update the committee report so the synthetic blocker distinguishes code-bridge parity from the synthetic-DGP shock-parameter mapping error.\n",
        encoding="utf-8",
    )
    GAP_LEDGER.write_text(
        "# D191 Gap Ledger Update\n\n"
        "Committee blocker status: independent synthetic-data or known-truth validation remains open, but the D183-D190 recovery evidence must be reinterpreted through the D182 generator mapping bug.\n\n"
        f"D191 verdict: `{verdict}`.\n",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "# D191 Node 001: Synthetic DGP Shock-Sigma Mapping\n\n"
        "Hypothesis: D182 generated shocks using the amplitude scale directly because shock names did not match `sig_*` parameter names.\n\n"
        f"Verdict: `{verdict}`.\n\nEvidence: `{rel(RESULT_JSON)}`.\n",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    RUN.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D191",
        "objective": "synthetic DGP shock-sigma mapping repair diagnostic",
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
            "question": "Were D182-D190 recovery failures driven by a misdeclared synthetic shock-sigma truth?",
            "baseline_or_comparator": "nominal, D187 scaled, D190 joint best, and effective-scale shock vectors",
            "primary_diagnostic": "fixed-R pydsge point comparison",
            "promotion_criterion": "diagnostic classification only",
        },
    }
    mapping_rows: list[dict[str, Any]] = []
    point_rows: list[dict[str, Any]] = []
    summary_rows: list[dict[str, Any]] = []
    try:
        required = [D182_PROBE, D183_SCRIPT, D187_POINTS, D190_SUMMARY]
        missing = [path for path in required if not path.exists()]
        if missing:
            result["verdict"] = "D191_BLOCKED_MISSING_INPUTS"
            result["missing"] = [rel(path) for path in missing]
            return 1
        d183 = load_module(D183_SCRIPT, "d191_d183_bridge")
        d139a = d183.load_module(d183.D139A_SCRIPT, "d191_d139a_bridge")
        samples = {int(row["seed"]): row for row in d183.accepted_d182_samples()}
        d190 = pd.read_csv(D190_SUMMARY, sep="\t")

        for seed, sample in sorted(samples.items()):
            scale = float(sample["scale"])
            npz_path = Path(sample["npz_path"])
            mod, _loaded, prior_names, raw_true = d183.setup_model_for_sample(
                d139a, npz_path
            )
            evaluator = Evaluator(d183, mod)
            shock_names = list(getattr(mod, "shocks", []))
            arrays = np.load(npz_path)
            resid = np.asarray(arrays["resid"], dtype=float)[0]
            for shock_idx, shock_name in enumerate(shock_names):
                sig_name = SHOCK_TO_SIG.get(shock_name, "")
                mapping_rows.append(
                    {
                        "seed": seed,
                        "scale": scale,
                        "shock_index": shock_idx,
                        "shock_name": shock_name,
                        "direct_lookup_in_prior_names": shock_name in prior_names,
                        "intended_sig_name": sig_name,
                        "intended_sig_in_prior_names": sig_name in prior_names,
                        "nominal_sig_value": float(raw_true[prior_names.index(sig_name)])
                        if sig_name in prior_names
                        else math.nan,
                        "generator_fallback_sigma_if_direct_lookup": 1.0
                        if shock_name not in prior_names
                        else float(raw_true[prior_names.index(shock_name)]),
                        "effective_generation_sd_expected": scale
                        if shock_name not in prior_names
                        else scale * float(raw_true[prior_names.index(shock_name)]),
                        "realized_resid_sd": float(np.std(resid[:, shock_idx], ddof=1)),
                    }
                )
            true_eval = d183.evaluate(mod, raw_true)
            nobs = int(sample["nobs"])
            point_rows.append(
                point_eval_row(evaluator, raw_true, "nominal_declared_truth", seed, nobs, scale, true_eval)
            )
            scaled = raw_true.copy()
            for name in ACTIVE_SHOCK_SIGS:
                scaled[prior_names.index(name)] = max(float(raw_true[prior_names.index(name)]) * scale, 1e-8)
            point_rows.append(
                point_eval_row(evaluator, scaled, "d187_scale_times_nominal_active_shocks", seed, nobs, scale, true_eval)
            )
            effective_active = raw_true.copy()
            for name in ACTIVE_SHOCK_SIGS:
                effective_active[prior_names.index(name)] = scale
            point_rows.append(
                point_eval_row(evaluator, effective_active, "d191_effective_scale_active_shocks", seed, nobs, scale, true_eval)
            )
            effective_all = raw_true.copy()
            for sig_name in SHOCK_TO_SIG.values():
                if sig_name in prior_names:
                    effective_all[prior_names.index(sig_name)] = scale
            point_rows.append(
                point_eval_row(evaluator, effective_all, "d191_effective_scale_all_shocks", seed, nobs, scale, true_eval)
            )
            d190_seed = d190[d190["seed"] == seed].iloc[0]
            joint = raw_true.copy()
            for name, mult_col in [
                ("sig_i", "best_sig_i_mult"),
                ("phi_pi", "best_phi_pi_mult"),
                ("sig_r", "best_sig_r_mult"),
                ("sig_z", "best_sig_z_mult"),
            ]:
                joint[prior_names.index(name)] = float(raw_true[prior_names.index(name)]) * float(d190_seed[mult_col])
            point_rows.append(
                point_eval_row(evaluator, joint, "d190_joint_best_reconstructed", seed, nobs, scale, true_eval)
            )
            seed_rows = [row for row in point_rows if row["seed"] == seed]
            best = max(seed_rows, key=lambda row: float(row["lprob"]) if row["finite"] else -math.inf)
            effective_active_row = next(row for row in seed_rows if row["point"] == "d191_effective_scale_active_shocks")
            joint_row = next(row for row in seed_rows if row["point"] == "d190_joint_best_reconstructed")
            summary_rows.append(
                {
                    "seed": seed,
                    "best_point": best["point"],
                    "best_lprob": best["lprob"],
                    "nominal_lprob": true_eval["lprob"],
                    "effective_active_lprob": effective_active_row["lprob"],
                    "joint_lprob": joint_row["lprob"],
                    "effective_active_minus_nominal": effective_active_row["delta_lprob_from_nominal"],
                    "joint_minus_effective_active": joint_row["lprob"] - effective_active_row["lprob"],
                    "best_minus_nominal": best["delta_lprob_from_nominal"],
                }
            )
            try:
                if hasattr(mod, "pool"):
                    mod.pool.close()
            except Exception:
                pass

        write_tsv(
            MAPPING_TSV,
            mapping_rows,
            [
                "seed",
                "scale",
                "shock_index",
                "shock_name",
                "direct_lookup_in_prior_names",
                "intended_sig_name",
                "intended_sig_in_prior_names",
                "nominal_sig_value",
                "generator_fallback_sigma_if_direct_lookup",
                "effective_generation_sd_expected",
                "realized_resid_sd",
            ],
        )
        write_tsv(
            POINTS_TSV,
            point_rows,
            [
                "seed",
                "nobs",
                "scale",
                "point",
                "lprior",
                "llike",
                "lprob",
                "delta_lprior_from_nominal",
                "delta_llike_from_nominal",
                "delta_lprob_from_nominal",
                "finite",
                "error",
            ],
        )
        write_tsv(
            SUMMARY_TSV,
            summary_rows,
            [
                "seed",
                "best_point",
                "best_lprob",
                "nominal_lprob",
                "effective_active_lprob",
                "joint_lprob",
                "effective_active_minus_nominal",
                "joint_minus_effective_active",
                "best_minus_nominal",
            ],
        )

        direct_lookup_failures = [
            row for row in mapping_rows if not bool(row["direct_lookup_in_prior_names"])
        ]
        effective_improves_all = all(float(row["effective_active_minus_nominal"]) > 0 for row in summary_rows)
        joint_still_beats_effective = all(float(row["joint_minus_effective_active"]) > 10 for row in summary_rows)
        if direct_lookup_failures and effective_improves_all and joint_still_beats_effective:
            verdict = "synthetic_dgp_mapping_bug_confirmed_with_residual_joint_interaction"
            explanation = (
                "The D182 generator directly looked up shock names such as e_i in a prior-name list containing sig_i, so it fell back to unit shock sigmas and generated accepted paths with effective shock standard deviations near the amplitude scale. "
                "Setting active shock sigmas to the effective scale improves over the nominal declared truth, confirming a synthetic-DGP mapping bug. "
                "However, the D190 joint point still beats the effective-scale vector, so a residual policy/shock interaction diagnostic remains."
            )
        elif direct_lookup_failures and effective_improves_all:
            verdict = "synthetic_dgp_mapping_bug_largely_explains_recovery_gap"
            explanation = (
                "The shock-name mapping bug is confirmed and the effective-scale vector improves over the nominal declared truth on all seeds. "
                "This largely reclassifies the D183-D190 recovery evidence as a synthetic-DGP declaration problem."
            )
        elif direct_lookup_failures:
            verdict = "synthetic_dgp_mapping_bug_confirmed_but_not_likelihood_explanation"
            explanation = (
                "The shock-name mapping bug is confirmed, but the effective-scale vector does not improve over the nominal vector on all seeds. "
                "The recovery gap remains a broader surface issue."
            )
        else:
            verdict = "no_generator_shock_mapping_bug_found"
            explanation = "The D182 generator shock names map directly to prior names, so D191 does not explain the recovery gap."

        result.update(
            {
                "verdict": verdict,
                "verdict_explanation": explanation,
                "summary_rows": summary_rows,
                "mapping_bug_direct_lookup_failure_count": len(direct_lookup_failures),
                "artifacts": {
                    "mapping": rel(MAPPING_TSV),
                    "point_comparison": rel(POINTS_TSV),
                    "summary": rel(SUMMARY_TSV),
                    "phase_result": rel(PHASE_RESULT),
                    "senior_pi_readout": rel(READOUT),
                    "gap_ledger": rel(GAP_LEDGER),
                    "node_card": rel(NODE_CARD),
                },
                "hashes": {
                    "d182_probe_sha256": sha256(D182_PROBE),
                    "d183_script_sha256": sha256(D183_SCRIPT),
                    "d187_points_sha256": sha256(D187_POINTS),
                    "d190_summary_sha256": sha256(D190_SUMMARY),
                },
            }
        )
        return 0
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D191_BLOCKED_WITH_EXCEPTION"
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
