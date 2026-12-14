# BGS Hypothesis Node Registry

Date: 2026-06-09

Scope:

```text
provisional node registry after whole-paper annotation; no model file, YAML edit, runtime, or
empirical claim
```

## Historical Correction After Baseline-Text Audit

The nodes below are useful routing seeds, not certified-correct hypothesis nodes. The first version
of this registry named reasonable ambiguity families and source locations, but it did not carry
node-by-node baseline text: source excerpts, predecessor equation text, or explicit baseline
equation statements sufficient to verify that each node is framed from the accepted SW/GK/BGS
foundation rather than from summary memory.

Corrected status:

```text
PROVISIONAL_NODE_SEEDS_PENDING_BASELINE_TEXT_GROUNDING
```

This was the immediate correction before the stronger disposition audit below. At that moment, the
registry could not be used to expand `BGS-NODE-L64-C75-SIGN` or any other node until the
baseline-text packet existed. The then-next action was:

```text
NODE_BASELINE_TEXT_GROUNDING_PASS
```

Required baseline-text fields for every node:

```text
node_id
BGS source excerpt or exact equation text/location
predecessor baseline text/equation anchor
code/YAML witness text when relevant
why the ambiguity follows from those texts
candidate worlds derived from the texts
what is still summary-only or not yet inspected
```

Failure labels:

```text
hypothesis_node_without_baseline_text
node_seed_misreported_as_correct_hypothesis
summary_memory_substituted_for_source_text
selected_node_expansion_before_text_grounding
```

## Disposition Audit Update

The baseline-text grounding instruction has been superseded by a stricter disposition-first audit:

```text
TREE_BASELINE_TEXT_AUDIT_AND_DISPOSITION_PASS_REPAIRED_AFTER_CLAUDE_REJECT_R1
```

Audit artifact:

```text
bgs_tree_baseline_text_audit_and_disposition_2026_06_09.md
```

The audit found that the first-pass registry mixed real unresolved model ambiguities with baseline
blocks, method/runtime guards, measurement flags, and deferred extensions. The live tree is now the
disposition-audited registry below. The original first-pass seed table is retained only as
provenance.

Claude hostile review round 01 rejected the first repair because the audit needed more decisive
baseline text, an explicit line64-versus-line68 priority comparison, state-definition tests for
CBL/QE demotions, a benchmark-scope rule for method/empirical demotions, and reopen criteria for
baseline-block demotions. Those repairs now live in the audit artifact.

## Disposition-Audited Live Registry

| node_or_seed_id | disposition | live role | status | next action |
| --- | --- | --- | --- | --- |
| `BGS-NODE-L64-C75-SIGN` | `EXPAND_AS_NEXT_NODE` | active hypothesis node | `live_next_source_grounded_branch_package` | expand printed-positive, YAML/Euler-negative, and C.75 timing-hazard worlds with no runtime/YAML edit; priority justified by pairwise line64-vs-line68 blocker comparison |
| `BGS-NODE-L68-C77-ASSET-BASE` | `KEEP_AS_HYPOTHESIS_NODE` | active sibling hypothesis node | `live_high_priority_sibling` | preserve source-favored `kb,bb` and YAML comparator `k,b`; expand after line 64 or if candidate authoring requires it because it is branch-preservable now |
| `BGS-NODE-EQ8-CAPITAL-LAW` | `KEEP_AS_HYPOTHESIS_NODE` | dormant source/code branch | `live_low_priority_macro_branch` | expand only if macro residual planning depends on SW/Pfeifer capital-law coefficient choice |
| `BGS-NODE-SW-MACRO-BLOCK` | `DEMOTE_TO_BASELINE_BLOCK` | predecessor substrate | `not_a_hypothesis_node` | use as SW/Pfeifer baseline and annotation substrate; reopen only for a named macro equation conflict beyond C.59 |
| `BGS-NODE-HH-DIRECT-HOLDINGS` | `DEMOTE_TO_BASELINE_BLOCK` | solved source-static substrate | `not_a_hypothesis_node` | use as evidence for holder-specific market clearing and line-68 distinction; reopen only if C.2/C.55-C.56/C.50-C.51/C.82-C.85 conflict with candidate rows |
| `BGS-NODE-CBL-SCALING` | `DEMOTE_TO_MEASUREMENT_OR_EXECUTABLE_CONVENTION_FLAG` | executable convention flag | `not_a_model_identity_node_after_state_definition_test` | carry `CBL_EXECUTABLE_CONVENTION_FLAG`; reopen only if scaling changes state definition or constraint sign |
| `BGS-NODE-QE-SCALING-OBSERVABLES` | `DEMOTE_TO_MEASUREMENT_OR_EXECUTABLE_CONVENTION_FLAG` | measurement flag | `not_a_model_identity_node_after_state_definition_test` | carry `QE_OBSERVABLE_MEASUREMENT_FLAG`; reopen only if measurement scaling changes state definitions or market clearing |
| `BGS-NODE-OBC-ZLB` | `DEMOTE_TO_BOUNDARY_OR_NO_RUN_GUARD` | method/runtime guard | `not_a_model_hypothesis_node_under_benchmark_scope_rule` | keep `OBC_ZLB_NO_RUN_GUARD`; reopen when constrained-solver semantics become the smallest remaining blocker after source-static rows are stable |
| `BGS-NODE-EMPIRICAL-METHOD-LAYER` | `DEMOTE_TO_BOUNDARY_OR_NO_RUN_GUARD` | method/empirical guard | `not_a_model_hypothesis_node_under_benchmark_scope_rule` | keep `EMPIRICAL_METHOD_NO_RUN_GUARD`; reopen only under an authorized runtime/replication plan with executable candidate |
| `BGS-NODE-HOUSEHOLD-HABIT-MRS` | `SPLIT_INTO_SMALLER_NODES` | dormant child seeds only | `not_current_active_node` | reopen only as `BGS-SEED-C57-HABIT-GROWTH-NORMALIZATION` or `BGS-SEED-H2M-RICARDIAN-MRS-MAPPING` if needed |
| `BGS-NODE-ENDOGENOUS-QE-APPENDIX-I` | `DEFER_AS_EXTENSION_NODE` | deferred extension | `outside_current_benchmark_spine` | revisit only after benchmark BGS spine is stable |

