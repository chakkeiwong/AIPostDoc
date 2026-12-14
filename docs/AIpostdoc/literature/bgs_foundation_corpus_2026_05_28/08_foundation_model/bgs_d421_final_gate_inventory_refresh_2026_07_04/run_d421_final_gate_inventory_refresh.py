#!/usr/bin/env python3
"""D421 final-gate inventory refresh.

This script writes a source-grounded gate matrix and stop audit. It performs no
model runtime, posterior sampling, optimization, shock extraction, or source
model edits.
"""

from __future__ import annotations

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[6]
OUT = Path(__file__).resolve().parent

PLAN = ROOT / "docs/plans/bgs_d421_final_gate_inventory_refresh_plan_2026_07_04.md"
REPORT_TEX = ROOT / (
    "docs/AIpostdoc/thesis_snapshots/"
    "bgs_d176_committee_report_after_synthetic_and_obc_2026_06_29/"
    "bgs_human_derivation_monograph_d176.tex"
)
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
D420 = ROOT / (
    "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/"
    "08_foundation_model/bgs_d420_open_goal_final_answer_gate_repair_2026_07_04/"
    "d420_open_goal_final_answer_gate_repair.md"
)
STOP_TEMPLATE = ROOT / "docs/AIpostdoc/templates/open_goal_final_answer_stop_certificate_template.md"


def rel(path: Path) -> str:
    return str(path.relative_to(ROOT))


def contains(path: Path, phrase: str) -> bool:
    return phrase in path.read_text(encoding="utf-8", errors="replace")


