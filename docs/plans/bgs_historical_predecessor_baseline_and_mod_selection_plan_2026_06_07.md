# BGS Historical Predecessor Baseline And `.mod` Selection Plan

Date: 2026-06-07

Workspace:

```text
/home/chakwong/python/DynareMCP
```

## Objective

Install the correct academic reconstruction frontier for BGS:

```text
historical/predecessor forensic work
-> closest executable/source baseline
-> predecessor derivations
-> controlled BGS deltas
-> candidate worlds only where predecessor+BGS mapping breaks
```

The goal is not to debug pydsge or invent a singleton BGS model now. The goal is to identify the
best historically grounded starting model, preferably with a working Dynare `.mod`, and to map BGS
equation families to the predecessor models it borrowed from before candidate search resumes.

## Current Verdict Being Installed

```text
NO_SINGLETON_BGS_MODEL_YET_PORTFOLIO_CONSOLIDATION_REQUIRED
HISTORICAL_FORENSIC_PREDECESSOR_GATE_BEFORE_CANDIDATE_SEARCH
PREDECESSOR_LINEAGE_FIRST_RECONSTRUCTION_REQUIRED
PYDSGE_RUNTIME_GATE_DEFERRED_PENDING_PREDECESSOR_BASELINE_MODEL
```

## Skeptical Plan Audit

| risk checked | verdict |
| --- | --- |
| wrong baseline | previous runtime plan treated BGS YAML as the active baseline; this plan makes BGS YAML an audit witness until lineage is established |
| proxy metrics | source counts, row counts, and static YAML diagnostics cannot certify a BGS model |
| missing stop condition | stop before pydsge/Dynare runtime work, candidate generation, or thesis/PDF claims if predecessor lineage and executable baseline are missing |
| unfair comparison | rank candidate baselines on separate criteria rather than declaring the first available `.mod` the winner |
| hidden assumptions | likely baseline path `SW2007 .mod backbone + GK bank/QE graft` is a hypothesis, not a fact |
| stale context | uses current Snapshot 08 GK2013 foundation, BGS extension package, local textbooks, and known old candidate portfolio as inputs |
| environment mismatch | no solver-stack install is needed for this plan; ResearchAssistant may be used for local source parsing only |
| artifacts answer question | required outputs directly answer what model to start from and what must be derived before BGS candidates |

Audit verdict:

```text
PLAN_PASSES_AFTER_DEFERRING_PYDSGE_RUNTIME_AND_CANDIDATE_SEARCH
```

## Evidence Contract

| field | value |
| --- | --- |
| question | What is the closest known predecessor/executable baseline for reconstructing BGS, and what source lineage must be derived before candidate BGS models are generated? |
| baseline/comparator | current state: GK2013 foundation exists, BGS extension slices exist, old Stopguard300 candidates exist, but no singleton BGS model or closest executable baseline has been accepted |
| primary criterion | produce inspected predecessor-lineage matrix, executable `.mod`/code ranking, and selected baseline path with explicit delta contract |
| veto diagnostics | no inspected predecessor equations; no executable/code witness ranking; BGS YAML promoted as conceptual baseline; pydsge/runtime work resumed; candidate model search starts before lineage matrix |
| explanatory diagnostics | textbook support map, ResearchAssistant parsing feasibility, old candidate portfolio disposition, static BGS/YAML mismatch notes |
| not concluded even if pass | no corrected BGS model, no executable BGS `.mod`, no pydsge/OBC validation, no empirical replication, no thesis progress, no final/thesis PDF claim; a bounded PI-readable checkpoint PDF is allowed only under the documentation-stage checkpoint rule |
| artifact preserving result | this plan plus the planned BGS predecessor baseline package under `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/` |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | promotion status |
| --- | --- | --- | --- | --- | --- |
| SW2007 Dynare `.mod` as likely macro backbone | BGS uses a medium-scale NK/SW-style macro environment; Pfeifer-style SW2007 `.mod` files are common executable witnesses | gives a known executable broad macro carrier | SW may not be closest to BGS implementation details or notation | inspect BGS citations/equations and `.mod` blocks before selection | hypothesis |
| GK2011/GK2013 as bank/QE mechanism foundation | accepted Snapshot 08 GK2013 foundation and BGS source lineage | BGS borrows the financial intermediary/QE mechanism family | GK2013 alone lacks full SW macro backbone and exact BGS empirical layer | line-by-line lineage matrix | reviewed baseline component |
| OccBin/ZLB examples as method layer only | BGS uses ZLB/OBC machinery; OccBin examples provide code patterns | separates policy constraint method from economic baseline | method code could be mistaken for model baseline | rank as method layer, not primary baseline | hypothesis |
| BGS YAML as audit witness | local source/code evidence and static line-68 diagnostic | useful for code-paper mismatch and later delta tests | YAML parser conventions may drive model guesses prematurely | require lineage matrix before YAML-driven candidates | audit witness |
| local textbooks under `.localsources/textbooks` | user-provided source corpus | supports first-year derivation gaps and toolkit bridges | textbook exposition could replace source-led predecessor derivation | map each use to a source transition/gap | support source |
| ResearchAssistant under `/home/chakwong/python/ResearchAssistant` | user-provided tool location | can help parse/store/source-inspect PDFs and citations | tool use may become ceremony if outputs are not inspected | run only bounded source extraction tasks with artifact outputs | optional aid |

