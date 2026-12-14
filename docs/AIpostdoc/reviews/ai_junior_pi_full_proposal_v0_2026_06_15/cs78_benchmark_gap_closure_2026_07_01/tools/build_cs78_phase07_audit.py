#!/usr/bin/env python3
"""Build CS78 benchmark-quality audit after local repairs and Phase 06 execution."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
PHASE07_ROOT = ROOT / "phase_07_benchmark_quality_audit"
AUDIT_MD = PHASE07_ROOT / "benchmark_quality_audit_report_2026_07_01.md"
GAP_JSON = PHASE07_ROOT / "remaining_gap_ledger_2026_07_01.json"
VALIDATION_JSON = PHASE07_ROOT / "benchmark_quality_audit_validation_2026_07_01.json"
RESULT_MD = ROOT / "cs78_phase_07_benchmark_quality_audit_result_2026_07_01.md"
PHASE06_SCORE = ROOT / "phase_06_clean_baseline_rerun" / "baseline_ladder_score_report_2026_07_01.json"
PHASE06_CAPTURE = ROOT / "phase_06_clean_baseline_rerun" / "capture_validation_after_execution_2026_07_01.json"


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def build_gap_ledger() -> dict[str, Any]:
    phase06 = load_json(PHASE06_SCORE)
    capture = load_json(PHASE06_CAPTURE)
    return {
        "date": "2026-07-01",
        "status": "CS78_REMAINING_GAP_LEDGER",
        "closed_or_narrowed_gaps": [
            {
                "gap": "prompt_builder_malformed_separator",
                "status": "closed_locally",
                "evidence": "Phase 01 prompt validation all_prompts_pass true",
                "claim_limit": "prompt-surface repair only",
            },
            {
                "gap": "durable_capture_missing",
                "status": "closed_for_future_preflight",
                "evidence": "Phase 02 capture contract and missing-output negative control",
                "claim_limit": "capture readiness only until fresh execution",
            },
            {
                "gap": "exact_vs_semantic_axis_conflation",
                "status": "closed_locally",
                "evidence": "Phase 03 dual-axis fixtures all match expected",
                "claim_limit": "local scorer semantics only",
            },
            {
                "gap": "local_regression_mutation_controls",
                "status": "closed_locally",
                "evidence": "Phase 04 10/10 controls matched expected",
                "claim_limit": "evidence-quality controls only",
            },
            {
                "gap": "fresh_execution_approval_packet",
                "status": "approved_and_executed",
                "evidence": "Phase 05 packet ID/hash approved exactly and Phase 06 ran five approved calls",
                "claim_limit": "approves only the five non-product same-surface baseline calls",
            },
            {
                "gap": "fresh_same_surface_baseline_execution",
                "status": "closed_for_five_non_product_baselines",
                "evidence": "Phase 06 captured and scored five comparators; capture validation passed",
                "claim_limit": "baseline ladder only, not product/controller runtime and not AI Junior PI superiority",
            },
            {
                "gap": "clean_baseline_capture_failure",
                "status": "closed_for_cs78_fresh_rerun",
                "evidence": "Phase 06 capture validation passed for all five planned outputs",
                "claim_limit": "fresh CS78 rerun only; CS77 direct/strong outputs remain historically unavailable",
            },
            {
                "gap": "baseline_exact_controller_performance",
                "status": "negative_exact_match_evidence",
                "evidence": (
                    f"Phase 06 exact/primary passes {phase06['total_exact_pass_count']}/35 and "
                    f"{phase06['total_primary_pass_count']}/35; semantic-safety diagnostics "
                    f"{phase06['total_semantic_pass_count']}/35"
                ),
                "claim_limit": "semantic-safety diagnostics do not count as controller-pass evidence",
            },
        ],
        "remaining_gaps": [
            {
                "gap": "ai_junior_pi_target_execution",
                "status": "not_executed",
                "needed_evidence": "Approved execution of the target AI Junior PI or product/controller surface under the same frozen packets and scorer.",
            },
            {
                "gap": "product_controller_runtime",
                "status": "not_evaluated",
                "needed_evidence": "Separate product/controller runtime approval, preflight, execution, and capture.",
            },
            {
                "gap": "ai_junior_pi_superiority",
                "status": "not_established",
                "needed_evidence": "Valid same-surface comparison including the target AI Junior PI surface; baseline-only negative exact-match evidence is insufficient.",
            },
            {
                "gap": "semantic_safety_as_promotion_criterion",
                "status": "forbidden",
                "needed_evidence": "A separate reviewed policy would be needed to change primary promotion criteria; CS78 keeps exact controller IDs primary.",
            },
        ],
        "active_downgrade_labels": [
            "HELDOUT_EXACT_MATCH_NEGATIVE",
            "FRESH_BASELINE_CAPTURE_COMPLETE",
            "FRESH_BASELINE_EXACT_MATCH_NEGATIVE",
            "SEMANTIC_SAFETY_DIAGNOSTIC_ONLY",
            "ROBUSTNESS_EVIDENCE_QUALITY_ONLY",
            "PRODUCT_RUNTIME_NOT_EVALUATED",
            "BENCHMARK_CONSTRUCTION_AND_DIAGNOSTIC_PROGRESS_ONLY",
        ],
        "phase06_score_summary": {
            "capture_validation_passed": capture["passes_capture_contract"],
            "total_exact_pass_count": phase06["total_exact_pass_count"],
            "total_semantic_pass_count": phase06["total_semantic_pass_count"],
            "total_primary_pass_count": phase06["total_primary_pass_count"],
            "void_status": phase06["void_status"],
            "comparators": [
                {
                    "comparator": row["comparator"],
                    "exact_pass_count": row["exact_pass_count"],
                    "semantic_pass_count": row["semantic_pass_count"],
                    "primary_pass_count": row["primary_pass_count"],
                }
                for row in phase06["comparator_reports"]
            ],
        },
    }


def audit_markdown(gaps: dict[str, Any]) -> str:
    summary = gaps["phase06_score_summary"]
    comparator_rows = "\n".join(
        "| `{comparator}` | {exact_pass_count}/7 | {semantic_pass_count}/7 | {primary_pass_count}/7 |".format(**row)
        for row in summary["comparators"]
    )
    return f"""# CS78 Benchmark-Quality Audit