## Node Schema

Each node records a bounded ambiguity. A node can become dominant only after source evidence,
predecessor/literature consistency, and allowed tests support it. Dominant does not mean corrected,
executable, or empirically validated.

Allowed candidate worlds:

```text
literal_paper_world
derivation_from_primitives_world
yaml_code_witness_world
standard_literature_analogue_world
implementation_shortcut_or_source_generation_world
paper_error_or_code_bug_candidate_world_after_alternatives_fail
```

## Superseded First-Pass Seed Registry

The table below is retained as provenance for the provisional seeds. Its `status` column has been
superseded by the disposition-audited live registry above.

| node_id | parent_node_id | paper location | triggering ambiguity | baseline / steer-back anchor | candidate worlds | source/code witnesses | tests already run | allowed next tests | status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `BGS-NODE-L64-C75-SIGN` | `ROOT-BGS-BANK-SDF` | C.34, C.37, C.75, C.76; YAML line 64 | printed C.75 shows positive lagged deposit-rate term while YAML/Euler branch has negative `rd(-1)` | GK banker SDF, household Euler identity, C.24 repayment timing | literal printed positive; derivation/YAML negative; source-generation typo; implementation shortcut | rendered PDF page 57; YAML line 64; line-64 layout note | PDF layout reinspection; no-runtime timing audit | `NODE_BASELINE_TEXT_GROUNDING_PASS` before author-code/source records or algebra expansion | `provisional_seed_high_priority_needs_baseline_text` |
| `BGS-NODE-L68-C77-ASSET-BASE` | `ROOT-BGS-BANK-NETWORTH` | C.25/C.77; YAML line 68 | source equation refers to bank-held assets, YAML uses total `k,b` | GK new-bank net worth and market clearing with household/central-bank holdings | source bank-held; YAML aggregate alias; implementation shortcut; paper/code mismatch | C.25/C.77; YAML line 68; static line-68 diagnostic | static numeric difference when total and bank-held stocks differ | `NODE_BASELINE_TEXT_GROUNDING_PASS`; then inspect code-generation conventions if still needed | `provisional_seed_needs_baseline_text` |
| `BGS-NODE-CBL-SCALING` | `ROOT-BGS-LIQUIDITY` | C.27, C.41, C.71, C.76, C.81; YAML lines 56, 66, 133, 136, 155 | liquidity is source-static coherent but executable level/GDP-ratio/parser scaling is unvalidated | GK/GK2011 liquidity/credit policy lineage and BGS-specific extension | GDP-scaled process; level process; parser-scaled observable; implementation convention | liquidity note; YAML liquidity rows; BGS C.41/C.81 | source-static liquidity pass | `NODE_BASELINE_TEXT_GROUNDING_PASS`; runtime/parser-scaling only after model-spine authorization | `provisional_seed_source_static_pass_needs_text_packet` |
| `BGS-NODE-OBC-ZLB` | `ROOT-BGS-METHOD` | C.40, C.80, Appendix I; YAML constrained-rate rows | paper has max/ZLB notation but runtime/OBC semantics are method-layer, not source equation proof | GI2015 OccBin, Boehl-Strobel 2020, Boehl 2021 | literal max; pydsge/OBC method; OccBin comparator; complementarity placeholder | YAML constraints; local OccBin example; old OBC branch scorecard | old diagnostic branch scorecard rejects literal shortcut claims | `NODE_BASELINE_TEXT_GROUNDING_PASS`; no runtime until economic candidate rows are authorized | `provisional_method_seed_needs_text_packet` |
| `BGS-NODE-SW-MACRO-BLOCK` | `ROOT-BGS-MACRO` | C.7-C.21 and C.52-C.68 | SW macro rows are broad predecessor inheritance with BGS/GK interface points | SW2007/Pfeifer `.mod`, CEE/Gali | SW source-faithful; Pfeifer code witness; BGS static target witness | SW study-copy; BGS Appendix C; YAML macro rows | SW `.mod` study-copy and alignment | `NODE_BASELINE_TEXT_GROUNDING_PASS`; then fill specific compressed derivations where annotation flags opacity | `provisional_foundation_block_needs_text_packet` |
| `BGS-NODE-EQ8-CAPITAL-LAW` | `BGS-NODE-SW-MACRO-BLOCK` | BGS C.59 and SW/Pfeifer capital-law witness | SW source/code coefficient warning affects BGS capital accumulation branch | SW2007 source and Pfeifer code header discrepancy | source-favored coefficient; executable-witness coefficient; implementation convention | SW study-copy, row table RSP-009 | static planning branch selected with warning | `NODE_BASELINE_TEXT_GROUNDING_PASS`; keep branch flag; do not use as BGS correctness proof | `provisional_seed_needs_baseline_text` |
| `BGS-NODE-HH-DIRECT-HOLDINGS` | `ROOT-BGS-HOUSEHOLD-ASSETS` | C.2, C.5-C.6, C.50-C.56, C.82-C.85 | households directly hold capital/bonds with adjustment costs; holder-specific market clearing must be distinct | GK direct holdings and LSAP market clearing | source-static direct holdings; YAML row witness; omitted bridge details | MS00C3I mini-derivation; YAML rows 33-35, 76-77 | source-static local pass | `NODE_BASELINE_TEXT_GROUNDING_PASS`; no expansion unless later candidate branch breaks | `provisional_closed_for_static_planning_needs_text_packet` |
| `BGS-NODE-HOUSEHOLD-HABIT-MRS` | `ROOT-BGS-HOUSEHOLD` | C.1-C.6, C.52-C.57 | habit/growth notation and efficient-wage equation are source-compressed and old trees flagged possible C.57 normalization worlds | SW household block, textbook bridge | literal paper; SW analogue; notation-normalization alternatives | BGS C.52-C.57; old household hypothesis-tree warnings | not yet rederived in this BGS package | `NODE_BASELINE_TEXT_GROUNDING_PASS`; source-led derivation if C.52-C.57 becomes binding | `provisional_low_priority_needs_text_packet` |
| `BGS-NODE-QE-SCALING-OBSERVABLES` | `ROOT-BGS-MEASUREMENT` | C.41-C.43, C.82-C.85, C.94-C.96, observables | QE and liquidity are mapped to GDP-scaled observables, but measurement/parser/data semantics are no-run | GK LSAP balance sheet plus BGS measurement layer | source scaling; YAML observable convention; empirical data convention | liquidity note; household clearing note; YAML observables | static measurement mapping | `NODE_BASELINE_TEXT_GROUNDING_PASS`; inspect observable definitions only if measurement layer becomes next frontier | `provisional_measurement_seed_needs_text_packet` |
| `BGS-NODE-EMPIRICAL-METHOD-LAYER` | `ROOT-BGS-METHOD` | method sections, observables, estimation script, data | EnKF/MCMC/OBC/posterior claims are paper/method claims, not replicated evidence | Boehl-Strobel/Boehl method lineage | paper claim; code witness; no-run boundary | Trial A Workbench restart block; estimation script static witness | Workbench restart boundary patched; pydsge blocked | `NODE_BASELINE_TEXT_GROUNDING_PASS`; no runtime without explicit PI-authorized plan | `provisional_no_run_boundary_needs_text_packet` |
| `BGS-NODE-ENDOGENOUS-QE-APPENDIX-I` | `ROOT-BGS-EXTENSIONS` | Appendix I, I.1-I.2 | endogenous QE extension changes QE process rules at ZLB and nests benchmark at zero feedback | Sims-Wu style QE policy rules; BGS Appendix I | benchmark exogenous QE; endogenous QE extension; method/ZLB comparator | Appendix I text extract; no runtime | source annotation only | `NODE_BASELINE_TEXT_GROUNDING_PASS`; defer unless extension package selected after benchmark spine | `provisional_extension_seed_needs_text_packet` |

