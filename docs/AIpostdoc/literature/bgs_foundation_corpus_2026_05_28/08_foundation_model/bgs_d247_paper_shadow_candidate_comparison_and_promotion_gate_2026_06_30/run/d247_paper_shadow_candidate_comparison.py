#!/usr/bin/env python3
"""D247 comparison gate for D246 paper-shadow candidate."""

from __future__ import annotations

import csv
import json
import math
import platform
import subprocess
import sys
import time
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[7]
BASE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
NODE_DIR = PKG / "node_cards"

D139A_OBJECTIVE = BASE / "bgs_d139a_pydsge_dynare_same_surface_replication_gate_2026_06_28/run/objective_accounting.tsv"
D139A_MAPPING = BASE / "bgs_d139a_pydsge_dynare_same_surface_replication_gate_2026_06_28/run/same_surface_mapping_table.tsv"
D246_RESULT = BASE / "bgs_d246_paper_shadow_omission_bounded_runtime_preflight_2026_06_30/run/d246_runtime_preflight_result.json"
D246_VALIDATION = BASE / "bgs_d246_paper_shadow_omission_bounded_runtime_preflight_2026_06_30/run/d246_contract_validation.tsv"

PLAN = ROOT / "docs/plans/bgs_d247_paper_shadow_candidate_comparison_and_promotion_gate_plan_2026_06_30.md"
RESULT_JSON = RUN / "d247_comparison_result.json"
COMPARISON_TSV = RUN / "d247_candidate_comparison.tsv"
BLOCKER_TSV = RUN / "d247_committee_blocker_status.tsv"
PHASE_RESULT = PKG / "d247_phase_result.md"
GAP_LEDGER = PKG / "d247_gap_ledger_update.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d247.md"
NODE_CARD = NODE_DIR / "d247_node_001_candidate_promotion_decision.md"


def rel(path: Path | None) -> str:
    if path is None:
        return "none"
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


def fnum(value: Any) -> float:
    try:
        return float(value)
    except (TypeError, ValueError):
        return math.nan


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


def load_d139a() -> dict[str, Any]:
    rows = read_tsv(D139A_OBJECTIVE)
    row = next((r for r in rows if r.get("label") == "d139a_m"), None)
    if row is None:
        raise RuntimeError("D139A objective row d139a_m missing")
    return {
        "candidate": "limited_B16_D139A",
        "bridge_verdict": "D139A_SAME_SURFACE_OBJECTIVE_ACCOUNTING_NEAR_D76_BRIDGE_SCALE",
        "pydsge_lprior": fnum(row.get("pydsge_lprior")),
        "pydsge_llike": fnum(row.get("pydsge_llike")),
        "pydsge_raw_lprob": fnum(row.get("pydsge_raw_lprob")),
        "dynare_objective": fnum(row.get("dynare_objective")),
        "dynare_prior": fnum(row.get("dynare_prior")),
        "dynare_implied_llike": fnum(row.get("dynare_implied_llike")),
        "abs_likelihood_residual": abs(fnum(row.get("pydsge_llike_minus_dynare_implied_llike"))),
        "source": rel(D139A_OBJECTIVE),
    }


def load_d246() -> dict[str, Any]:
    payload = json.loads(D246_RESULT.read_text(encoding="utf-8"))
    p = payload["pydsge_row"]
    d = payload["dynare_row"]
    return {
        "candidate": "paper_shadow_D246",
        "bridge_verdict": payload["verdict"],
        "pydsge_lprior": fnum(p.get("pydsge_lprior")),
        "pydsge_llike": fnum(p.get("pydsge_llike")),
        "pydsge_raw_lprob": fnum(p.get("pydsge_raw_lprob")),
        "dynare_objective": fnum(d.get("dynare_objective")),
        "dynare_prior": fnum(d.get("dynare_prior")),
        "dynare_implied_llike": fnum(d.get("dynare_implied_likelihood")),
        "abs_likelihood_residual": fnum(d.get("abs_likelihood_residual")),
        "source": rel(D246_RESULT),
    }


def validate_inputs() -> tuple[list[str], list[str]]:
    missing = [rel(path) for path in [PLAN, D139A_OBJECTIVE, D139A_MAPPING, D246_RESULT, D246_VALIDATION] if not path.exists()]
    failed_contract = []
    if D246_VALIDATION.exists():
        failed_contract = [row["check"] for row in read_tsv(D246_VALIDATION) if row.get("status") != "PASS"]
    return missing, failed_contract


