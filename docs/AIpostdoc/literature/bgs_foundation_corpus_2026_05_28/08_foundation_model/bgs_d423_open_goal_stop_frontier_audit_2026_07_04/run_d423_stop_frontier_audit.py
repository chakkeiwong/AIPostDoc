#!/usr/bin/env python3
"""D423 open-goal stop/frontier audit."""

from __future__ import annotations

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[6]
OUT = Path(__file__).resolve().parent

PLAN = ROOT / "docs/plans/bgs_d423_open_goal_stop_frontier_audit_plan_2026_07_04.md"
D386 = ROOT / (
    "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/"
    "08_foundation_model/bgs_d386_ridge_spread_bounded_posterior_runtime_2026_07_03/"
    "d386_phase_result.md"
)
D388 = ROOT / (
    "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/"
    "08_foundation_model/bgs_d388_obc_effect_size_route_exhaustion_2026_07_03/"
    "d388_obc_effect_size_route_exhaustion_certificate.md"
)
D389 = ROOT / (
    "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/"
    "08_foundation_model/bgs_d389_appendix_i_l_same_object_route_consolidation_2026_07_03/"
    "d389_appendix_i_l_same_object_route_consolidation_certificate.md"
)
D419 = ROOT / (
    "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/"
    "08_foundation_model/bgs_d419_appendix_l_contract_sensitivity_followup_2026_07_04/"
    "d419_phase_result.md"
)
D421 = ROOT / (
    "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/"
    "08_foundation_model/bgs_d421_final_gate_inventory_refresh_2026_07_04/"
    "d421_final_gate_matrix.tsv"
)
D422 = ROOT / (
    "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/"
    "08_foundation_model/bgs_d422_final_report_appendix_l_no_overclaim_audit_2026_07_04/"
    "d422_report_coverage.tsv"
)
REPORT_TEX = ROOT / (
    "docs/AIpostdoc/thesis_snapshots/"
    "bgs_d176_committee_report_after_synthetic_and_obc_2026_06_29/"
    "bgs_human_derivation_monograph_d176.tex"
)
REPORT_PDF = REPORT_TEX.with_suffix(".pdf")


def rel(path: Path) -> str:
    return str(path.relative_to(ROOT))


def write_tsv(path: Path, rows: list[dict[str, str]], fields: list[str] | None = None) -> None:
    if fields is None:
        fields = list(rows[0])
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)