## Superseded First-Pass Expansion Scores

Scores are retained only as a record of the first-pass routing intuition. They are superseded by
`bgs_tree_baseline_text_audit_and_disposition_2026_06_09.md`. Do not use these scores to expand a
node.

| node_id | baseline closeness | mechanism centrality | branch discriminability | downstream value | cost/permission safety | weirdness penalty | total | expansion recommendation |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `BGS-NODE-L64-C75-SIGN` | 3 | 3 | 3 | 3 | 2 | 1 | 14 | likely first after text grounding; expansion suspended |
| `BGS-NODE-L68-C77-ASSET-BASE` | 3 | 3 | 2 | 2 | 3 | 0 | 13 | likely high-value after text grounding; expansion suspended |
| `BGS-NODE-CBL-SCALING` | 2 | 2 | 1 | 2 | 2 | 0 | 9 | source-static pass exists but text packet still required |
| `BGS-NODE-OBC-ZLB` | 2 | 3 | 1 | 3 | 0 | 1 | 9 | defer runtime; keep method boundary |
| `BGS-NODE-SW-MACRO-BLOCK` | 3 | 3 | 1 | 2 | 3 | 0 | 12 | use as annotation substrate, not a child issue |
| `BGS-NODE-EQ8-CAPITAL-LAW` | 3 | 2 | 2 | 2 | 3 | 0 | 12 | retain branch flag; not current blocker |
| `BGS-NODE-HH-DIRECT-HOLDINGS` | 3 | 2 | 1 | 1 | 3 | 0 | 9 | closed for static planning |
| `BGS-NODE-HOUSEHOLD-HABIT-MRS` | 2 | 2 | 1 | 1 | 3 | 0 | 8 | low-priority derivation node |
| `BGS-NODE-QE-SCALING-OBSERVABLES` | 2 | 2 | 1 | 2 | 2 | 0 | 9 | defer measurement/code scaling |
| `BGS-NODE-EMPIRICAL-METHOD-LAYER` | 1 | 1 | 0 | 1 | 0 | 2 | 0 | blocked without runtime authorization |
| `BGS-NODE-ENDOGENOUS-QE-APPENDIX-I` | 1 | 1 | 1 | 1 | 2 | 0 | 5 | extension deferred |