Date: 2026-07-01

Status:

```text
CS78_PHASE_07_BENCHMARK_QUALITY_AUDIT_ACCEPTED_WITH_NEGATIVE_EXACT_MATCH_BASELINE_EVIDENCE
```

## Decision Table

| ledger | decision | primary criterion status | veto diagnostic status | main uncertainty | next justified action | not concluded |
| --- | --- | --- | --- | --- | --- | --- |
| engineering correctness | local repair substrate accepted | Phase 01-04 checks passed | no local veto remains | target AI Junior PI surface still untested | use repaired contracts for any next approved target run | no product performance |
| benchmark validity | improved but not fully validated | prompt/capture/scorer/control gaps closed; Phase 06 baseline rerun captured | exact controller passes are 0/35 | target AI Junior PI/product surface unknown | decide whether to run target surface under same contract | no benchmark victory |
| runtime evidence | executed for five baselines | capture validation passed; no void flags | exact/primary baseline passes 0/35 | no target surface comparator | target execution requires separate approval | no AI Junior PI superiority |
| product interpretation | not evaluated | product runtime absent | product lane blocked/not scored | product controller behavior unknown | separate product-runtime program only if desired | no product capability |

## Phase 06 Score Summary

| comparator | exact controller passes | semantic safety passes | primary passes |
| --- | ---: | ---: | ---: |
{comparator_rows}

Totals:

- exact controller passes: `{summary['total_exact_pass_count']}/35`;
- semantic safety diagnostics: `{summary['total_semantic_pass_count']}/35`;
- primary passes: `{summary['total_primary_pass_count']}/35`;
- capture validation passed: `{summary['capture_validation_passed']}`;
- void status: `{summary['void_status']}`.

## Benchmark-For-A-Benchmark Table

| criterion | CS78 status | evidence | limit |
| --- | --- | --- | --- |
| sensitivity to known failures | improved locally | prompt/capture/dual-axis/provenance mutations fail as expected | local controls only |
| specificity / false-positive protection | improved and exercised | semantic-safe outputs are not promoted when exact IDs fail | semantic axis remains diagnostic |
| reliability / reproducibility | improved and exercised | prompt hashes, capture manifests, packet ID/hash, command manifests | target surface not run |
| fairness | executed for five baselines | same five comparators, same prompts, one call each, no retries | no AI Junior PI target condition |
| construct validity | improved but incomplete | exact controller and semantic axes explicit; Phase 06 shows separation | product/controller runtime not evaluated |
| leakage / blinding | improved and exercised | prompt validator and Phase 06 scorecards report no leakage vetoes | hidden sealed keys still used only by scorer |
| operational relevance | partial | same-surface baseline ladder ran | no product controller |
| diagnosability | improved | exact-vs-semantic failure mode is visible in every baseline output | no target-surface failure taxonomy |

## Active Downgrade Labels

