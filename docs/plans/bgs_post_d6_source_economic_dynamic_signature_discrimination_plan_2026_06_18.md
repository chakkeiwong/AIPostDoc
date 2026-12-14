# BGS Post-D6 Source/Economic/Dynamic-Signature Discrimination Plan

Date: 2026-06-18

Master-program row: `0.859CQ`

## Objective

Execute the post-D6 document-mode gate:

```text
BGS_SOURCE_ECONOMIC_DYNAMIC_SIGNATURE_DISCRIMINATION_GATE
```

The endpoint question is:

```text
After D6 retained all eight finite executable candidates, which branch decisions are actually
supported by source evidence, economic interpretation, branch-stress signatures, and dynamic
diagnostic signatures, and what should the next final-report/debug boundary be?
```

This plan does not run Dynare, pydsge, OccBin, simulation, estimation, likelihood, posterior,
MCMC/HMC, empirical data, YAML edits, `.mod` edits, candidate generation, candidate repair, or
source rewriting.

## Input Artifacts

| role | path |
| --- | --- |
| D6 result | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_eight_candidate_d6_comparator_rerun_2026_06_18/d6_result.md` |
| D6 candidate matrix | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_eight_candidate_d6_comparator_rerun_2026_06_18/candidate_ladder_matrix.md` |
| D6 next boundary | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_eight_candidate_d6_comparator_rerun_2026_06_18/next_boundary.md` |
| prior survivor discrimination gate | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_survivor_source_dynamic_signature_discrimination_gate_2026_06_14/` |
| branch-stress residual matrix | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_branch_stress_residual_sensitivity_portfolio_gate_2026_06_13/residual_signature_matrix.md` |
| D3-D4 same-candidate residual matrix | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d3_d4_residual_only_2026_06_17/residual_signature_matrix.md` |
| candidate-delta contract | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_candidate_delta_contract_gap_closure_2026_06_17/candidate_delta_contract_from_source_surpassing_derivation.md` |
| source math delta atlas | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_source_math_baseline_delta_atlas_2026_06_14/bgs_delta_ambiguity_atlas.md` |
| L64 dependency package | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_l64a_sdf_dependency_propagation_2026_06_12/` |
| historical witness packages | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/` |