def write_markdown(result: dict[str, Any]) -> None:
    PHASE_RESULT.write_text(
        "\n".join(
            [
                "# D247 Phase Result: Paper-Shadow Candidate Comparison",
                "",
                f"Date: 2026-06-30",
                "",
                f"Verdict: `{result['verdict']}`",
                "",
                result["interpretation"],
                "",
                f"Comparison table: `{rel(COMPARISON_TSV)}`.",
                f"Blocker table: `{rel(BLOCKER_TSV)}`.",
                "",
                "Nonclaims: no final BGS, no posterior validity, no exact OBC, no effect-size validation, no independent regeneration, no synthetic known-truth validation, and no paper-error accusation.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    GAP_LEDGER.write_text(
        "\n".join(
            [
                "# D247 Gap Ledger Update",
                "",
                result["gap_ledger_text"],
                "",
            ]
        ),
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        "\n".join(
            [
                "# Senior-PI Readout: D247",
                "",
                result["senior_pi_readout"],
                "",
            ]
        ),
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "\n".join(
            [
                "# D247 Node 001: Candidate Promotion Decision",
                "",
                "Question: should D246 become the next validation candidate?",
                "",
                f"Verdict: `{result['verdict']}`.",
                "",
                f"Evidence: `{rel(COMPARISON_TSV)}`.",
                "",
            ]
        ),
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D247",
        "objective": "paper-shadow candidate comparison and promotion decision",
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "nonclaims": [
            "no_final_bgs",
            "no_posterior_validity",
            "no_exact_obc",
            "no_effect_size_validation",
            "no_independent_regeneration",
            "no_synthetic_known_truth_validation",
            "no_paper_error_accusation",
        ],
    }
    missing, failed_contract = validate_inputs()
    if missing or failed_contract:
        verdict = "D247_COMPARISON_BLOCKED_MISSING_OR_NONCOMPARABLE_EVIDENCE"
        comparison_rows: list[dict[str, Any]] = []
        blocker_rows: list[dict[str, Any]] = []
        interpretation = "D247 could not compare candidates because required evidence is missing or D246 contract validation failed."
        exit_code = 1
    else:
        d139a = load_d139a()
        d246 = load_d246()
        llike_gain = d246["pydsge_llike"] - d139a["pydsge_llike"]
        lprob_gain = d246["pydsge_raw_lprob"] - d139a["pydsge_raw_lprob"]
        dynare_llike_gain = d246["dynare_implied_llike"] - d139a["dynare_implied_llike"]
        comparable = (
            all(math.isfinite(x) for x in [llike_gain, lprob_gain, dynare_llike_gain])
            and d246["abs_likelihood_residual"] <= 1.0
            and d139a["abs_likelihood_residual"] <= 1.0
        )
        promoted = comparable and llike_gain >= 1.0
        verdict = (
            "D247_PAPER_SHADOW_BRANCH_PROMOTED_TO_NEXT_VALIDATION_CANDIDATE_WITH_BLOCKERS_OPEN"
            if promoted
            else "D247_PAPER_SHADOW_BRANCH_RETAINED_AS_SENSITIVITY_ONLY"
        )
        comparison_rows = [
            {**d139a, "pydsge_llike_gain_vs_limited_B16": 0.0, "pydsge_lprob_gain_vs_limited_B16": 0.0, "dynare_llike_gain_vs_limited_B16": 0.0},
            {**d246, "pydsge_llike_gain_vs_limited_B16": llike_gain, "pydsge_lprob_gain_vs_limited_B16": lprob_gain, "dynare_llike_gain_vs_limited_B16": dynare_llike_gain},
        ]
        blocker_rows = [
            {
                "blocker": "final candidate and matched pydsge/Dynare code surface",
                "status_after_d247": "narrowed: D246 promoted as next validation candidate, but not final" if promoted else "open: D246 not promoted",
            },
            {"blocker": "posterior evidence for selected final candidate", "status_after_d247": "open"},
            {"blocker": "exact OBC comparator or accepted approximation standard", "status_after_d247": "open"},
            {"blocker": "structural validation of QE/CBL effect sizes", "status_after_d247": "open"},
            {"blocker": "committee-grade independent regeneration", "status_after_d247": "open"},
            {"blocker": "independent synthetic-data or known-truth validation", "status_after_d247": "open"},
        ]
        interpretation = (
            "D247 promotes the D246 paper-shadow branch to the next validation candidate: "
            f"same-mode pydsge likelihood improves by {llike_gain:.6g} log units and "
            f"pydsge raw log posterior improves by {lprob_gain:.6g} log units relative to limited B16, "
            f"while the D246 pydsge-Dynare likelihood residual is {d246['abs_likelihood_residual']:.6g}."
            if promoted
            else "D247 does not promote the D246 branch because the one-point bridge or improvement threshold did not pass."
        )
        result.update(
            {
                "pydsge_likelihood_gain_d246_vs_d139a": llike_gain,
                "pydsge_raw_lprob_gain_d246_vs_d139a": lprob_gain,
                "dynare_implied_likelihood_gain_d246_vs_d139a": dynare_llike_gain,
                "d246_abs_likelihood_residual": d246["abs_likelihood_residual"],
                "d139a_abs_likelihood_residual": d139a["abs_likelihood_residual"],
                "comparable": comparable,
                "promoted": promoted,
            }
        )
        exit_code = 0 if promoted else 2
    write_tsv(
        COMPARISON_TSV,
        comparison_rows,
        [
            "candidate",
            "bridge_verdict",
            "pydsge_lprior",
            "pydsge_llike",
            "pydsge_raw_lprob",
            "dynare_objective",
            "dynare_prior",
            "dynare_implied_llike",
            "abs_likelihood_residual",
            "pydsge_llike_gain_vs_limited_B16",
            "pydsge_lprob_gain_vs_limited_B16",
            "dynare_llike_gain_vs_limited_B16",
            "source",
        ],
    )
    write_tsv(BLOCKER_TSV, blocker_rows, ["blocker", "status_after_d247"])
    result.update(
        {
            "verdict": verdict,
            "missing_inputs": missing,
            "failed_contract_checks": failed_contract,
            "interpretation": interpretation,
            "gap_ledger_text": (
                f"D247 verdict `{verdict}`. The active-CBL candidate frontier is narrowed, "
                "but the six committee blockers remain open until downstream validation gates pass."
            ),
            "senior_pi_readout": (
                f"{interpretation} This nominates the next validation lane only; it is not final BGS code or a committee-ready verdict."
            ),
            "artifacts": {
                "comparison_table": rel(COMPARISON_TSV),
                "blocker_table": rel(BLOCKER_TSV),
                "phase_result": rel(PHASE_RESULT),
                "gap_ledger": rel(GAP_LEDGER),
                "senior_readout": rel(SENIOR_READOUT),
            },
            "elapsed_seconds": round(time.time() - started, 6),
        }
    )
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    write_markdown(result)
    print(json.dumps(result, indent=2, sort_keys=True))
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())

