# Predecessor Derivation Workplan

Date: 2026-06-07

Objective:

```text
derive borrowed predecessor models before producing BGS candidate worlds
```

## Ordered Work Packages

| package_id | package | prerequisite | output | pass condition |
| --- | --- | --- | --- | --- |
| `PDW-001` | SW2007 executable baseline acquisition or no-fetch certificate | current package | reliable SW2007 `.mod` locally stored or precise blocker | `COMPLETE_AFTER_FOLLOWUP_SOURCE_ACQUISITION`; not run |
| `PDW-002` | SW2007 `.mod` study-copy and source alignment | `PDW-001` | SW equation order, notation, code block map, BGS macro-block alignment | `COMPLETE_LOCAL_PASS`; macro backbone can be read from source and `.mod` without BGS YAML guessing |
| `PDW-003` | GK2011/GK2013 bank/QE graft derivation | accepted GK foundation and source-math package | bank balance sheet, incentive, leverage, net worth, QE asset-return derivation package | `COMPLETE_REVIEWED_LOCAL_PASS`; bank/QE graft sequence and interface blockers accepted narrowly by Claude |
| `PDW-004` | SW + GK interface contract | `PDW-002`, `PDW-003` | timing, state/control, return, resource, and notation interface map | `COMPLETE_REVIEWED_LOCAL_PASS`; candidate BGS worlds can be created only inside a controlled candidate-world package for named accepted interface breaks |
| `PDW-005` | BGS controlled candidate-world registry | `PDW-004` | branch registry for source-faithful/code-faithful static candidates and diagnostics | `COMPLETE_REVIEWED_BRANCH_REGISTRY_ONLY`; candidate worlds named without runtime or singleton-correctness claims |
| `PDW-006` | static residual diagnostic execution plan | `PDW-005` | separate no-runtime static diagnostics on `BGS-CW-A` and `BGS-CW-B` | `COMPLETE_LOCAL_PASS_PENDING_REVIEW`; eq. (8) and line 68 favor source-faithful branch; line 64 required follow-up timing derivation |
| `PDW-007` | line-64 banker-SDF timing audit | `PDW-006` | focused audit of BGS C.75/YAML line-64 timing | `COMPLETE_REVIEWED_UNRESOLVED_NO_RUNTIME_CERTIFICATE`; `rd(-1)` plausible but not certified because C.75 is hazardous |
| `PDW-008` | BGS controlled delta package | `PDW-007` | liquidity, observables, shocks, ZLB/OBC, line-68 mismatch, estimation-layer deltas | BGS deltas separated from predecessor baseline |
| `PDW-009` | single candidate model spine v0 | `PDW-007` | one candidate spine document with branch choices and binary readiness verdict | `COMPLETE_LOCAL_PENDING_REVIEW`; verdict `NOT_READY_MISSING_NAMED_EQUATION_BLOCKS` |
| `PDW-010` | household/direct-holdings and market-clearing mini-derivation | `PDW-009` | focused mapping of GK/BGS direct holdings to YAML lines 33-35 and 75-77 | `COMPLETE_LOCAL_PASS`; direct-holdings rows are source-static specifiable |
| `DOC-CHK` | documentation-stage rendered checkpoint | `PDW-010` or any documentation-stage writing block of 3-4 hours | one PI-readable checkpoint PDF plus common-sense persona read | `COMPLETE_DIAGNOSTIC_PASS`; checkpoint asks whether work is converging to a candidate model spine; not a thesis/final-PDF progress claim |
| `PDW-011` | row-level source-static candidate-spine model-planning table | `PDW-010`, `DOC-CHK` | one compact table with source equation/location, YAML witness, timing, branch status, runtime status, and unresolved flags | `COMPLETE_STATIC_PLANNING_PASS`; model-file still blocked by line 64, liquidity scaling, and method/runtime |
| `PDW-012` | liquidity `cbl` scaling source-static note | `PDW-011` | focused mapping of BGS C.27/C.71/C.76/C.81 and YAML liquidity rows | determine whether liquidity scaling can be specified or must carry unresolved scaling flag |
| `JPI-BGS-2026-06-08-A` | bundled junior-PI source-static execution | `PDW-011` | liquidity scaling note, row-table status update, model-file readiness gate, execution record | `COMPLETE_PARTIAL_PASS`; no-run model-file planning document allowed with blocking flags |
| `JPI-BGS-NEXT-NO-RUN-MODEL-FILE-PLAN` | bundled no-run model-file planning block | `JPI-BGS-2026-06-08-A` | no-run model-file planning document, line-64 unresolved-row policy, line-68 branch policy, runtime gate specification | `COMPLETE_NO_RUN_PLANNING_PASS`; no `.mod`/YAML creation or runtime |
| `PATH-A-L64` | source line-64 layout reinspection | `JPI-BGS-NEXT-NO-RUN-MODEL-FILE-PLAN` | source/PDF layout decision for BGS C.75/YAML line 64 | certify, keep unresolved, or escalate to author-code/runtime evidence |
| `PATH-B-NORUN-PLAN-REVIEW` | no-run model-file plan review and PI checkpoint | `PATH-A-L64` | checkpoint review of line-64/line-68/`cbl`/OBC policies and next-frontier decision | `COMPLETE_NO_RUN_PLAN_SURFACE_ACCEPTED_ONLY`; candidate authoring deferred pending PATH-C |
| `TREE-CTRL-001` | BGS whole-paper annotation and hypothesis-tree controller | `PATH-B-NORUN-PLAN-REVIEW` plus common-sense audit | controller repair that demotes line-64-only PATH-C to a child node and restores baseline-anchored hypothesis-tree expansion | `CONTROLLER_CREATED`; next frontier is whole-paper annotation plus node registry |
| `TREE-ANNOT-001` | whole-paper annotated BGS companion | `TREE-CTRL-001` | section-by-section and Appendix C/I annotation with source role, predecessor anchor, YAML/code witness, ambiguity status, and linked node id | required before line-specific child-node expansion can be treated as the main research frontier |
| `TREE-NODE-001` | BGS hypothesis-node registry | `TREE-ANNOT-001` | finite candidate worlds for ambiguities: literal paper, derivation, YAML/code, standard-literature, implementation shortcut, paper/code-error candidate | rank nodes and expand highest-value safe node without model authoring or runtime |
| `PATH-C-L64-AUTHOR-SOURCE` | author-code/source-erratum inspection for line 64 | `TREE-ANNOT-001`, `TREE-NODE-001`, and `BGS-NODE-L64-C75-SIGN` selected for expansion | line-64 witness comparison across printed C.75, YAML, author code, repository history, and errata/access records | child node only; decide whether line-64 branch survives, not whether candidate authoring is globally ready |

