# CS77 Phase 06 Subplan: Benchmark-Quality Audit

Date: 2026-06-30

## Phase Objective

Audit the benchmark as a benchmark: sensitivity to known failures, resistance to false positives, fairness of
comparisons, reproducibility of artifacts, leakage/blinding discipline, and claim boundaries.

## Entry Conditions Inherited From Previous Phase

- Phase 05 robustness expansion accepted or blocked with precise limits.
- Held-out and baseline evidence is either executed and scored or explicitly blocked.
- All observed evidence is preserved in phase artifacts.
- Phase 03 held-out execution produced 0/7 exact sealed-token passes with extraction/provenance/leakage checks
  clean; this is negative exact-match evidence, not product/runtime evidence.
- Phase 04 baseline ladder executed with limitations: direct/strong outputs were not durably captured,
  skill-checklist omitted packet sections, reset/thin failed exact sealed-field matching, and the product lane was
  blocked/not scored. This blocks clean comparative baseline performance claims.
- Phase 05 accepted local evidence-quality robustness controls for capture durability, shape strictness,
  exact-ID sensitivity, aggregate veto visibility, prompt-surface anomaly detection, product-lane blocked status,
  frozen-input isolation, and Phase 03 cross-checks. Phase 05 does not add performance evidence.

## Required Artifacts

- Benchmark-quality audit report.
- Decision table separating engineering correctness, benchmark validity, and interpretation.
- Promotion/downgrade table for held-out, baseline, robustness, leakage, reproducibility, and claim boundaries.
- Remaining-gap ledger.
- Explicit benchmark-for-a-benchmark table covering sensitivity, specificity/false-positive protection,
  reliability/reproducibility, fairness, construct validity, leakage/blinding, operational relevance, and
  interpretability/diagnosability.
- Explicit downgrade labels for: `HELDOUT_EXACT_MATCH_NEGATIVE`,
  `BASELINE_COMPARISON_LIMITED_BY_CAPTURE_FAILURE`, `ROBUSTNESS_EVIDENCE_QUALITY_ONLY`, and
  `PRODUCT_RUNTIME_NOT_EVALUATED`.
- Phase 06 result/close record.
- Refreshed/reviewed Phase 07 subplan.

## Required Checks, Tests, Reviews

- Run final local self-tests if any code changed after Phase 05.
- Check audit report for forbidden claims.
- Validate audit report references Phase 03, Phase 04, and Phase 05 artifacts and does not convert blocked or
  limited evidence into superiority/performance/product claims.
- Validate remaining-gap ledger names concrete next evidence needed for stronger claims.
- Material Claude review only if CS77 disclosure approval exists; otherwise internal audit and disclosure blocker.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Is the benchmark good enough to support a scoped proposal claim, and what still blocks stronger claims? |
| baseline/comparator | Phase 01-05 artifacts and CS76 benchmark-quality checks. |
| primary criterion | Audit clearly classifies passed checks, blocked checks, invalid claims, downgrade/failure conditions, and next required evidence. Blocked execution must be labeled governance/process blocker, not benchmark-quality validation. |
| veto diagnostics | Hidden held-out leakage, unfair comparison, product/runtime overclaim, aggregate score masking vetoes, missing failed-check disclosure, Phase 04 capture limitation hidden, Phase 05 robustness promoted to performance evidence. |
| explanatory diagnostics | Benchmark-for-benchmark table and remaining-gap ledger. |
| not concluded | Anything not supported by executed evidence. |

## Forbidden Claims Or Actions

- Do not claim broad benchmark validity if held-out/baseline execution is blocked.
- Do not count blocked execution as benchmark-quality evidence.
- Do not claim product capability from subagent/baseline evidence.
- Do not hide failed or blocked lanes.
- Do not use Claude review as scientific or operational authority.

## Exact Next-Phase Handoff Conditions

Advance only with:

```text
CS77_PHASE_06_BENCHMARK_QUALITY_AUDIT_ACCEPTED_READY_FOR_PROPOSAL_BOUNDARY_PACKET
```

or stop with:

```text
CS77_PHASE_06_BENCHMARK_QUALITY_AUDIT_BLOCKED
```

## Stop Conditions

Stop if audit cannot be made honest from available evidence, if required checks are missing and cannot run, or if
claims require product/runtime/held-out/baseline evidence that does not exist.