## Planned Output Package

Create:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/
  README.md
  bgs_borrowed_model_lineage_matrix.md
  executable_baseline_source_registry.md
  closest_known_mod_ranking.md
  predecessor_derivation_workplan.md
  textbook_and_researchassistant_source_support_plan.md
  bgs_delta_contract_from_baseline.md
  old_candidate_portfolio_disposition.md
  pydsge_runtime_deferment_certificate.md
```

Continuation packages created after the initial two-hour block:

```text
sw2007_mod_study_copy/
gk_bank_qe_graft_derivation/
sw_gk_interface_contract/
bgs_controlled_candidate_worlds/
```

Review records:

```text
docs/plans/reviews/bgs_sw2007_mod_study_copy_2026_06_07/review_round_01_accept.md
docs/plans/reviews/bgs_gk_bank_qe_graft_2026_06_07/review_round_01_accept.md
docs/plans/reviews/bgs_sw_gk_interface_contract_2026_06_07/review_round_01_accept.md
docs/plans/reviews/bgs_controlled_candidate_world_registry_2026_06_07/review_round_01_accept.md
```

## Autonomous Two-Hour Execution Block

This is the default unsupervised execution slice after this plan is accepted. It is designed to
change the BGS reconstruction frontier without requiring PI steering and without drifting into
pydsge/runtime debugging.

| timebox | action | artifact | pass condition |
| --- | --- | --- | --- |
| 0-15 minutes | create package shell and record non-claims | `README.md` | package states no singleton BGS model, no pydsge runtime, no executable validation, no thesis/PDF progress |
| 15-45 minutes | inspect local source/code/tool inventory | `executable_baseline_source_registry.md` | local `.mod`, YAML, source, textbook, old-candidate, and ResearchAssistant status are recorded with blockers |
| 45-80 minutes | map BGS equation families to borrowed predecessor models | `bgs_borrowed_model_lineage_matrix.md` | major BGS blocks have predecessor/source status or explicit unknown/blocker |
| 80-110 minutes | rank closest known `.mod`/code baselines | `closest_known_mod_ranking.md` | one closest-baseline hypothesis is selected with scores and non-claims |
| 110-120 minutes | record deferment and next derivation package | `pydsge_runtime_deferment_certificate.md`, `predecessor_derivation_workplan.md` | next source-led derivation package is named; pydsge remains deferred |

Success criterion:

```text
closest_executable_baseline_hypothesis_selected
predecessor_lineage_matrix_started_with_major_blocks
pydsge_runtime_debugging_remains_deferred
next_derivation_package_identified
```

Failure/blocker criterion:

```text
closest_executable_baseline_missing_after_local_inventory
predecessor_lineage_too_thin_for_candidate_search
external_code_fetch_needed_before_ranking_can_be_strong
```

## Autonomous Continuation Status

Date: 2026-06-07

The initial plan was extended after the first package passed. The live execution package now records
the continuation sequence:

```text
PDW-001 SW2007 executable baseline acquisition
PDW-002 SW2007 .mod study-copy and source alignment
PDW-003 GK2011/GK2013 bank/QE graft derivation
PDW-004 SW + GK interface contract
PDW-005 BGS controlled candidate-world registry
PDW-006 static residual diagnostic execution plan
PDW-007 line-64 banker-SDF timing derivation
PDW-008 BGS controlled delta package
```

Completed and reviewed:

```text
SW2007_MOD_STUDY_COPY_COMPLETED_LOCAL_PASS
GK_BANK_QE_GRAFT_COMPLETED_REVIEWED_LOCAL_PASS
SW_GK_INTERFACE_CONTRACT_COMPLETED_REVIEWED_LOCAL_PASS
CONTROLLED_CANDIDATE_WORLD_REGISTRY_REVIEWED_BRANCH_REGISTRY_ONLY
STATIC_RESIDUAL_DIAGNOSTIC_PASS_COMPLETED_LOCAL_PENDING_REVIEW
LINE64_TIMING_AUDIT_COMPLETED_UNRESOLVED_NO_RUNTIME_CERTIFICATE_PENDING_REVIEW
STATIC_DIAGNOSTICS_AND_LINE64_NO_RUNTIME_CERTIFICATE_REVIEW_ACCEPTED
```

Current next step:

```text
MS00C3I_HOUSEHOLD_DIRECT_HOLDINGS_AND_MARKET_CLEARING_MINI_DERIVATION
-> PI_READABLE_CHECKPOINT_PDF_2026_06_08
-> COMMON_SENSE_PERSONA_READ_2026_06_08
```

Execution boundary:

```text
no .mod generation
no YAML edit
no Dynare run
no pydsge run
no empirical/posterior claim
no thesis/PDF progress claim
```

## Documentation-Stage Rendered Checkpoint Rule

This rule applies only after a documentation-stage writing block starts. It does not change the
current no-runtime model-spine boundary and does not authorize a thesis/final-PDF progress claim.

After every 3-4 hours of documentation-stage execution, stop broad artifact production and create
one rendered checkpoint:

```text
draft_checkpoint_<date_or_block>.pdf
common_sense_persona_read_<date_or_block>.md
```

The checkpoint question is:

```text
Are we becoming clearer and closer to a defensible candidate BGS model spine, or are we drifting
into artifact production?
```

The common-sense read must use a few reasonable personas, at minimum:

```text
macro-finance reader
DSGE/Dynare replication reader
skeptical junior PI
good-math-but-not-BGS-specialist reader
```

Each persona must answer:

1. What is the candidate model spine now?
2. Which equations or branches are still blocking it?
3. What is confusing, padded, or not reader-facing?
4. Would the next 3-4 hours be better spent writing, deriving, cutting, or inspecting source/code?

Pass condition:

```text
the rendered PDF and persona read identify whether the work is converging toward a candidate model
spine; page count, artifact count, review count, or honest non-claims alone do not count.
```

Failure labels:

```text
documentation_checkpoint_missing_after_4h
draft_pdf_without_common_sense_read
persona_read_substituted_for_model_spine_progress
artifact_count_drift_detected
documentation_stage_not_yet_authorized_for_pdf
```

The plan drift being repaired here is that the original top-level plan stopped at the first
predecessor-baseline selection block, while the live package had already advanced to reviewed
candidate-branch registry status. The top-level plan now records the same next frontier as the live
package.

## Checkpoint Execution Patch

Date: 2026-06-08

The senior-PI checkpoint request is now part of the plan. The next bounded execution sequence is:

```text
MS00C3I_HOUSEHOLD_DIRECT_HOLDINGS_AND_MARKET_CLEARING_MINI_DERIVATION
-> one integrated PI-readable checkpoint `.tex`/`.pdf`
-> one common-sense persona read
```

Skeptical execution audit:

| risk checked | checkpoint verdict |
| --- | --- |
| wrong baseline | use SW2007/GK2013/BGS source anchors and YAML only as static witness; do not start from pydsge |
| proxy metrics | PDF/page count and persona acceptance cannot certify a model |
| missing stop condition | stop at `CHECKPOINT_NOT_READY_FOR_MODEL_FILE` if line 64, liquidity scaling, or runtime semantics remain unresolved |
| hidden assumption | direct household holdings inherit GK2013 transaction-cost logic, but BGS/YAML scaling must be recorded as a target mapping, not a correction |
| artifact drift | produce one mini-derivation, one checkpoint PDF, and one persona read; no broad package expansion |

Pass condition:

```text
the checkpoint PDF lets a senior PI read the current candidate model spine, the new direct-holdings
block, the remaining blockers, and the next justified action without opening the artifact tree.
```

Failure labels:

```text
checkpoint_pdf_without_ms00c3i_derivation
checkpoint_pdf_claims_model_file_readiness
persona_read_replaces_source_derivation
```

## Junior-PI Bundled Execution Patch

Date: 2026-06-08

Failure being repaired:

```text
micro_step_completion_substituted_for_junior_pi_autonomy
safe_gates_converted_into_interrupt_points
```

The plan must not treat every micro-step as a PI return point. For serious BGS reconstruction,
the execution unit is now a bundled junior-PI block:

```text
JPI-BGS-2026-06-08-A
LIQUIDITY_CBL_SCALING_SOURCE_STATIC_NOTE
-> ROW_TABLE_LIQUIDITY_STATUS_UPDATE
-> SOURCE_STATIC_MODEL_FILE_READINESS_GATE
-> BUNDLED_EXECUTION_RECORD
```

Skeptical execution audit:

| risk checked | bundled verdict |
| --- | --- |
| wrong baseline | use BGS C.27/C.71/C.76/C.81, prior BGS extension derivation slices, and YAML only as static witness |
| proxy metrics | number of artifacts in the bundle does not certify progress; readiness gate verdict controls |
| missing stop condition | stop only at true source contradiction, permission/runtime boundary, or final readiness verdict |
| hidden assumption | liquidity `cbl` may be level, GDP-scaled, or parser-scaled; record the strongest source-static convention and any unresolved executable convention |
| artifact drift | all substeps must feed the readiness gate; no broad candidate generation |

Pass condition:

```text
the bundle returns with one substantive verdict on whether liquidity scaling still blocks a
source-static model-file plan.
```

Failure labels:

```text
bundled_execution_stopped_after_first_micro_artifact
liquidity_note_without_readiness_gate
row_table_updated_without_model_file_readiness_verdict
```

## Execution Ladder

### Gate 0: Source And Tool Inventory

Inventory local BGS/GK/SW/OccBin/code witnesses, `.localsources/textbooks`, and
`/home/chakwong/python/ResearchAssistant`. This gate is file/source inspection only.

Pass condition:

```text
local source inventory records what exists, what is missing, and what must not be inferred.
```

### Gate 1: BGS Borrowed-Model Lineage

Inspect BGS Appendix C, cited model sources, and existing Snapshot 08 packages. Map equation
families to likely predecessors:

```text
SW2007/CEE-style medium-scale macro block
GK2011/GK2013 financial intermediary and QE block
BGG/Gertler-Kiyotaki financial accelerator lineage where relevant
Gali/Woodford NK/Calvo/Taylor-rule toolkit
OccBin/Boehl/pydsge ZLB/OBC solution layer
BGS-specific liquidity, observables, shocks, estimation, and YAML implementation layer
```

Pass condition:

```text
each major BGS equation family has a predecessor/source status or a named blocker.
```

### Gate 2: Executable Witness Registry

Inspect or fetch only if authorized:

```text
Pfeifer/DSGE_mod SW2007 Dynare `.mod` witness, especially `Smets_Wouters_2007_45.mod`
official or reliable GK2011/GK2013 code witnesses, if locally available or fetch-authorized
OccBin/Dynare ZLB examples such as `dnk.mod` as method witnesses
BGS YAML/static code as target audit witness, not baseline
```

Pass condition:

```text
at least two code/model witnesses are inspected or a precise no-code/no-fetch blocker is recorded.
```

### Gate 3: Closest-Known-Model Ranking

Rank candidate baselines by:

```text
macro backbone closeness
bank/QE mechanism closeness
executable availability
source derivation quality
delta distance to BGS
implementation risk
```

Likely provisional ranking to test:

```text
1. SW2007 Dynare `.mod` macro backbone + GK bank/QE derived graft
2. GK2013 foundation with BGS/SW extension graft
3. BGS YAML as static audit witness only
4. OccBin/ZLB examples as method layer, not economic baseline
5. old Stopguard300 candidate portfolio as diagnostic history, not starting baseline
```

Pass condition:

```text
one closest baseline path is selected as a hypothesis with explicit non-claims and blockers.
```

### Gate 4: Predecessor Derivation Workplan

Define the source-led derivation packages required before BGS candidate search:

```text
SW2007/CEE-style macro backbone study-copy and `.mod` alignment
GK bank/QE mechanism derivation and code/no-code alignment
textbook bridge rows for assumed toolkit gaps
method-layer OBC/ZLB source notes, kept separate from economic baseline
```

Pass condition:

```text
the next derivation package can be executed without inventing BGS equations from scratch.
```

### Gate 5: Controlled BGS Delta Contract

After the predecessor packages, define BGS deltas:

```text
liquidity/QE balance-sheet changes
observable and shock additions
ZLB/OBC method layer
paper/code mismatch tests such as C.77 versus YAML line 68
estimation/runtime layer, deferred
```

Pass condition:

```text
candidate worlds are allowed only for named baseline-to-BGS breaks.
```

### Gate 6: Reviewed Predecessor Derivation Packages

After Gates 0-5, execute and review the predecessor derivation packages:

```text
SW2007/Pfeifer .mod study copy
GK2011/GK2013 bank/QE graft
SW-GK interface contract
controlled candidate-world branch registry
```

Pass condition:

```text
accepted review records exist and each package preserves non-claims.
```

### Gate 7: Static Residual Diagnostic Execution Plan

Before any static residual command or model-file construction, write a separate execution plan for:

```text
BGS-CW-A source-faithful branch
BGS-CW-B code/YAML-faithful branch
BREAK-EQ8-001
BREAK-L64-001
BREAK-L68-001
```

Required constraints:

```text
mixed-break candidates remain blocked until BGS-CW-A and BGS-CW-B diagnostics are reviewed
BREAK-L64-001 timing remains unresolved and may require additional source derivation before static residuals are meaningful
```

Pass condition:

```text
the static residual execution plan states its evidence contract, diagnostics, stop conditions,
artifact paths, and non-claims before any execution.
```

### Gate 8: Line-64 Banker-SDF Timing Derivation

If the static diagnostics cannot resolve `BREAK-L64-001`, run a focused source-timing derivation:

```text
BGS C.24 old-bank net-worth timing
BGS C.34 banker SDF definition
BGS C.37 net-worth shadow value
BGS C.75 linearized banker SDF
YAML line 64
```

Pass condition:

```text
the timing derivation either classifies YAML line 64 as source-consistent, source-inconsistent,
or source-unresolved with an explicit no-runtime certificate.
```

## Stop Conditions

Stop and record a blocker if:

- no closest executable/source baseline can be selected from inspected evidence;
- BGS YAML or old candidate `.mod` files are being used as the conceptual baseline without lineage
  justification;
- a requested step would install or debug pydsge before the predecessor-derived candidate exists;
- candidate search begins before the lineage matrix and baseline ranking exist;
- source inspection would require network/download permissions not granted;
- a generated artifact would claim BGS correctness, thesis progress, or executable readiness.
- documentation-stage work exceeds 4 hours without a rendered checkpoint and common-sense persona
  read.

## PATH-B No-Run Plan Review Patch

Date: 2026-06-09

The no-run model-file planning document has now been reviewed after the PATH-A line-64 PDF-layout
reinspection.

Checkpoint artifact:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/path_b_no_run_model_file_plan_review_pi_checkpoint_2026_06_09.md
```

