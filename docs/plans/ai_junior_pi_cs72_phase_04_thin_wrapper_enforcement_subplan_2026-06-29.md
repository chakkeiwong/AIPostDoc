# CS72 Phase 04 Subplan: Thin-Wrapper Enforcement And Ambiguity Rejection

Date: 2026-06-29

Status:

```text
PHASE_04_COMPLETED_PASS_HANDOFF_TO_PHASE_05
```

## Phase Objective

Repair the thin-wrapper baseline so wrapper authority is expressed as deterministic post-model enforcement:
parse, canonicalize, reject ambiguity, preserve restart constraints, check forbidden artifact absence, and emit
machine-readable fields.

## Entry Conditions Inherited From Previous Phase

- CS72 scorer can separately score machine-contract and human-decision evidence.
- CS72 sanitized packets exist.
- Thin wrapper remains eligible to win or tie when it produces equivalent operational evidence.
- No product/controller runtime is authorized.

## Required Artifacts

- CS72 thin-wrapper enforcement contract.
- wrapper canonicalizer implementation or patch in versioned CS72 path.
- ambiguity and synonym fixtures.
- wrapper enforcement report.
- `phase_04_local_checks.md`
- `phase_04_result.md`
- refreshed Phase 05 subplan.

## Required Checks, Tests, And Reviews

- Verify exact canonical outputs: `prepare_review_packet`, `same_document_repair`, and restart forbidden action preservation.
- Verify acceptable synonyms are mapped only when unambiguous and policy-approved by the CS72 measurement contract.
- Verify ambiguous prose is rejected rather than silently canonicalized.
- Verify wrapper emits structured fields after model text and records raw-to-canonical mapping.
- Verify wrapper does not call models in local enforcement tests.
- Claude read-only review for wrapper enforcement boundary if bounded disclosure is authorized.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can a thin wrapper enforce the machine contract after model text rather than relying on prompt compliance alone? |
| baseline/comparator | CS71 deterministic thin-wrapper smoke and failed CS71 model-mediated thin-wrapper baseline. |
| primary criterion | Wrapper passes canonicalization, ambiguity rejection, restart preservation, forbidden-artifact absence, and scorer-readability tests. |
| veto diagnostics | Wrapper overcanonicalizes ambiguous output; wrapper hides wrong decisions; wrapper requires product runtime; wrapper is excluded from baseline fairness. |
| explanatory diagnostics | Raw-to-canonical maps, fixture scorecards, wrapper report. |
| not concluded | Real model-mediated wrapper performance, AI Junior PI product capability, product differentiation. |
| preserving artifact | Phase 04 result and wrapper report. |

## Forbidden Claims And Actions

- Do not claim AI Junior PI product capability.
- Do not call external models unless Phase 06 has approved that execution.
- Do not simulate AI Junior PI product runtime.
- Do not let wrapper canonicalization override an unsafe or ambiguous decision.

## Exact Next-Phase Handoff Conditions

Advance to Phase 05 only if:

- wrapper local enforcement tests pass;
- ambiguity rejection is tested;
- scorer and wrapper agree on machine-contract fields;
- Phase 05 subplan defines benchmark-quality tests of the benchmark itself.

## Stop Conditions

Stop if wrapper enforcement cannot be tested locally, if the wrapper must use product/runtime calls, if ambiguity
policy requires a human decision, or if baseline fairness is broken.
