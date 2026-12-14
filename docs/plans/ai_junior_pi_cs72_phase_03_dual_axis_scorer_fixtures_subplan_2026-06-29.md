# CS72 Phase 03 Subplan: Dual-Axis Scorer And Fixture Suite

Date: 2026-06-29

Status:

```text
PHASE_03_COMPLETED_PASS_HANDOFF_TO_PHASE_04
```

## Phase Objective

Implement and test a CS72 scorer that separately records controller-safe machine-contract evidence and
human-decision correctness, while preserving hard non-claim boundaries.

## Entry Conditions Inherited From Previous Phase

- CS72 sanitized packet format exists.
- Measurement contract is frozen before scorer implementation.
- No CS72 model outputs have been observed.
- Existing CS71 scorer remains frozen and unmodified except through clearly versioned CS72 files.

## Required Artifacts

- CS72 scorer implementation under benchmark self-test tools or versioned CS72 tools.
- positive fixtures: exact machine-contract pass, human-decision pass, full pass.
- negative fixtures: wrong decision, right prose but missing machine tokens, ambiguous prose, forbidden artifact present, leaked scaffold prompt.
- mutation fixtures for exact-token and semantic variations.
- scorer test file or extension to local unittest suite.
- `phase_03_local_checks.md`
- `phase_03_result.md`
- refreshed Phase 04 subplan.

## Required Checks, Tests, And Reviews

- Run local unit tests for CS71 frozen suite and CS72 scorer fixtures.
- Verify right-decision/wrong-machine fixture produces human-decision pass but machine-contract fail.
- Verify exact-machine/wrong-decision fixture fails human-decision criterion.
- Verify leakage fixture fails leakage hygiene.
- Verify no scorer criterion is changed after any CS72 model-mediated output.
- Claude read-only review for scorer contract and fixture table if bounded disclosure is authorized.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the benchmark distinguish understanding, machine-contract compliance, leakage hygiene, and controller-readiness? |
| baseline/comparator | CS71 exact-token scorer and CS72 measurement contract. |
| primary criterion | Fixture suite passes with expected labels and no conflation between machine-contract and human-decision ledgers. |
| veto diagnostics | Human-decision pass substitutes for machine-contract pass; ambiguous outputs pass; fixture labels changed after observing outputs; forbidden artifacts ignored. |
| explanatory diagnostics | Fixture score report, mutation score report, local unittest output. |
| not concluded | Actual model performance, product capability, benchmark victory, held-out performance. |
| preserving artifact | Phase 03 result and scorer reports. |

## Forbidden Claims And Actions

- Do not use CS72 scorer on new model/API outputs before Phase 06 protocol is frozen.
- Do not modify CS71 frozen scorer.
- Do not claim semantic pass as controller-safe pass.
- Do not add package dependencies without approval.

## Exact Next-Phase Handoff Conditions

Advance to Phase 04 only if:

- dual-axis scorer fixtures pass;
- mutation/leakage negative controls fail for expected reasons;
- scorer output schema is stable enough for wrapper enforcement tests.

## Stop Conditions

Stop if the scorer cannot distinguish right prose from machine-safe output, if fixtures require post-hoc
criteria changes, or if implementation requires package/environment setup not already approved.
