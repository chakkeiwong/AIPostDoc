# BGS Candidate-Delta Contract Gap-Closure Plan

Date: 2026-06-17

Master-program row: `0.859CE`

## Objective

Close the specific gap between:

```text
source-surpassing BGS derivation PDF + Round 9 post-C.96 YAML witness map
```

and:

```text
a scientifically usable, branch-preserving debug-precondition contract for the finite BGS candidate family
```

This plan does not attempt to create, edit, run, or debug a model file. It writes the missing
candidate-delta contract that a later debug contract would have to obey.

## Current Board State

The current BGS board is:

```text
EIGHT_CANDIDATES_RETAINED
PLANNING_LEADING_CANDIDATE_CAND_L64A_L68A_EQ8A
L64C_REMAINS_SOURCE_BOUNDARY_NOT_EXECUTABLE_CANDIDATE
ROUND_9_POST_C96_STATIC_YAML_WITNESS_FAMILIES_CLASSIFIED
NOT_FINAL_BGS_MODEL
```

The eight executable candidates remain:

```text
cand_l64a_l68a_eq8a
cand_l64a_l68a_eq8b
cand_l64a_l68b_eq8a
cand_l64a_l68b_eq8b
cand_l64b_l68a_eq8a
cand_l64b_l68a_eq8b
cand_l64b_l68b_eq8a
cand_l64b_l68b_eq8b
```

## Skeptical Plan Audit

| risk | audit verdict | repair in this plan |
| --- | --- | --- |
| Wrong baseline | PASS WITH GUARD | The baseline is not a synthetic model. The contract inherits GK/SW/OccBin/Boehl source-led derivation and finite-family evidence already produced. |
| Proxy metric treated as promotion | PASS WITH GUARD | First-ladder parser/steady/check evidence is only prior board state, not a promotion criterion. |
| Missing stop condition | PASS | Stop after contract, matrices, readiness verdict, close record, and focused local checks. |
| Unfair comparison | PASS | All eight candidates are carried; `L64-C` is retained as a source boundary, not silently dropped or fake-authored. |
| Hidden assumption | PASS WITH GUARD | YAML is a target/code witness, not an oracle. Round 9 obligations are common requirements, not proof of correctness. |
| Stale context | PASS | Plan consumes the 2026-06-17 Round 9 audit and the latest stuck ledger. |
| Command artifacts would not answer question | PASS | Artifacts answer the contract question directly: what must each candidate carry, which gaps remain, and whether debug authorization is ready. |
| Tempting wrong next move | FAIL IF TAKEN | Do not jump from finite-family report to runtime debugging; first carry post-C.96 full-system witnesses and unresolved derivation gaps into the candidate contract. |

Skeptical audit result:

```text
PLAN_PASSES_AFTER_SCOPE_REPAIR
EXECUTE_DOCUMENT_MODE_CONTRACT_ONLY
```

## Evidence Contract

| field | contract |
| --- | --- |
| scientific question | What exactly remains between the current source-surpassing derivation package and a debug-ready BGS candidate contract? |
| baseline/comparator | Existing eight-candidate family, planning-leading `cand_l64a_l68a_eq8a`, stuck ledger, Round 9 post-C.96 YAML witness map, and finite-family report. |
| primary pass criterion | A candidate-delta contract exists that maps each branch dimension, common post-C.96 witness family, and remaining stuck item to candidate impact and closure action. |
| veto diagnostics | Missing any of L64/L68/EQ8; dropping any of the eight candidates; promoting `L64-C` to a candidate without source equation; omitting flex/output-gap, observables, OBC constraint, or parafunc obligations; claiming final model/readiness. |
| explanatory diagnostics | Which gaps are branch-defining, common full-system obligations, derivation-needed before debug, or runtime-later checks. |
| non-conclusions | No final BGS model, branch truth, executable readiness, runtime readiness, or debug authorization. |
| preserved artifact | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_candidate_delta_contract_gap_closure_2026_06_17/` |

## Default And Assumption Audit

| material choice | provenance | justification | failure mode | early diagnostic | promotion status |
| --- | --- | --- | --- | --- | --- |
| Keep eight candidates | 0.859BC/0.859BE reports | No first-ladder or source evidence killed candidates | fake narrowing | candidate list check | baseline board state |
| Lead with `cand_l64a_l68a_eq8a` | 0.859BE ranking | strongest planning evidence on L64/L68/EQ8 | overclaiming as truth | non-claim and retained alternatives check | planning hypothesis |
| Treat Round 9 YAML families as common obligations | Round 9 audit | full system requires flex, helpers, constraints, observables, parafuncs | YAML-oracle mistake | YAML witness-not-oracle label in every matrix | reviewed witness obligation |
| No runtime/debugging | user direction and master policy | derivation/candidate contract gap remains | false progress by solver work | absence of new runtime artifacts | boundary |
| Gap classes | stuck ledger | makes next debug decision tractable | classifying away hard derivation | stoplight review | hypothesis ledger |

## Required Artifacts

Write under:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_candidate_delta_contract_gap_closure_2026_06_17/
```

Required files:

```text
candidate_delta_contract_from_source_surpassing_derivation.md
candidate_gap_closure_matrix.md
post_c96_witness_to_candidate_contract_matrix.md
remaining_gap_priority_and_stoplight.md
candidate_debug_authorization_readiness_verdict.md
common_sense_persona_read.md
close_record.md
```

## Execution Steps

1. Create the candidate-delta contract from existing source-led derivation, finite-family, and Round 9 evidence.
2. Classify every remaining stuck ledger item by candidate impact and closure action.
3. Convert the post-C.96 YAML witness families into common contract obligations across all eight candidates.
4. Decide whether debug authorization is ready, blocked, or conditionally ready with named preconditions.
5. Run focused local checks for required terms, candidate coverage, forbidden claims, and missing artifacts.
6. Write a close record with the honest verdict.

## Boundaries

Forbidden:

```text
NO_RUNTIME
NO_DYNARE_OR_PYDSGE_RUN
NO_MOD_EDIT
NO_YAML_EDIT
NO_CANDIDATE_GENERATION
NO_SIMULATION
NO_ESTIMATION
NO_BRANCH_TRUTH
NO_SINGLETON_CORRECTED_MODEL
NO_BGS_CORRECTNESS_CLAIM
NO_EXECUTABLE_READINESS_CLAIM
NO_RUNTIME_READINESS_CLAIM
NO_DEBUG_AUTHORIZATION_CLAIM
```

## Stop Conditions

Stop when:

```text
contract + matrices + stoplight + readiness verdict + common-sense read + close record exist
focused local checks pass
```

Stop earlier if any artifact would require new runtime/model/YAML action or would force a branch truth decision not supported by source evidence.