def write_tsv(path: Path, rows: list[dict[str, str]]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    required = [PLAN, REPORT_TEX, D386, D388, D389, D419, D420, STOP_TEMPLATE]
    missing = [rel(p) for p in required if not p.exists()]

    report_has_d419 = contains(REPORT_TEX, "D418--D419 show")
    report_has_appendix_l_omissions = contains(
        REPORT_TEX, "private-loan quantity or bank private-loan balance-sheet scale"
    )
    report_has_no_overclaim = all(
        contains(REPORT_TEX, phrase)
        for phrase in [
            "It is not defensible as a final full-BGS replication report",
            "The report does not certify publication-grade posterior convergence",
            "The report does not accuse the published paper of being wrong",
        ]
    )
    stale_appendix_l_no_runtime = contains(REPORT_TEX, "Appendix L has no runtime seed")

    rows = [
        {
            "gate_id": "final_surface_authority",
            "status": "blocked",
            "evidence": rel(REPORT_TEX),
            "current_statement": "Restricted active-lambda paper-shadow is the report surface; no final full-BGS surface is certified.",
            "safe_next_action": "No blind surface promotion. Reopen only with source-backed active-CBL/full-54 repair or PI decision to narrow final target.",
            "stop_implication": "not overall completion",
        },
        {
            "gate_id": "matched_pydsge_dynare_code",
            "status": "restricted_pass_only",
            "evidence": rel(REPORT_TEX),
            "current_statement": "Same-surface likelihood bridge exists for restricted active-lambda; it is not global identity for final full-BGS.",
            "safe_next_action": "Keep as restricted code package unless final surface changes, then rebuild bridge for that surface.",
            "stop_implication": "not overall completion",
        },
        {
            "gate_id": "posterior_publication_grade",
            "status": "blocked_by_ridge_nonidentification",
            "evidence": rel(D386),
            "current_statement": "D386 bounded chains remain separated along the theta/sig_i/sig_r ridge with rough split R-hat about 3.82.",
            "safe_next_action": "No ordinary sampler promotion. Reopen only with ridge-aware identification design or committee-accepted nonidentification certificate.",
            "stop_implication": "true scientific blocker under current evidence",
        },
        {
            "gate_id": "synthetic_known_truth_recovery",
            "status": "partial_restricted_parity_with_recovery_blocker",
            "evidence": rel(REPORT_TEX),
            "current_statement": "pydsge-Dynare synthetic likelihood parity is strong, but clean known-DGP recovery remains blocked by ridge/profile geometry.",
            "safe_next_action": "Treat as restricted implementation evidence; publication-grade recovery would require a new declared recovery protocol.",
            "stop_implication": "not overall completion",
        },
        {
            "gate_id": "exact_obc_effect_size",
            "status": "blocked_current_evidence",
            "evidence": rel(D388),
            "current_statement": "D388 finds no new source-backed OBC/effect-size route; D339 h185 full path remains rejected.",
            "safe_next_action": "Do not run more OBC diagnostics unless a new source object, comparator, or approximation standard is introduced.",
            "stop_implication": "true blocker under current evidence",
        },
        {
            "gate_id": "appendix_i_l_same_object",
            "status": "route_blocked_current_evidence",
            "evidence": rel(D389),
            "current_statement": "Appendix I/J/K are partially constructible but posterior/output blocked; D419 updates Appendix L to finite approximation but posterior/output blocked.",
            "safe_next_action": "No blind appendix runtime. Reopen I/J/K only with scoped covariance/mode preflight; reopen L only with new source/code contract evidence.",
            "stop_implication": "true blocker for exact same-object replication under current evidence",
        },
        {
            "gate_id": "appendix_l_contract",
            "status": "public_contract_omission_blocker",
            "evidence": rel(D419),
            "current_statement": "D419 finite grid shows private-loan scale is material, but no repair candidate; public source omits four needed contracts.",
            "safe_next_action": "Search/inspect for new source/code contract evidence if available; otherwise keep Appendix L as blocker, not posterior seed.",
            "stop_implication": "true blocker unless new source/code evidence appears",
        },
        {
            "gate_id": "committee_report_pdf",
            "status": "restricted_report_integrated_not_final_full_replication",
            "evidence": rel(REPORT_TEX),
            "current_statement": "Report contains D419 language and nonclaims; it is a restricted resolved-or-blocked reconstruction, not final full replication.",
            "safe_next_action": "Run no-overclaim/readability checks after any further report patch.",
            "stop_implication": "report artifact pass is not scientific completion",
        },
        {
            "gate_id": "controller_stop_gate",
            "status": "final_answer_forbidden_if_safe_frontier_exists",
            "evidence": rel(D420),
            "current_statement": "A final answer is a stop action and requires a same-turn stop certificate.",
            "safe_next_action": "If final gates are not passed and any safe frontier remains, use commentary heartbeat and execute the frontier.",
            "stop_implication": "prevents premature stop",
        },
    ]

    stop_rows = [
        {
            "stop_condition": "final_gates_passed",
            "yes_no": "no",
            "evidence": "D421 gate matrix has blocked and restricted-pass-only scientific gates",
            "explanation": "Final full-BGS surface, exact OBC/effect-size, publication-grade posterior, synthetic recovery, and Appendix I-L same-object gates do not pass.",
        },
        {
            "stop_condition": "declared_time_or_budget_frontier_exhausted",
            "yes_no": "no",
            "evidence": "No declared D421 time/budget exhaustion",
            "explanation": "This is a short inventory phase inside an open 24h goal.",
        },
        {
            "stop_condition": "all_safe_next_frontiers_have_true_blocker_certificates",
            "yes_no": "no",
            "evidence": "D421 identifies at least one non-runtime safe frontier: D422 final report no-overclaim/readability audit after D419/D420/D421",
            "explanation": "Even when runtime lanes are blocker-certified, report/audit integration can still proceed safely.",
        },
        {
            "stop_condition": "senior_pi_decision_or_permission_boundary_crossed",
            "yes_no": "no",
            "evidence": "No requested source edits, unbounded MCMC, shock extraction, publication, private access, or model truth claim",
            "explanation": "D422 can run as a local report audit without crossing a PI boundary.",
        },
        {
            "stop_condition": "environment_or_permission_failure_prevents_all_independent_safe_work",
            "yes_no": "no",
            "evidence": "Local file reads/writes are available under repo writable root",
            "explanation": "Independent safe report/audit work is possible.",
        },
    ]

    next_frontier = "D422 final report no-overclaim/readability and stop-gate compliance audit"
    if missing:
        verdict = "D421_BLOCKED_MISSING_REQUIRED_INPUTS"
        final_channel = "forbidden_missing_inputs_need_repair"
    elif not report_has_d419 or not report_has_appendix_l_omissions or stale_appendix_l_no_runtime:
        verdict = "D421_REPORT_STALE_APPENDIX_L_REPAIR_REQUIRED"
        next_frontier = "D422 repair stale Appendix L report language and rebuild/check PDF"
        final_channel = "forbidden_safe_frontier_exists"
    else:
        verdict = "D421_FINAL_GATE_INVENTORY_REFRESHED_SAFE_FRONTIER_EXISTS"
        final_channel = "forbidden_safe_frontier_exists"

    matrix_path = OUT / "d421_final_gate_matrix.tsv"
    stop_path = OUT / "d421_open_goal_stop_audit.tsv"
    result_path = OUT / "d421_final_gate_inventory_result.json"
    phase_path = OUT / "d421_phase_result.md"

    write_tsv(matrix_path, rows)
    write_tsv(stop_path, stop_rows)

    result = {
        "verdict": verdict,
        "missing_required_inputs": missing,
        "report_has_d419_language": report_has_d419,
        "report_has_appendix_l_omissions": report_has_appendix_l_omissions,
        "report_has_no_overclaim_language": report_has_no_overclaim,
        "stale_appendix_l_no_runtime_phrase": stale_appendix_l_no_runtime,
        "final_channel_status": final_channel,
        "next_frontier": next_frontier,
        "artifacts": {
            "gate_matrix": rel(matrix_path),
            "stop_audit": rel(stop_path),
            "phase_result": rel(phase_path),
        },
        "nonclaims": [
            "no final full-BGS replication",
            "no paper-error claim",
            "no exact OBC validation",
            "no structural QE/CBL effect-size validation",
            "no publication-grade posterior convergence",
            "no Appendix I-L same-object replication",
            "no Appendix L posterior/output route",
            "no overall committee-submission completion",
        ],
    }
    result_path.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")

    phase = f"""# D421 Final-Gate Inventory Refresh Result

Date: 2026-07-04 HKT

Verdict:

```text
{verdict}
```

D421 refreshes the final BGS committee-submission gate inventory after D419 and
D420. It confirms that the current report has D419 Appendix L language, names
the public-source Appendix L contract omissions, and keeps explicit nonclaims.

Important controller result: the final-answer channel remains forbidden as a
project closeout. The final scientific gates have not passed, and safe local
work remains.

Key stop-audit rows:

- final gates passed: no;
- declared time or budget frontier exhausted: no;
- all safe next frontiers have true blocker certificates: no;
- senior-PI decision or permission boundary crossed: no;
- environment or permission failure prevents all independent safe work: no.

The next safe frontier is:

```text
{next_frontier}
```

Artifacts:

- gate matrix: `{rel(matrix_path)}`;
- stop audit: `{rel(stop_path)}`;
- result JSON: `{rel(result_path)}`.

Nonclaims: D421 does not establish final full-BGS replication, paper-error,
exact OBC validation, structural QE/CBL effect-size validation,
publication-grade posterior convergence, Appendix I--L same-object replication,
Appendix L posterior/output readiness, or overall committee-submission
completion.
"""
    phase_path.write_text(phase, encoding="utf-8")

    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
