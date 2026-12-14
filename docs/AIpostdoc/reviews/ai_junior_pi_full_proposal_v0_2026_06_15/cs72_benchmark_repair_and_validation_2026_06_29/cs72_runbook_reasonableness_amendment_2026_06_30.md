# CS72 Runbook Reasonableness Amendment

Date: 2026-06-30

Status:

```text
CS72_RUNBOOK_AMENDED_SELECTIVE_CLAUDE_REVIEW_READY_TO_CONTINUE
```

## Objective

Repair the CS72 runbook governance inflation observed after completion of the local benchmark-repair
program. The change keeps Claude available as a bounded read-only reviewer, but removes Claude as a
default phase gate for routine deterministic work.

## Diagnosis

The completed CS72 trail used Claude review for too many ordinary phase artifacts. That made the run look
like full governance outsourcing rather than a Codex-supervised execution with occasional outside review.
The result was not unsafe in the sense of product/runtime execution, but it was operationally unreasonable:
too much review weight moved to Claude for local checks, routine close records, and straightforward
artifact consistency.

Failure label:

```text
governance_inflation_claude_overused_as_default_phase_gate
```

## Patch Summary

Changed:

- `docs/plans/ai_junior_pi_cs72_benchmark_repair_visible_gated_overnight_execution_plan_2026-06-29.md`
- `docs/plans/ai_junior_pi_cs72_benchmark_repair_master_program_2026-06-29.md`

The patched policy says:

- Codex local review is the default.
- Claude read-only review is required only for high-risk judgment points:
  master plan before Phase 00, measurement/scoring changes, model/API or product/runtime execution
  protocols, final adequacy or claim-boundary reviews, and unresolved material blockers.
- Claude is optional and not required for routine close records, local check summaries, mechanical artifact
  creation, simple next-subplan consistency checks, or phases whose evidence is local deterministic tests.
- Extra Claude reviews beyond the default budget require a written reason in the execution ledger.

## Local Review Note

Claude was not used for this amendment. Local review is sufficient because this is a bounded process-policy
repair requested by the user, not a benchmark scoring change, model/API execution protocol, product runtime
authorization, scientific claim, funding claim, or held-out performance claim. Sending this amendment to
Claude would recreate the over-outsourcing pattern being repaired.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can CS72 continue under a more reasonable review policy without changing completed benchmark evidence? |
| baseline/comparator | Completed CS72 runbook/master program with Claude-heavy phase review trail. |
| primary criterion | Runbook and master program explicitly make Codex local review default, define Claude materiality conditions, and preserve non-retroactive CS72 evidence. |
| veto diagnostics | Retroactive reclassification of CS72 results; Claude treated as authority; benchmark scoring changed; model/API or product/runtime execution authorized by the amendment. |
| explanatory diagnostics | Text audit of amended policy sections; local benchmark self-tests. |
| not concluded | Product capability, benchmark victory, held-out performance, implementation readiness, funding readiness, scientific correctness, model/API runtime readiness, product/controller runtime authorization. |

## Non-Retroactivity

This amendment does not reclassify the prior CS72 phase results, Claude review trail, local benchmark
fixtures, or final blocked execution status. It governs future continuation, repair, and successor runbook
behavior only.

## Continuation Boundary

After this amendment, the correct CS72 state remains:

```text
CS72_BENCHMARK_INSTRUMENT_LOCALLY_VALIDATED_EXECUTION_BLOCKED
```

The next substantive benchmark step still requires an explicit execution profile before any model/API or
product/controller runtime call. Safe local work may continue under the amended selective-review policy.

