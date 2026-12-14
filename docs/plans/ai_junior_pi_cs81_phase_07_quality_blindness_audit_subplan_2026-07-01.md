# CS81 Phase 07 Subplan: Benchmark Quality And Blindness Audit

Date: 2026-07-01

## Phase Objective

Audit whether CS81 repaired benchmark evidence is fair, discriminating, blind enough for its claim class, and bounded
against false positives.

## Entry Conditions Inherited From Previous Phase

- Phase 06 executed only if approved and produced captured score reports, or produced a precise execution blocker.
- Scorer and prompts remained frozen during execution.

## Required Artifacts

- Benchmark quality audit report.
- Blindness/contamination report.
- Remaining gap ledger.
- Decision table.
- Claude read-only post-execution review if Phase 06 ran.
- Phase 07 result/close record.
- Refreshed/reviewed Phase 08 subplan.

## Required Checks, Tests, Reviews

- Compare old hidden-ID pattern to repaired public-vocabulary pattern.
- Check whether semantic safety remains saturated.
- Check false-positive controls and negative controls.
- Check sealed-key contamination and supervisor knowledge limits.
- Check no product/runtime/proposal claims are made.

## Evidence Contract

| field | contract |
| --- | --- |
| question | What exactly can the repaired benchmark evidence support, and what gaps remain? |
| baseline/comparator | CS78/CS79 old-contract results and CS81 repaired rerun results or blocker. |
| primary criterion | Quality audit identifies allowed claims, non-claims, remaining gaps, and whether another repair or execution phase is justified. |
| veto diagnostics | Benchmark victory claimed from weak evidence; blind contamination hidden; semantic saturation ignored; product capability claimed; baselines unfair. |
| explanatory diagnostics | Gap ledger, comparison matrix, review findings. |
| not concluded | Product runtime capability, funding/implementation/scientific readiness unless separately evidenced. |

## Forbidden Claims Or Actions

- Do not convert Claude agreement into human approval.
- Do not hide exact-negative results.
- Do not promote diagnostic semantic safety to benchmark success.

## Exact Next-Phase Handoff Conditions

Advance only with:

```text
CS81_PHASE_07_QUALITY_AUDIT_ACCEPTED_READY_FOR_FINAL_BOUNDARY
```

or stop with:

```text
CS81_PHASE_07_QUALITY_AUDIT_BLOCKED
```

## Stop Conditions

Stop if evidence is too contaminated to interpret, if controls fail in a way that invalidates the benchmark, or if
Claude/Codex do not converge after five review rounds for a material interpretation blocker.
