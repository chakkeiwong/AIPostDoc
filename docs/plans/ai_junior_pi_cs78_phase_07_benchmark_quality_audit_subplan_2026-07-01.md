# CS78 Phase 07 Subplan: Benchmark-Quality Audit

Date: 2026-07-01

## Phase Objective

Audit whether CS78 has improved the benchmark as a benchmark, separating engineering repair, local evidence quality,
fresh execution evidence if any, and remaining gaps.

## Entry Conditions Inherited From Previous Phase

- Phase 06 either completed an approved clean rerun or wrote an execution blocker.
- All local repair artifacts and checks are preserved.
- CS77 downgrade labels remain active unless narrowed by fresh valid evidence.

## Required Artifacts

- Benchmark-quality audit report.
- Decision table separating engineering correctness, benchmark validity, runtime evidence, and interpretation.
- Benchmark-for-a-benchmark table covering sensitivity, specificity/false-positive protection, reliability,
  reproducibility, fairness, construct validity, leakage/blinding, operational relevance, and diagnosability.
- Remaining-gap ledger.
- Phase 07 result/close record.
- Refreshed/reviewed Phase 08 subplan.

## Required Checks, Tests, Reviews

- Validate audit references Phase 01-06 artifacts and does not overclaim.
- Validate local repairs are not promoted to model performance.
- Validate blocked execution is classified as runtime/process blocker only.
- Validate fresh rerun evidence, if present, is interpreted only within its approved surface.
- Run final local self-tests if any code changed after Phase 04.
- Claude review for material audit and claim-boundary issues.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Is the repaired benchmark good enough to support scoped claims, and what still blocks stronger claims? |
| baseline/comparator | CS77 final audit and CS78 Phase 01-06 artifacts. |
| primary criterion | Audit honestly classifies passed checks, failed/blocked checks, valid evidence, invalid claims, and next required evidence. |
| veto diagnostics | Local repair promoted to performance; blocked execution counted as evidence; product overclaim; aggregate hides primary veto; missing remaining-gap disclosure. |
| explanatory diagnostics | Benchmark-for-a-benchmark table, downgrade labels, remaining-gap ledger. |
| not concluded | Any claim not supported by the actual CS78 evidence. |

## Forbidden Claims Or Actions

- Do not claim benchmark victory from local controls alone.
- Do not claim product/controller runtime evidence from subagent or Claude-worker outputs.
- Do not hide CS77/CS78 failed or blocked lanes.
- Do not use Claude review as scientific or operational authority.

## Exact Next-Phase Handoff Conditions

Advance only with:

```text
CS78_PHASE_07_BENCHMARK_QUALITY_AUDIT_ACCEPTED_READY_FOR_PROPOSAL_BOUNDARY_PACKET
```

or stop with:

```text
CS78_PHASE_07_BENCHMARK_QUALITY_AUDIT_BLOCKED
```

## Stop Conditions

Stop if available artifacts cannot support an honest audit, if required checks are missing and cannot run, or if
the desired claim requires product/runtime/held-out/baseline evidence that does not exist.