## Completed Two-Hour Block

```text
MS00C3B_SW2007_MOD_STUDY_COPY_AND_CODE_ALIGNMENT
```

Tasks:

1. Read `Smets_Wouters_2007_45.mod` beside the SW2007 technical note and text extract.
2. Map variables, shocks, observables, and model equations to SW2007 equations (1)-(15) and appendix
   blocks.
3. Record the file header's paper/code discrepancy notes as study-copy warnings.
4. Map SW `.mod` macro blocks to BGS YAML macro blocks without treating BGS YAML as source truth.
5. Do not run Dynare or pydsge in this step.

Completed artifact:

```text
sw2007_mod_study_copy/
```

## Completed Autonomous Block

```text
MS00C3C_GK_BANK_QE_GRAFT_DERIVATION_PLAN
```

Tasks:

1. Use the accepted GK2013 foundation and existing BGS extension package.
2. Derive the GK/BGS bank balance sheet, incentive constraint, shadow values, leverage, net worth,
   QE asset-purchase, liquidity, and long-bond rows.
3. Map the result to BGS YAML lines 50-78 without treating the YAML as source truth.
4. Record the open SW-GK interface issues for q, capital, returns, rates, resources, timing, and
   observables.

Completed artifact:

```text
gk_bank_qe_graft_derivation/
```

Review artifact:

```text
docs/plans/reviews/bgs_gk_bank_qe_graft_2026_06_07/review_round_01_accept.md
```

## Current Autonomous Block

```text
MS00C3D_SW_GK_INTERFACE_CONTRACT
```

Tasks:

1. Resolve or branch the q/capital asset price interface.
2. Resolve the rate taxonomy and timing interface.
3. Resolve capital stock/services/holdings notation.
4. Resolve resource, output-gap, and observable interfaces.
5. Record candidate breaks for SW equation (8), BGS/YAML line 64 timing, and BGS/YAML line 68.

Current artifact:

```text
sw_gk_interface_contract/
```

Status:

```text
COMPLETE_REVIEWED_LOCAL_PASS
```

Review artifact:

```text
docs/plans/reviews/bgs_sw_gk_interface_contract_2026_06_07/review_round_01_accept.md
```

## Candidate Search Boundary

Candidate BGS worlds remain blocked until:

```text
SW2007 macro backbone source/code alignment exists
GK bank/QE graft derivation exists
SW-GK interface contract exists
controlled candidate-world registry names the branch
BGS delta contract names the unresolved break
```

Allowed future candidate triggers:

- source-paper typo or omission after predecessor mapping;
- code-paper mismatch after source/code alignment;
- timing/interface conflict between SW and GK blocks;
- BGS-specific liquidity or observable delta that cannot be inherited from predecessors;
- OBC/ZLB method-layer ambiguity after economic baseline is fixed.

