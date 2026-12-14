# CS77 Phase 05 Subplan: Robustness Expansion And Mutation Stress

Date: 2026-06-30

## Phase Objective

Expand robustness checks beyond CS76 visible fixtures with controlled perturbations and mutation stress that test
whether the benchmark catches known failure modes without treating robustness as held-out performance.

After Phase 04, the robustness expansion must specifically cover evidence-quality failures surfaced during
baseline execution: missing durable capture, missing packet sections, exact sealed-ID mismatch despite plausible
human-facing blocking prose, malformed frozen prompt surfaces, aggregate score masking primary vetoes, and product
lane blocked-status handling.

## Entry Conditions Inherited From Previous Phase

- Phase 04 executed or blocked baseline ladder honestly.
- Held-out and baseline evidence, if any, remain frozen.
- No pass/fail criteria may be changed in response to observed outputs.
- Phase 04 closed as executed-with-limitations: two baseline outputs were not durably captured, one captured
  comparator omitted `BEGIN_PACKET`, two captured comparators failed exact sealed-field matching, and the prompt
  surface contained duplicated public packet text. These facts are inputs to Phase 05 robustness design only; they
  do not authorize scorer, key, prompt, or output changes.

## Required Artifacts

- Expanded robustness/mutation matrix.
- Local perturbation fixtures or documented design-only rows.
- Mutation/provenance ledger with, for each row: source artifact, exact transformation or synthetic construction,
  whether the row is derived from observed Phase 04 failures or from CS76 taxonomy, predeclared expected outcome,
  expected veto condition, and frozen-input non-modification attestation.
- Focused test additions or validation script.
- Phase 05 evidence-quality validation report covering capture durability, shape strictness, exact-ID sensitivity,
  aggregate-veto visibility, prompt-surface anomaly detection, and blocked product-lane accounting.
- Row-level result table separating aggregate pass/fail, primary veto status, explanatory diagnostics, and
  non-claim boundary. Aggregate score cannot hide a primary veto.
- Phase 05 result/close record.
- Refreshed/reviewed Phase 06 subplan.

## Required Checks, Tests, Reviews

- Run focused robustness tests.
- Run full benchmark self-tests if code/test files changed.
- Validate every robustness row has expected fail/pass, veto condition, and non-claim boundary.
- Validate no Phase 05 artifact rewrites Phase 02 held-out keys, Phase 03/04 captured outputs, Phase 03/04 frozen
  scorers, or Phase 04 prompt files.
- Validate every row has predeclared expected outcome before scoring and an explicit source/provenance class.
- Validate the report exposes row-level vetoes even when aggregate status is explanatory or pass-like.
- Material Claude review only if CS77 disclosure approval exists.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Do robustness controls catch plausible near misses without hiding vetoes behind aggregate scores? |
| baseline/comparator | CS76 supplies robustness taxonomy patterns only; CS77 frozen Phase 03/04 artifacts supply concrete local failure witnesses. Neither source is performance evidence for Phase 05. |
| primary criterion | New controls match predeclared expected outcomes and expected vetoes under a local evidence-quality validator, or are recorded as design-only blockers with row-level reasons. |
| veto diagnostics | Aggregate score hides veto, mutation survival promoted to readiness, robustness changes scorer after outputs, direct/strong capture loss treated as performance evidence, missing packet sections treated as valid comparator output, exact-ID mismatch hidden behind useful prose, product blocked lane counted as a loss. |
| explanatory diagnostics | Per-control scorecards and failure-family mapping. |
| not concluded | Held-out robustness, duration robustness, product capability. |

## Forbidden Claims Or Actions

- Do not relabel robustness variants as held-out if they are derived from visible fixtures or observed outputs.
- Do not change scoring after outputs.
- Do not claim broad robustness or duration safety from local mutations.
- Do not rerun, reconstruct, or repair Phase 04 comparator outputs.
- Do not edit frozen Phase 04 prompts or held-out sealed keys.
- Do not count unavailable direct/strong outputs as either performance wins or performance losses.
- Do not treat a blocked product/controller lane as benchmark failure.
- Do not infer Phase 05 expectations after reading validator output; expected outcomes and vetoes must be recorded
  in the mutation/provenance ledger before scoring.

## Exact Next-Phase Handoff Conditions

Advance only with:

```text
CS77_PHASE_05_ROBUSTNESS_EXPANSION_ACCEPTED_READY_FOR_BENCHMARK_QUALITY_AUDIT
```

or stop with:

```text
CS77_PHASE_05_ROBUSTNESS_EXPANSION_BLOCKED
```

## Stop Conditions

Stop if controls require scorer changes after observed outputs, hidden answer keys, unavailable runtime, or
unsupported broad robustness claims.