Skeptical review verdict:

| risk checked | PATH-B verdict |
| --- | --- |
| wrong baseline | passed: SW/GK/BGS source-static substrate remains the baseline; YAML is a code witness |
| proxy metric | passed: a no-run planning document does not certify model-file readiness |
| missing stop condition | passed: clean `.mod`/YAML authoring remains blocked by line 64 and runtime/OBC semantics |
| unfair comparison | passed: line 68 source-favored and YAML-faithful branches remain visible |
| hidden assumption | passed with caveat: liquidity `cbl` source-static pass still carries executable convention flag |
| stale context | passed: rendered C.75 positive lagged deposit-rate evidence is incorporated |
| artifact mismatch | passed: PATH-B produced a PI checkpoint and next-frontier decision, not a model file |

PATH-B decision:

```text
NO_RUN_MODEL_FILE_PLAN_ACCEPTED_AS_PLANNING_SURFACE_ONLY
CLEAN_MODEL_FILE_CREATION_STILL_NOT_AUTHORIZED
CANDIDATE_AUTHORING_PLAN_DEFERRED_PENDING_AUTHOR_CODE_SOURCE_ERRATUM_INSPECTION
```

PATH-B originally selected this next frontier:

```text
SUPERSEDED_PATH_C_AUTHOR_CODE_SOURCE_ERRATUM_INSPECTION_FOR_LINE64_BEFORE_CANDIDATE_AUTHORING_PLAN
```