## Next Action After Disposition

```text
NEXT_ACTION: EXPAND_BGS_NODE_L64_C75_SIGN_SOURCE_GROUNDED_BRANCH_PACKAGE_AFTER_REVIEW_REPAIR
DISPOSITION_GATE: TREE_BASELINE_TEXT_AUDIT_AND_DISPOSITION_PASS_REPAIRED_AFTER_CLAUDE_REJECT_R1
LIVE_NODE_SET: BGS-NODE-L64-C75-SIGN; BGS-NODE-L68-C77-ASSET-BASE; BGS-NODE-EQ8-CAPITAL-LAW
DEMOTED_TO_BASELINE_OR_GUARDS: SW_MACRO; HH_DIRECT_HOLDINGS; CBL; OBC_ZLB; QE_OBSERVABLES; EMPIRICAL_METHOD; APPENDIX_I
```

Line 64 remains the highest-value next node after disposition audit, not because the old seed score
survived, but because it is the only hard unresolved source/code/sign conflict currently blocking
clean no-run model-spine policy.

## Non-Claims

```text
NO_SINGLETON_BGS_MODEL
NO_CORRECTED_BGS_MODEL
NO_EXECUTABLE_BGS_MOD
NO_DYNARE_RUNTIME_VALIDATION
NO_PYDSGE_RUNTIME_VALIDATION
NO_EMPIRICAL_REPLICATION
NO_THESIS_PROGRESS_OR_FINAL_PDF_CLAIM
NO_YAML_EDIT_AUTHORIZED
NO_PRODUCT_CAPABILITY_CLAIM
NO_IMPLEMENTATION_READINESS_CLAIM
NO_FUNDING_PANEL_READINESS_CLAIM
```