## Workplan Verdict

```text
NEXT_DERIVATION_PACKAGE_IDENTIFIED
SW2007_MOD_STUDY_COPY_COMPLETED_LOCAL_PASS
GK_BANK_QE_GRAFT_COMPLETED_REVIEWED_LOCAL_PASS
SW_GK_INTERFACE_CONTRACT_COMPLETED_REVIEWED_LOCAL_PASS
CONTROLLED_CANDIDATE_WORLD_REGISTRY_REQUIRED_NEXT
CANDIDATE_SEARCH_REMAINS_BLOCKED
RUNTIME_DEBUGGING_REMAINS_BLOCKED
CONTROLLED_CANDIDATE_WORLD_REGISTRY_REVIEWED_BRANCH_REGISTRY_ONLY
STATIC_RESIDUAL_DIAGNOSTIC_EXECUTION_PLAN_REQUIRED_NEXT
STATIC_RESIDUAL_DIAGNOSTIC_PASS_COMPLETED_LOCAL_PENDING_REVIEW
LINE64_TIMING_AUDIT_COMPLETED_UNRESOLVED_NO_RUNTIME_CERTIFICATE_PENDING_REVIEW
MS00C3I_HOUSEHOLD_DIRECT_HOLDINGS_LOCAL_PASS
PI_READABLE_CHECKPOINT_PDF_2026_06_08_COMPILED
COMMON_SENSE_PERSONA_READ_2026_06_08_PASS
ROW_LEVEL_SOURCE_STATIC_CANDIDATE_SPINE_MODEL_PLANNING_TABLE_REQUIRED_NEXT
PDW011_ROW_LEVEL_TABLE_CREATED_STATIC_PLANNING_PASS
MODEL_FILE_NOT_READY_DUE_TO_L64_LIQUIDITY_METHOD_RUNTIME_BLOCKERS
LIQUIDITY_CBL_SCALING_SOURCE_STATIC_NOTE_REQUIRED_NEXT
JPI_BGS_2026_06_08_A_BUNDLED_EXECUTION_REQUIRED_NEXT
PDW012_LIQUIDITY_CBL_SOURCE_STATIC_PLANNING_PASS_WITH_EXECUTABLE_CONVENTION_FLAG
ROW_TABLE_UPDATED_AFTER_PDW012_STATIC_PLANNING_PASS
SOURCE_STATIC_MODEL_FILE_READINESS_GATE_PARTIAL_PASS
NO_RUN_MODEL_FILE_PLANNING_DOCUMENT_ALLOWED_WITH_BLOCKING_FLAGS
JPI_BGS_NEXT_NO_RUN_MODEL_FILE_PLAN_REQUIRED_NEXT
NO_RUN_MODEL_FILE_PLANNING_DOCUMENT_CREATED
CLEAN_MODEL_FILE_CREATION_STILL_NOT_AUTHORIZED
PATH_A_SOURCE_LINE64_LAYOUT_REINSPECTION_WAS_REQUIRED_AND_NOW_EXECUTED
PATH_A_SOURCE_LINE64_LAYOUT_REINSPECTION_COMPLETED
C75_PDF_LAYOUT_CONFIRMS_POSITIVE_PRINTED_RD_LAG
LINE64_TWO_BRANCH_QUARANTINE_REQUIRED
PATH_B_NO_RUN_MODEL_FILE_PLAN_REVIEW_AND_PI_CHECKPOINT_COMPLETED
NO_RUN_MODEL_FILE_PLAN_ACCEPTED_AS_PLANNING_SURFACE_ONLY
CANDIDATE_AUTHORING_PLAN_DEFERRED_PENDING_AUTHOR_CODE_SOURCE_ERRATUM_INSPECTION
COMMON_SENSE_AUDIT_DEMOTED_PATH_C_TO_CHILD_NODE
BGS_WHOLE_PAPER_ANNOTATION_AND_HYPOTHESIS_TREE_CONTROLLER_CREATED
BGS_WHOLE_PAPER_ANNOTATION_AND_HYPOTHESIS_TREE_GATE_REQUIRED_NEXT
STATIC_DIAGNOSTICS_AND_LINE64_NO_RUNTIME_CERTIFICATE_REVIEW_ACCEPTED
SINGLE_CANDIDATE_MODEL_SPINE_V0_COMPLETED_LOCAL_PENDING_REVIEW
HOUSEHOLD_DIRECT_HOLDINGS_AND_MARKET_CLEARING_MINI_DERIVATION_REQUIRED_NEXT
DOCUMENTATION_STAGE_RENDERED_CHECKPOINT_RULE_INSTALLED
```
