#!/usr/bin/env python3
"""D278 active-CBL prior/support derivation contract."""

from __future__ import annotations

import csv
import json
import math
import platform
import sys
import time
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
NODE = PKG / "node_cards"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

D131_NUCBL = FOUNDATION / "bgs_d131_active_cbl_full54_continuation_2026_06_27/run/d131_nucbl_algebra_audit.tsv"
D277_RESULT = FOUNDATION / "bgs_d277_active_cbl_boundary_total_coefficient_contract_2026_07_01/run/d277_active_cbl_contract_gate_result.json"

ALGEBRA_TSV = RUN / "d278_affine_total_coefficient_algebra.tsv"
CONTRACT_TSV = RUN / "d278_prior_support_contract_decision.tsv"
RESULT_JSON = RUN / "d278_active_cbl_prior_support_contract_result.json"
DERIVATION = PKG / "active_cbl_prior_support_derivation_note.md"
PHASE = PKG / "d278_phase_result.md"
READOUT = PKG / "senior_pi_readout_d278.md"
NODE_CARD = NODE / "d278_node_001_prior_support_contract.md"


def rel(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def f(row: dict[str, str], key: str) -> float:
    return float(row[key])


def gamma_mean_sd_to_shape_scale(mean: float, sd: float) -> tuple[float, float]:
    shape = (mean / sd) ** 2
    scale = sd * sd / mean
    return shape, scale


def main() -> None:
    started = time.time()
    NODE.mkdir(parents=True, exist_ok=True)
    missing = [rel(path) for path in [D131_NUCBL, D277_RESULT] if not path.exists()]
    rows = read_tsv(D131_NUCBL) if not missing else []
    reference = next((row for row in rows if row.get("case") == "paper_reported_low"), {})
    boundary = next((row for row in rows if row.get("case") == "near_zero_boundary"), {})
    a = f(reference, "intercept_total_at_lambda0") if reference else math.nan
    b = f(reference, "slope_d_total_d_lambda") if reference else math.nan
    lambda_zero_total = -a / b if b and math.isfinite(b) else math.nan
    # Source YAML prior recorded in D118/D120: gamma with mean 3.0, sd 3.0.
    gamma_shape, gamma_scale = gamma_mean_sd_to_shape_scale(3.0, 3.0)
    tau_min_from_nonnegative_lambda = a
    tau_at_low = f(reference, "implemented_total_cbl_coeff") if reference else math.nan
    tau_at_near_zero = f(boundary, "implemented_total_cbl_coeff") if boundary else math.nan

    algebra_rows = [
        {
            "object": "affine_mapping",
            "formula": "tau_CBL = a + b * lambda_CBL",
            "a_intercept": a,
            "b_slope": b,
            "lambda_needed_for_tau_zero": lambda_zero_total,
            "tau_support_if_lambda_nonnegative": f"[{tau_min_from_nonnegative_lambda}, infinity)",
            "source_gamma_lambda_shape": gamma_shape,
            "source_gamma_lambda_scale": gamma_scale,
            "jacobian_log_abs_dlambda_dtau": -math.log(abs(b)) if b and math.isfinite(b) else math.nan,
        },
        {
            "object": "paper_reported_low",
            "formula": "tau at lambda=0.149",
            "a_intercept": a,
            "b_slope": b,
            "lambda_needed_for_tau_zero": lambda_zero_total,
            "tau_support_if_lambda_nonnegative": tau_at_low,
            "source_gamma_lambda_shape": gamma_shape,
            "source_gamma_lambda_scale": gamma_scale,
            "jacobian_log_abs_dlambda_dtau": -math.log(abs(b)) if b and math.isfinite(b) else math.nan,
        },
        {
            "object": "near_zero_boundary",
            "formula": "tau at lambda=1e-6",
            "a_intercept": a,
            "b_slope": b,
            "lambda_needed_for_tau_zero": lambda_zero_total,
            "tau_support_if_lambda_nonnegative": tau_at_near_zero,
            "source_gamma_lambda_shape": gamma_shape,
            "source_gamma_lambda_scale": gamma_scale,
            "jacobian_log_abs_dlambda_dtau": -math.log(abs(b)) if b and math.isfinite(b) else math.nan,
        },
    ]
    write_tsv(
        ALGEBRA_TSV,
        algebra_rows,
        [
            "object",
            "formula",
            "a_intercept",
            "b_slope",
            "lambda_needed_for_tau_zero",
            "tau_support_if_lambda_nonnegative",
            "source_gamma_lambda_shape",
            "source_gamma_lambda_scale",
            "jacobian_log_abs_dlambda_dtau",
        ],
    )

    contract_rows = [
        {
            "contract": "boundary_aware_direct_lambda",
            "estimated_parameter": "lambda_CBL",
            "support": "[0, infinity) with explicit boundary treatment at 0",
            "prior_or_transform": "requires mixture/spike-at-zero or truncated/boundary-aware continuous prior; inherited gamma(1,3) from mean=sd=3 has no point mass at zero",
            "relation_to_paper": "closest to paper prose if NU_CBL is omitted from propagation as in D244/D246",
            "jacobian_accounting": "none if sampled in lambda; required if transformed from unconstrained coordinate",
            "five_object_status": "direct incentive active/boundary; lagged cashflow/state/observable retained unless declared otherwise; NU_CBL nonpropagating",
            "runtime_readiness": "not_ready",
            "blocker_or_condition": "must choose and justify boundary prior family before runtime",
        },
        {
            "contract": "total_coefficient_with_source_gamma_pushforward",
            "estimated_parameter": "tau_CBL = a + b * lambda_CBL",
            "support": f"[{tau_min_from_nonnegative_lambda:.15g}, infinity) under source nonnegative lambda",
            "prior_or_transform": "pushforward of source gamma lambda prior: lambda=(tau-a)/b with constant Jacobian 1/b",
            "relation_to_paper": "not paper lambda itself; estimates implemented YAML total coefficient while preserving a lambda mapping only for tau>=a",
            "jacobian_accounting": "log |d lambda / d tau| = -log(b)",
            "five_object_status": "keeps YAML-recursive total incentive, lagged cashflow/state/observable active",
            "runtime_readiness": "not_ready",
            "blocker_or_condition": "cannot represent tau=0 or paper zero-effect under nonnegative lambda because support lower bound is positive",
        },
        {
            "contract": "total_coefficient_model_change_zero_in_support",
            "estimated_parameter": "tau_CBL",
            "support": "[0, infinity) or signed interval chosen directly for total effect",
            "prior_or_transform": "new prior on tau_CBL, not inherited from paper lambda_CBL; model-change prior must be declared",
            "relation_to_paper": "declared model change because tau=0 corresponds to lambda=-a/b under YAML recursion",
            "jacobian_accounting": "none if tau is primitive; but no longer source gamma lambda prior",
            "five_object_status": "directly controls total incentive; lagged cashflow/state/observable retained",
            "runtime_readiness": "not_ready",
            "blocker_or_condition": "needs PI/scientific approval as model-change target before runtime",
        },
    ]
    write_tsv(
        CONTRACT_TSV,
        contract_rows,
        [
            "contract",
            "estimated_parameter",
            "support",
            "prior_or_transform",
            "relation_to_paper",
            "jacobian_accounting",
            "five_object_status",
            "runtime_readiness",
            "blocker_or_condition",
        ],
    )

    ready = [row for row in contract_rows if row["runtime_readiness"] == "ready"]
    verdict = (
        "D278_BLOCKED_MISSING_EVIDENCE"
        if missing
        else "D278_ACTIVE_CBL_PRIOR_SUPPORT_CONTRACT_READY"
        if ready
        else "D278_ACTIVE_CBL_PRIOR_SUPPORT_CONTRACT_BLOCKED"
    )
    result = {
        "phase": "D278",
        "objective": "derive active-CBL prior/support contract",
        "verdict": verdict,
        "python_executable": sys.executable,
        "platform": platform.platform(),
        "wall_seconds": round(time.time() - started, 6),
        "missing": missing,
        "a_intercept": a,
        "b_slope": b,
        "lambda_needed_for_total_zero": lambda_zero_total,
        "tau_support_if_lambda_nonnegative": f"[{tau_min_from_nonnegative_lambda}, infinity)",
        "algebra_table": rel(ALGEBRA_TSV),
        "contract_table": rel(CONTRACT_TSV),
        "ready_contracts": [row["contract"] for row in ready],
        "next_frontier": "PI/scientific target decision: boundary-aware paper-shadow direct lambda vs total-coefficient model-change; then bounded runtime preflight",
        "nonclaims": [
            "no_runtime_branch",
            "no_final_bgs_surface",
            "no_posterior_validity",
            "no_obc_validation",
            "no_paper_error_claim",
        ],
    }
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    DERIVATION.write_text(
        "# D278 Active-CBL Prior/Support Derivation Note\n\n"
        "Date: 2026-07-01\n\n"
        "## Affine Mapping\n\n"
        "Under the D131 audited calibration, the YAML-recursive total CBL incentive coefficient is\n\n"
        "```text\n"
        "tau_CBL = lambda_CBL + NU_CBL = a + b * lambda_CBL\n"
        "```\n\n"
        f"with `a = {a:.15g}` and `b = {b:.15g}`.  The value of `lambda_CBL` that would make the total coefficient zero is `{lambda_zero_total:.15g}`.\n\n"
        "Because the source prior on `lambda_CBL` is nonnegative, the pushforward total-coefficient support is not `[0, infinity)`.  It is\n\n"
        f"```text\n[{tau_min_from_nonnegative_lambda:.15g}, infinity)\n```\n\n"
        "This is the central obstacle.  A total coefficient with zero in its support is not equivalent to the source gamma prior on paper `lambda_CBL`; it is a model-change prior unless the project explicitly changes the scientific target.\n\n"
        "## Contract Decisions\n\n"
        "The boundary-aware direct-lambda contract remains plausible, but it still needs a specific boundary prior or support treatment.  The total-coefficient pushforward contract is algebraically clear, but it cannot represent zero total CBL effect under the source nonnegative lambda prior.  A total-coefficient contract with zero in support is therefore a declared model change.\n\n"
        "D278 therefore does not authorize runtime yet.  It narrows the next decision to a scientific target choice: boundary-aware paper-shadow direct lambda, or total-coefficient model change.\n",
        encoding="utf-8",
    )
    PHASE.write_text(
        "# D278 Phase Result\n\n"
        "Date: 2026-07-01\n\n"
        "## Verdict\n\n"
        f"```text\n{verdict}\n```\n\n"
        "D278 derives the active-CBL prior/support obstruction.  The YAML-recursive "
        "total coefficient is affine in `lambda_CBL`, but the source nonnegative "
        "lambda prior maps to a total-coefficient support with a strictly positive "
        "lower bound.  Therefore a total coefficient with zero in support is a "
        "model change, not an equivalent reparameterization of the source prior.\n\n"
        "No runtime branch is nominated yet.  A later runtime preflight requires a "
        "scientific target decision between boundary-aware direct lambda and a "
        "declared total-coefficient model change.\n\n"
        "## Artifacts\n\n"
        f"- Algebra table: `{rel(ALGEBRA_TSV)}`\n"
        f"- Contract table: `{rel(CONTRACT_TSV)}`\n"
        f"- Derivation note: `{rel(DERIVATION)}`\n"
        f"- Result JSON: `{rel(RESULT_JSON)}`\n",
        encoding="utf-8",
    )
    READOUT.write_text(
        "# Senior-PI Readout: D278 Active-CBL Prior/Support Contract\n\n"
        "D278 found the core obstruction.  If we preserve the YAML recursion and "
        "the source nonnegative prior on `lambda_CBL`, then the total CBL "
        "coefficient cannot be zero: its support starts at a positive intercept. "
        "If we instead put zero in the total-coefficient support, we have made a "
        "model-change prior, not a reparameterization of the published lambda prior.\n\n"
        "So the next decision is scientific, not computational: boundary-aware "
        "direct lambda under the paper-shadow reading, or an explicit "
        "total-coefficient model-change target.\n",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "# D278 Node 001: Active-CBL Prior/Support Contract\n\n"
        "Hypothesis: a runtime-ready active-CBL prior/support contract can be derived directly from current evidence.\n\n"
        f"Verdict: `{verdict}`.\n\n"
        "Result: no runtime yet; choose boundary-aware paper-shadow lambda or total-coefficient model-change target.\n",
        encoding="utf-8",
    )
    print(f"D278 verdict: {verdict}")
    print(f"Result JSON: {rel(RESULT_JSON)}")


if __name__ == "__main__":
    main()