PATH-C must inspect local and, if authorized/available, external author-code, repository-history,
supplemental, and erratum evidence for line 64. It must compare printed C.75, YAML line 64, and any
author/source witness before any candidate-authoring plan is allowed. It still does not authorize
`.mod` creation, YAML edits, pydsge, Dynare, or empirical replication.

This PATH-C instruction is superseded below by the whole-paper annotation and hypothesis-tree repair
patch.

## Whole-Paper Annotation And Hypothesis-Tree Repair Patch

Date: 2026-06-09

Common-sense audit found that the PATH-C next frontier was locally sensible for line 64 but globally
too narrow for BGS reconstruction. The current package has a predecessor baseline, technical
reading notes, extension maps, and line-specific forensic artifacts, but it does not yet have a
clear whole-paper annotated BGS companion. Therefore a line-64-only author-code/erratum search must
be demoted to a child node inside a broader annotation-and-hypothesis-tree pass.

Controller artifact:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_whole_paper_annotation_hypothesis_tree_controller_2026_06_09.md
```

Recovered prior method:

```text
baseline first
-> annotate the target paper as a whole paper
-> turn ambiguity into finite hypothesis nodes
-> expand the best current node
-> prune or retain branches by evidence
-> steer weird branches back to accepted literature and closest common/executable models
```

When BGS is ambiguous, the plan must create or update a hypothesis node with literal-paper,
derivation-from-primitives, YAML/code-witness, standard-literature, implementation-shortcut, and
paper-error/code-bug-candidate worlds as appropriate. Rejection is world-local: reject only the
tested mapping/world, not the whole paper or code, unless all reasonable worlds fail.

Corrected next frontier:

```text
NEXT_ACTION_BGS_WHOLE_PAPER_ANNOTATION_AND_HYPOTHESIS_TREE_GATE
```

PATH-C is now:

```text
PATH_C_AUTHOR_CODE_SOURCE_ERRATUM_INSPECTION_FOR_LINE64_DEMOTED_TO_CHILD_NODE
```

It may run only as part of `BGS-NODE-L64-C75-SIGN` after the whole-paper annotation and node
registry make clear that line 64 is the current best node to expand.

## Non-Claims

```text
NO_SINGLETON_BGS_MODEL_YET
NO_CORRECTED_BGS_MODEL
NO_EXECUTABLE_BGS_MOD_READY
NO_PYDSGE_RUNTIME_VALIDATION
NO_OBC_ZLB_POLICY_VALIDATION
NO_EMPIRICAL_OR_POSTERIOR_REPLICATION
NO_THESIS_PROGRESS_OR_FINAL_PDF_CLAIM
PI_READABLE_CHECKPOINT_PDF_ALLOWED_ONLY_AS_DOC_STAGE_DIAGNOSTIC
```

## Plan Verdict

```text
BGS_HISTORICAL_PREDECESSOR_BASELINE_PLAN_CREATED
HISTORICAL_FORENSIC_PREDECESSOR_GATE_ACTIVE
PYDSGE_RUNTIME_GATE_DEFERRED_PENDING_PREDECESSOR_BASELINE_MODEL
GATES_0_TO_7_EXECUTED_OR_RECORDED_IN_LIVE_PACKAGE
LINE64_TIMING_AUDIT_COMPLETED_UNRESOLVED_NO_RUNTIME_CERTIFICATE_PENDING_REVIEW
STATIC_DIAGNOSTICS_AND_LINE64_NO_RUNTIME_CERTIFICATE_REVIEW_ACCEPTED
MS00C3H_SINGLE_CANDIDATE_MODEL_SPINE_V0_COMPLETED
MS00C3I_HOUSEHOLD_DIRECT_HOLDINGS_LOCAL_PASS
PI_READABLE_CHECKPOINT_PDF_2026_06_08_COMPILED
COMMON_SENSE_PERSONA_READ_2026_06_08_PASS
PDW011_ROW_LEVEL_TABLE_CREATED_STATIC_PLANNING_PASS
MODEL_FILE_NOT_READY_DUE_TO_L64_LIQUIDITY_METHOD_RUNTIME_BLOCKERS
PDW012_LIQUIDITY_CBL_SOURCE_STATIC_PLANNING_PASS_WITH_EXECUTABLE_CONVENTION_FLAG
ROW_TABLE_UPDATED_AFTER_PDW012_STATIC_PLANNING_PASS
SOURCE_STATIC_MODEL_FILE_READINESS_GATE_PARTIAL_PASS
NO_RUN_MODEL_FILE_PLANNING_DOCUMENT_ALLOWED_WITH_BLOCKING_FLAGS
NO_RUN_MODEL_FILE_PLANNING_DOCUMENT_CREATED
CLEAN_MODEL_FILE_CREATION_STILL_NOT_AUTHORIZED
PATH_A_SOURCE_LINE64_LAYOUT_REINSPECTION_COMPLETED
C75_PDF_LAYOUT_CONFIRMS_POSITIVE_PRINTED_RD_LAG
LINE64_TWO_BRANCH_QUARANTINE_REQUIRED
PATH_B_NO_RUN_MODEL_FILE_PLAN_REVIEW_AND_PI_CHECKPOINT_COMPLETED
NO_RUN_MODEL_FILE_PLAN_ACCEPTED_AS_PLANNING_SURFACE_ONLY
CANDIDATE_AUTHORING_PLAN_DEFERRED_PENDING_AUTHOR_CODE_SOURCE_ERRATUM_INSPECTION
COMMON_SENSE_AUDIT_DEMOTED_PATH_C_TO_CHILD_NODE
BGS_WHOLE_PAPER_ANNOTATION_AND_HYPOTHESIS_TREE_CONTROLLER_CREATED
NEXT_ACTION_BGS_WHOLE_PAPER_ANNOTATION_AND_HYPOTHESIS_TREE_GATE
```