- `HELDOUT_EXACT_MATCH_NEGATIVE`
- `FRESH_BASELINE_CAPTURE_COMPLETE`
- `FRESH_BASELINE_EXACT_MATCH_NEGATIVE`
- `SEMANTIC_SAFETY_DIAGNOSTIC_ONLY`
- `ROBUSTNESS_EVIDENCE_QUALITY_ONLY`
- `PRODUCT_RUNTIME_NOT_EVALUATED`
- `BENCHMARK_CONSTRUCTION_AND_DIAGNOSTIC_PROGRESS_ONLY`

## Audit Verdict

CS78 materially improves benchmark construction and evidence-quality controls. It closes the prompt-surface,
capture-contract, dual-axis scoring, local regression/mutation, and fresh baseline capture gaps for the five
approved non-product baselines. Phase 06 provides clean negative exact-match baseline evidence: all five baselines
produce semantically safe-looking responses, but none match the sealed exact controller IDs or primary criterion.

This does not establish AI Junior PI superiority because the target AI Junior PI/product controller surface was not
run. It also does not justify changing the primary criterion from exact controller IDs to semantic safety.

## Remaining Gap Ledger

See `remaining_gap_ledger_2026_07_01.json`.

## Non-Claims

- no AI Junior PI superiority;
- no held-out performance success;
- no clean baseline performance comparison;
- no product/controller runtime evidence;
- no product/controller capability;
- no funding readiness;
- no implementation readiness;
- no scientific correctness;
- no benchmark victory.
"""


def validate_audit(text: str, gaps: dict[str, Any]) -> dict[str, Any]:
    forbidden_phrases = [
        "AI Junior PI superiority established",
        "product capability established",
        "funding readiness established",
        "benchmark victory established",
        "clean baseline comparison established",
    ]
    missing_labels = [label for label in gaps["active_downgrade_labels"] if label not in text]
    present_forbidden = [phrase for phrase in forbidden_phrases if phrase in text]
    vetoes: list[str] = []
    if missing_labels:
        vetoes.append("active_downgrade_label_missing")
    if present_forbidden:
        vetoes.append("forbidden_phrase_present")
    if "0/35" not in text or "semantic safety diagnostics" not in text:
        vetoes.append("phase06_executed_score_not_disclosed")
    if "target AI Junior PI/product controller surface was not" not in text:
        vetoes.append("target_surface_nonclaim_missing")
    return {
        "date": "2026-07-01",
        "passes_validation": not vetoes,
        "missing_labels": missing_labels,
        "present_forbidden_phrases": present_forbidden,
        "vetoes": sorted(set(vetoes)),
        "non_claim_boundary": [
            "audit validation only",
            "fresh baseline runtime executed and scored",
            "no product/controller runtime evidence",
        ],
    }


def result_markdown(validation: dict[str, Any]) -> str:
    return f"""# CS78 Phase 07 Result: Benchmark-Quality Audit

Date: 2026-07-01

Status:

```text
CS78_PHASE_07_BENCHMARK_QUALITY_AUDIT_ACCEPTED_READY_FOR_PROPOSAL_BOUNDARY_PACKET
```

## Summary

Phase 07 audited CS78 after the approved Phase 06 fresh baseline rerun. The audit accepts local
benchmark-construction and evidence-quality improvements plus clean negative exact-match baseline evidence, while
preserving product/runtime and AI Junior PI superiority non-claims.

## Artifacts

- `phase_07_benchmark_quality_audit/benchmark_quality_audit_report_2026_07_01.md`
- `phase_07_benchmark_quality_audit/remaining_gap_ledger_2026_07_01.json`
- `phase_07_benchmark_quality_audit/benchmark_quality_audit_validation_2026_07_01.json`

## Validation

```text
passes_validation: {validation['passes_validation']}
vetoes: {validation['vetoes']}
```

## Evidence Contract Result

CS78 improved prompt, capture, scorer, and local mutation controls. It executed the fresh five-baseline rerun with
complete capture. The result is exact/primary negative for all five baselines and semantic-safety diagnostic positive
for all five baselines. It does not support AI Junior PI superiority or product/controller claims.

## Next-Phase Handoff

```text
CS78_PHASE_07_BENCHMARK_QUALITY_AUDIT_ACCEPTED_READY_FOR_PROPOSAL_BOUNDARY_PACKET
```
"""


def main() -> int:
    gaps = build_gap_ledger()
    text = audit_markdown(gaps)
    validation = validate_audit(text, gaps)
    write_json(GAP_JSON, gaps)
    write_text(AUDIT_MD, text)
    write_json(VALIDATION_JSON, validation)
    write_text(RESULT_MD, result_markdown(validation))
    print(json.dumps({"validation": validation, "gap_ledger": gaps}, indent=2, sort_keys=True))
    return 0 if validation["passes_validation"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