def all_coverage_pass(path: Path) -> bool:
    if not path.exists():
        return False
    with path.open("r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle, delimiter="\t")
        return all(row.get("status") == "PASS" for row in reader)


def main() -> None:
    required = [PLAN, D386, D388, D389, D419, D421, D422, REPORT_TEX, REPORT_PDF]
    missing = [rel(p) for p in required if not p.exists()]
    d422_pass = all_coverage_pass(D422)

    lane_rows = [
        {
            "lane": "final full-BGS surface authority",
            "status": "blocked_current_evidence",
            "evidence": rel(D421),
            "runtime_or_report_work_authorized_now": "no",
            "reopening_condition": "source-backed active-CBL/full-54 repair or PI decision to narrow final target",
            "why_not_continue_blindly": "surface promotion without source-backed repair would overclaim",
        },
        {
            "lane": "matched pydsge-Dynare code",
            "status": "restricted_surface_pass_only",
            "evidence": rel(D421),
            "runtime_or_report_work_authorized_now": "no",
            "reopening_condition": "new final surface selection requiring bridge rebuild",
            "why_not_continue_blindly": "current bridge is valid only for restricted active-lambda surface",
        },
        {
            "lane": "publication-grade posterior",
            "status": "blocked_by_ridge_nonidentification",
            "evidence": rel(D386),
            "runtime_or_report_work_authorized_now": "no",
            "reopening_condition": "new ridge-aware identification design or committee-accepted nonidentification certificate",
            "why_not_continue_blindly": "ordinary sampler continuation would not answer ridge separation",
        },
        {
            "lane": "synthetic known-truth recovery",
            "status": "partial_restricted_parity_with_recovery_blocker",
            "evidence": rel(D421),
            "runtime_or_report_work_authorized_now": "no",
            "reopening_condition": "new publication-grade recovery protocol with budget/diagnostics",
            "why_not_continue_blindly": "more short synthetic probes would not certify recovery",
        },
        {
            "lane": "exact OBC/effect-size validation",
            "status": "route_exhausted_current_evidence",
            "evidence": rel(D388),
            "runtime_or_report_work_authorized_now": "no",
            "reopening_condition": "new source-backed lower-bound object, comparator, approximation standard, or interpretation",
            "why_not_continue_blindly": "D388 says more OBC runtime is blind repetition",
        },
        {
            "lane": "Appendix I-J-K same-object robustness",
            "status": "no_blind_runtime_current_evidence",
            "evidence": rel(D389),
            "runtime_or_report_work_authorized_now": "no",
            "reopening_condition": "scoped new non-exhausted covariance/mode preflight, reduced target, or committee-accepted blocker",
            "why_not_continue_blindly": "posterior/output routes are missing and current diagnostics are already consolidated",
        },
        {
            "lane": "Appendix L posterior/output route",
            "status": "public_contract_omission_blocker",
            "evidence": rel(D419),
            "runtime_or_report_work_authorized_now": "no",
            "reopening_condition": "new source/code evidence for private-loan scale, aggregation, stabilizer, and measurement/covariance contracts",
            "why_not_continue_blindly": "D419 finite grid found no repair candidate and names omitted contracts",
        },
        {
            "lane": "committee report/PDF wording",
            "status": "coverage_pass",
            "evidence": rel(D422),
            "runtime_or_report_work_authorized_now": "no",
            "reopening_condition": "future report patch or new scientific evidence",
            "why_not_continue_blindly": "D422 coverage passes and no TeX patch is required",
        },
    ]

    any_authorized_now = any(row["runtime_or_report_work_authorized_now"] == "yes" for row in lane_rows)
    stop_condition_pass = not missing and d422_pass and not any_authorized_now

    stop_rows = [
        {
            "stop_condition": "final_gates_passed",
            "yes_no": "no",
            "evidence": "D423 lane matrix",
            "explanation": "Scientific final gates remain blocked or restricted-pass-only.",
        },
        {
            "stop_condition": "declared_time_or_budget_frontier_exhausted",
            "yes_no": "no",
            "evidence": "No declared wall-clock frontier exhausted in D423",
            "explanation": "The allowed stop condition is not time; it is current-evidence frontier exhaustion.",
        },
        {
            "stop_condition": "all_safe_next_frontiers_have_true_blocker_certificates",
            "yes_no": "yes" if stop_condition_pass else "no",
            "evidence": "D386/D388/D389/D419 blocker certificates plus D422 report audit pass",
            "explanation": "All remaining scientific lanes require new source/comparator/design/PI decision; no current non-blind runtime/report task remains.",
        },
        {
            "stop_condition": "senior_pi_decision_or_permission_boundary_crossed",
            "yes_no": "yes" if stop_condition_pass else "no",
            "evidence": "Reopening conditions require new PI-scoped decision or new external/source evidence",
            "explanation": "Continuing would require choosing a new target, accepting nonidentification, or introducing new source/comparator evidence.",
        },
        {
            "stop_condition": "environment_or_permission_failure_prevents_all_independent_safe_work",
            "yes_no": "no",
            "evidence": "Local artifact work completed",
            "explanation": "The environment is not the blocker.",
        },
    ]

    verdict = (
        "D423_OPEN_GOAL_STOP_CERTIFICATE_PASSES_CURRENT_EVIDENCE"
        if stop_condition_pass
        else "D423_STOP_CERTIFICATE_FAILS_SAFE_FRONTIER_REMAINS"
    )
    final_channel_allowed = bool(stop_condition_pass)
    next_frontier = (
        "Senior-PI decision: choose whether to narrow to restricted submission, supply/seek new source-comparator evidence, or authorize a new ridge-aware/appendix preflight protocol"
        if stop_condition_pass
        else "Execute the lane marked runtime_or_report_work_authorized_now=yes"
    )

    lane_path = OUT / "d423_lane_frontier_matrix.tsv"
    stop_path = OUT / "d423_open_goal_stop_certificate.tsv"
    result_path = OUT / "d423_stop_frontier_audit_result.json"
    phase_path = OUT / "d423_phase_result.md"

    write_tsv(
        lane_path,
        lane_rows,
        [
            "lane",
            "status",
            "evidence",
            "runtime_or_report_work_authorized_now",
            "reopening_condition",
            "why_not_continue_blindly",
        ],
    )
    write_tsv(stop_path, stop_rows, ["stop_condition", "yes_no", "evidence", "explanation"])

    result = {
        "verdict": verdict,
        "missing_inputs": missing,
        "d422_coverage_pass": d422_pass,
        "any_current_nonblind_frontier_authorized": any_authorized_now,
        "final_channel_allowed": final_channel_allowed,
        "allowed_stop_condition": "all_safe_next_frontiers_have_true_blocker_certificates"
        if stop_condition_pass
        else None,
        "next_frontier_if_resumed": next_frontier,
        "artifacts": {
            "lane_matrix": rel(lane_path),
            "stop_certificate": rel(stop_path),
            "phase_result": rel(phase_path),
        },
        "nonclaims": [
            "not final BGS project completion",
            "no final full-BGS replication",
            "no paper-error claim",
            "no exact OBC validation",
            "no structural QE/CBL effect-size validation",
            "no publication-grade posterior convergence",
            "no Appendix I-L same-object replication",
            "no Appendix L posterior/output route",
        ],
    }
    result_path.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")

    phase = f"""# D423 Open-Goal Stop / Frontier Audit Result

Date: 2026-07-04 HKT

Verdict:

```text
{verdict}
```

D423 audits whether any current, non-blind, authorized frontier remains after
D422. It does not run pydsge, Dynare, samplers, optimizers, shock extraction,
or counterfactuals.

Final-answer channel allowed:

```text
{final_channel_allowed}
```

Allowed stop condition:

```text
{result["allowed_stop_condition"] or "none"}
```

Reason: D386, D388, D389, and D419 provide current-evidence blocker
certificates or restricted-pass boundaries for the remaining scientific lanes,
and D422 passes the report/PDF wording audit. Under current evidence, any
further scientific work requires a new source/comparator/design input or a
senior-PI decision about narrowing or reopening the target.

Artifacts:

- lane matrix: `{rel(lane_path)}`;
- stop certificate: `{rel(stop_path)}`;
- result JSON: `{rel(result_path)}`.

Next frontier if resumed:

```text
{next_frontier}
```

Nonclaims: this is not final BGS project completion. It does not establish
final full-BGS replication, paper-error, exact OBC validation, structural
QE/CBL effect-size validation, publication-grade posterior convergence,
Appendix I--L same-object replication, or Appendix L posterior/output
readiness.
"""
    phase_path.write_text(phase, encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