## Output Package

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_post_d6_source_economic_dynamic_signature_discrimination_2026_06_18/
```

Required artifacts:

```text
runbook.md
input_manifest.md
post_d6_board_state.md
branch_evidence_matrix.md
source_economic_dynamic_signature_discrimination.md
candidate_retention_and_ranking_decision.md
l64c_boundary_status.md
final_report_update_or_next_debug_boundary.md
local_check_record.md
claude_review.md, if Claude is available
close_record.md
next_boundary.md
```

## Skeptical Plan Audit

| risk | audit verdict | repair in this plan |
| --- | --- | --- |
| Wrong baseline | PASS | Baseline is the full eight-candidate family after D6, not only the planning-leading candidate. |
| Proxy metric promoted | PASS WITH HARD GUARD | D6 parser/resid/steady/check/model_diagnostics survival is treated as non-discriminating diagnostic evidence only. |
| Missing stop condition | PASS | Stop after the branch matrix, ranking/retention decision, boundary recommendation, checks, review, and close record. |
| Unfair comparison | PASS | Every finite candidate remains present; `L64-C` remains a source-boundary item, not a fake ninth executable candidate. |
| Hidden assumption | PASS WITH GUARD | YAML is a strong target/code witness but not an oracle; source-static and predecessor evidence can keep alternatives live. |
| Stale context | PASS | Consumes D6 dated 2026-06-18 and carries prior 2026-06-14/17 discrimination artifacts as sources, not final authority. |
| Commands would not answer question | PASS | No new runtime command is planned because runtime diagnostics have already failed to prune the family. |
| Endpoint drift | PASS WITH GUARD | The package must answer the final-report/debug-boundary question, not merely increase artifact count. |

Skeptical audit result:

```text
PLAN_PASSES_FOR_DOCUMENT_MODE_POST_D6_DISCRIMINATION_WITH_LIMITS
```

## Evidence Contract

| field | contract |
| --- | --- |
| scientific question | Given D6 retained all eight finite candidates, what branch ranking and retention policy is justified by source evidence, economic meaning, branch-stress signatures, and dynamic signatures? |
| exact baseline/comparator | Eight finite candidates `L64 A/B x L68 A/B x EQ8 A/B`, with `L64-C` carried as a non-executable source boundary. |
| primary pass criterion | A source/economic/dynamic-signature matrix exists for L64, L68, EQ8, guards, and all eight candidates, with a next boundary that would move toward a defensible final report or separately authorized debug step. |
| veto diagnostics | Any missing candidate; any fake `L64-C` executable authoring; any runtime/YAML/`.mod` edit; any branch truth, singleton corrected model, BGS correctness, OBC/ZLB, simulation, estimation, empirical, executable-readiness, or runtime-readiness claim. |
| explanatory diagnostics | D6 survival, D3-D4 residual signatures, branch-stress residual signatures, prior dynamic caution flags, source-code witness status, and economic consequence of each branch. |
| non-conclusions | No branch truth, no final BGS model, no corrected singleton, no BGS correctness, no OBC/ZLB validation, no simulation/estimation validity, no empirical replication, no executable/runtime readiness. |
| preserved artifact | The output package listed above plus master row `0.859CQ`. |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| Keep all eight finite candidates | D6 accepted all eight | D6 did not provide a pruning criterion | false narrowing | candidate coverage check | baseline board state |
| Keep `cand_l64a_l68a_eq8a` as planning-leading | 0.859BE/CE/CN evidence | strongest combined planning weight across source/code/economic evidence | overclaiming as true model | non-claim and retained-family checks | planning hypothesis |
| Treat L64-A as leading but not source-certified | L64 dependency package and C.75 conflict | code/Euler timing coherence supports A while printed source keeps B/C live | YAML oracle error | L64-B/L64-C retention check | reviewed hypothesis |
| Treat L68-A as source-static favored | C.25/C.77 witness packages and delta atlas | bank-held asset base is economically holder-specific in BGS | deleting YAML total-asset comparator | L68-B retention check | planning hypothesis |
| Treat EQ8-A as BGS target favored | BGS/YAML capital-law witness and delta atlas | target BGS source/YAML include the factor | calling SW/Pfeifer wrong | EQ8-B retention check | planning hypothesis |
| No new runtime | D6 non-discrimination result | another identical diagnostic ladder would not answer branch truth | fake progress by rerun | no runtime artifacts present | hard boundary |

## Execution Steps

1. Create the post-D6 package.
2. Record input manifest and post-D6 board state.
3. Write branch evidence matrix covering L64, L68, EQ8, CBL/OBC/QE guards, and dynamic/runtime signatures.
4. Write source/economic/dynamic-signature discrimination narrative.
5. Write candidate retention/ranking decision for all eight finite candidates.
6. Write `L64-C` boundary status.
7. Write final-report/debug-boundary recommendation.
8. Run local checks for required artifacts, required branch labels, forbidden claims/actions, and candidate coverage.
9. Ask Claude for a bounded read-only review if available.
10. Patch any fixable issues, then write close record and next boundary.
11. Update master row `0.859CQ`.

## Boundaries

Forbidden:

```text
NO_RUNTIME
NO_DYNARE_OR_PYDSGE_RUN
NO_OCCBIN_OR_ZLB_METHOD_RUN
NO_SIMULATION
NO_ESTIMATION
NO_LIKELIHOOD_OR_POSTERIOR
NO_MCMC_OR_HMC
NO_EMPIRICAL_DATA_OR_CODE
NO_YAML_EDIT
NO_SOURCE_MOD_EDIT
NO_CANDIDATE_GENERATION
NO_CANDIDATE_REPAIR
NO_FAKE_L64C_AUTHORING
NO_BRANCH_TRUTH
NO_SINGLETON_CORRECTED_MODEL
NO_BGS_CORRECTNESS_CLAIM
NO_EXECUTABLE_READINESS_CLAIM
NO_RUNTIME_READINESS_CLAIM
```

## Stop Conditions

Stop successfully when the package writes the required decision artifacts, checks pass, and the
close record names the next boundary.

Stop as blocked if a branch cannot be ranked or retained without new source retrieval, runtime,
model-file edits, YAML edits, or a human scientific choice.
