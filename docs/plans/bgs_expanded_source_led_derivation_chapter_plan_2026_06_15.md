# BGS Expanded Source-Led Derivation Chapter Plan

Date: 2026-06-15

Master-program row:

```text
0.859BP
```

Objective:

```text
BGS_EXPANDED_SOURCE_LED_DERIVATION_CHAPTER_GK_SW_OCCBIN_BOEHL_BGS_DELTA
```

## Why This Supersedes The Thin Atlas

The prior 11-page source-math atlas is useful as a sidecar, but it failed the PI common-sense
standard for deriving BGS. It summarized the SW and ZLB/OBC layers instead of extending the actual
30-page GK2013 derivation chapter into a real source-led derivation document.

Failure label:

```text
thin_atlas_substituted_for_real_derivation_chapter
```

## Endpoint-Backward Contract

| field | value |
| --- | --- |
| endpoint | `reader_usable_bgs_delta_derivation_foundation_pdf` |
| winning line | actual GK derivation chapter intact -> source-led SW/Pfeifer macro derivation -> GI2015 OccBin derivation -> Boehl 2021 OBC derivation -> Boehl-Strobel/BGS applied bridge -> BGS delta/ambiguity chapter -> compile PDF -> common-sense read |
| board state | existing GK chapter is ~30 dense pages inside `thesis_snapshot_08`; prior atlas is too thin; BGS candidate debugging remains scientifically under-grounded without the expanded derivation foundation |
| move value | make the BGS delta derivable from copied/harmonized predecessor math rather than guessed from candidate labels or code artifacts |
| governance drift veto | no governance-only packet, checklist, or sidecar can substitute for adding reader-facing derivation pages to the actual expanded TeX/PDF |
| board-state update | close record must state page/equation delta, chapters added, unresolved ambiguity list, and whether BGS debug authorization remains blocked |

## Evidence Contract

| field | value |
| --- | --- |
| scientific question | Can we produce a dense source-led derivation PDF that lets a reader see BGS as a delta over GK2013 + SW2007/Pfeifer + GI2015 OccBin + Boehl 2021 OBC, before debugging candidate model files? |
| exact baseline | `docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/thesis_snapshot_08.tex` and PDF for GK; SW2007 paper plus Pfeifer `.mod`; GI2015 OccBin paper plus Dynare OccBin example; Boehl 2021 OBC paper; Boehl-Strobel 2020 ZLB paper; BGS paper/YAML only as target-delta witnesses. |
| primary criterion | A compiled expanded PDF exists, keeps GK chapter intact, adds real SW and method derivation chapters in source order, and contains a BGS delta chapter that flags missing/ambiguous steps rather than choosing a debug branch. |
| veto diagnostics | GK chapter replaced or bypassed; SW summarized instead of derived; OccBin omitted before Boehl; Boehl summarized without derivation sequence; ZLB reduced to `max` rule without regime/solution logic; Dynare OccBin example treated as BGS implementation; BGS/YAML treated as conceptual baseline; bulk verbatim prose copied into final exposition; no PDF/common-sense read. |
| explanatory diagnostics | page count, displayed equation count, source-equation anchors, notation harmonization table, chapter-by-chapter opacity map, unresolved BGS delta ledger, common-sense persona read. |
| artifact preserving result | new derivative directory under `docs/AIpostdoc/thesis_snapshots/`, not the old atlas directory. |
| not concluded | No final BGS model, no branch truth, no BGS correctness, no executable/runtime readiness, no estimation/replication, no thesis completion, no authorization to debug. |

## Source Order

The method lane order is binding:

```text
GI2015 OccBin
-> Boehl 2021 efficient OBC
-> Boehl-Strobel 2020 applied ZLB estimation
-> BGS ZLB/OBC target bridge
```

OccBin comes first because it is the canonical baseline for piecewise-linear occasionally binding
constraints. Boehl 2021 is then intelligible as an efficient closed-form/spell-duration development
over that baseline. Boehl-Strobel 2020 and BGS enter only after the baseline and method development
are clear.

## Required Artifacts

```text
skeptical_plan_audit.md
source_input_manifest.md
thesis_snapshot_08_sw_occbin_boehl_bgs_delta.tex
thesis_snapshot_08_sw_occbin_boehl_bgs_delta.pdf
pdf_text_extract.txt
chapter_delta_report.md
notation_harmonization_matrix.md
occbin_to_boehl_method_map.md
bgs_delta_ambiguity_ledger.md
common_sense_persona_read.md
senior_pi_readout.md
close_record.md
```

## Chapter Targets

| chapter | source control | expected dense pages | required content |
| --- | --- | ---: | --- |
| Existing GK2013 foundation | existing `thesis_snapshot_08` Chapter 1 | keep intact, about 30 pages | do not replace; only fix cross-references if needed |
| SW/Pfeifer macro backbone | SW2007 equations (1)-(15), appendix FOCs, Pfeifer `.mod` order | 18-25 | habit Euler, investment/q, utilization, production, price/wage Phillips curves, policy, shocks, observables, EQ8 warning |
| OccBin baseline method | GI2015 method equations and NK ZLB example | 8-12 | two-regime LRE systems, bind/relax logic, path guess-and-verify, ZLB NK example, Dynare OccBin syntax as fallback pattern |
| Boehl efficient OBC method | Boehl 2021 equations (1)-(21) | 8-12 | max-constraint system, state/control partition, closed-form conditional spell solution, equilibrium/selection logic |
| Applied BGS-near ZLB bridge | Boehl-Strobel 2020, BGS method/YAML witnesses | 4-6 | applied estimation bridge, EnKF/DE-MCMC boundary, BGS constrained-rate hook, strict no-run status |
| BGS delta/ambiguity chapter | BGS paper/YAML plus predecessor chapters | 8-12 | what BGS changes, what is missing/ambiguous, which branches remain, why debugging remains a separate contract |

Expected addition:

```text
46-67 dense mathematical pages beyond the existing 36-page PDF
```

Expected final math-document scale:

```text
existing GK mathematical chapter: about 30 pages
new mathematical derivation pages: about 46-67 pages
total mathematical derivation document: about 76-97 pages
lean serious lower bound: about 70 pages
expected complete range: about 85-95 pages
```

Sanity-check rule:

```text
DERIVATION_PAGE_SCALE_SANITY_CHECK
```

If the expanded PDF is materially below about 70 mathematical pages, or if the new SW + OccBin +
Boehl + BGS-delta material is materially below about 45 mathematical pages, something has probably
gone wrong. The first diagnosis should be that the agent has produced another atlas, governance
artifact, or summary report instead of a real derivation chapter.

Reader-facing body exclusion:

```text
NO_GOVERNANCE_OR_FILE_MANIFEST_IN_DERIVATION_PDF_BODY
```

The PDF body must not contain governance artifacts, plan/status language, file-name explanations,
row-ID explanations, package manifests, audit ledgers, or workflow narrative. Those may exist only
as sidecars. The PDF body should contain mathematical derivation, notation harmonization where
needed for the equations, source citations, ambiguity notes tied to equations, and the BGS delta.

Failure labels:

```text
math_page_scale_sanity_check_failed
governance_artifact_leaked_into_derivation_pdf
file_manifest_substituted_for_derivation
summary_report_substituted_for_mathematical_chapter
```

## Forbidden Claims / Actions

```text
NO_RUNTIME
NO_MOD_EDIT
NO_YAML_EDIT
NO_CANDIDATE_GENERATION
NO_SIMULATION
NO_ESTIMATION
NO_POSTERIOR
NO_MCMC_OR_HMC
NO_FINAL_DEBUGGED_MODEL_CLAIM
NO_SINGLETON_CORRECTED_MODEL_CLAIM
NO_BRANCH_TRUTH_CERTIFIED
NO_BGS_CORRECTNESS_CLAIM
NO_EXECUTABLE_READINESS_CLAIM
NO_RUNTIME_READINESS_CLAIM
NO_BULK_VERBATIM_PROSE_IN_FINAL_REPORT
```

## Stop Conditions

```text
missing_source_evidence
occbin_source_cannot_be_inspected
boehl_source_cannot_be_inspected
copying_boundary_violation
latex_build_blocked_after_focused_repair
source_order_conflict_requires_PI_decision
runtime_or_model_authoring_boundary_reached
common_sense_read_rejects_as_not_a_derivation_chapter
```

## Post-First-Draft Self-Containment Revision Loop

After the first compiled expanded PDF exists, the next action is not debugging and not a new
artifact family. The next action is an iterative draft-revision loop on the same derivative
TeX/PDF until the mathematical foundation is self-contained enough for a senior PI and a
junior macro-finance reader to read without keeping the predecessor papers open.

Entry artifact for round 1:

```text
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_09_sw_occbin_boehl_bgs_delta/
  thesis_snapshot_08_sw_occbin_boehl_bgs_delta.tex
  thesis_snapshot_08_sw_occbin_boehl_bgs_delta.pdf
  pdf_text_extract.txt
```

Current first-draft verdict:

```text
compiled_source_led_derivation_draft_below_full_page_scale_floor
```

Round 2 concrete repair obligations after the first Claude/MathDevMCP loop:

```text
ROUND2_SW_PRICE_PHILLIPS_SUBSTITUTE_AND_COLLECT
ROUND2_SW_WAGE_INDEX_CLOSURE_AND_COLLECT
ROUND2_BGS_APPENDIX_C_BRANCH_CONSEQUENCE_DERIVATIONS
```

Round 2 must patch the same TeX/PDF body, not only sidecars. The minimum
reader-facing additions are: one displayed price-Phillips collection line
mapping the reset-price recursion and price-index law to the reported
coefficients; one displayed wage-index closure plus a wage-Phillips collection
line; and a BGS branch-consequence subsection that states how the live C.75,
C.77, and capital-accumulation/EQ8 branches change timing, states, equations,
and implementation consequences without selecting a singleton corrected model.

Round 2R repair obligations after Claude's Round 2 `REVISE`:

```text
ROUND2R_SW_WAGE_CLOSURE_NOT_SCHEMATIC
ROUND2R_SW_WAGE_COLLECTION_RENDERED_SEPARATORS
ROUND2R_L64_BRANCH_SUPPORT_DEMOTED_TO_NONCERTIFIED_PLANNING_LEAD
```

Round 2R must again patch the same TeX/PDF body. It must replace schematic
wage-index language with a source-grounded nominal-to-real wage-index closure,
make the rendered wage collection equation readable with visible separators,
and state locally that L64 branch equations are candidate-row consequences
rather than a corrected-model verdict.

Current Round 2R close state:

```text
ROUND2R_NAMED_SELF_CONTAINMENT_GAPS_CLOSED
PDF_COMPILES_AT_70_PAGES
CLAUDE_FOCUSED_ROUND2R_ACCEPT
NO_FINAL_BGS_MODEL_OR_RUNTIME_READINESS_CLAIM
```

Round 3 upgraded acceptance standard after PI common-sense read:

```text
FIRST_YEAR_PHD_PAPER_CLOSED_SELF_CONTAINMENT_STANDARD
```

The 70-page draft is progress but not yet enough. A first-year macro/finance
PhD reader should be able to read the mathematical chapters without opening
SW2007, GK2013, GI2015, Boehl 2021, Boehl--Strobel 2020, BGS, or the local
textbook appendices. The document may cite sources, but the needed algebra
must be in the chapter itself: primitive problem, FOC, normalization,
log-linearization, coefficient collection, timing interpretation, limiting
case, and BGS-delta implication.

Local textbook/support directory for Round 3:

```text
.localsources/textbooks/
```

Round 3 first expansion obligations:

```text
ROUND3_SW_INVESTMENT_Q_FULL_FOC_AND_LINEARIZATION
ROUND3_SW_UTILIZATION_CAPITAL_LAW_AND_EQ8_FACTOR_DERIVATION
ROUND3_BGS_BANK_LEVEL_TO_LINEAR_SHADOW_VALUE_AND_NET_WORTH_ALGEBRA
ROUND3_OCCBIN_BOEHL_LEARNER_EXAMPLE_WITH_2_PERIOD_NUMERIC_OR_SCALAR_CASE
ROUND3_BGS_APPENDIX_C_ROW_COVERAGE_BEYOND_L64_L68_EQ8
```

Round 3 must again patch the same TeX/PDF body. Sidecar audits are useful only
if they identify same-TeX repairs. Page growth is expected, but every added
page must answer a concrete learner question and expose the missing algebra.
No runtime/model debugging is authorized by this standard.

Round 3 source-derivation comparison interrupt after PI objection:

```text
ROUND3_SOURCE_DERIVATION_COMPARISON_GATE
INTELLIGENT_COPY_BEFORE_LOCAL_DERIVATION
```

Before adding more derivation prose, inspect detailed derivations in the
source papers, appendices, implementation notes, and local textbooks under
`.localsources/textbooks/`. For every live gap, record the closest source
derivation, the equation/order to borrow, what the current chapter already
matches, what it omits, and whether any local fill-in is genuinely necessary.
The default repair mode is to copy the source mathematical sequence with
attribution and notation harmonization, not to invent a parallel derivation.

Failure labels:

```text
local_derivation_before_source_derivation_comparison
textbook_appendix_not_inspected_for_live_gap
source_equation_order_not_borrowed_without_reason
generic_derivation_substituted_for_available_source_derivation
```

Round 4 source-surpassing forensic derivation standard after PI correction:

```text
ROUND4_SOURCE_SURPASSING_FORENSIC_DERIVATION_BIG_BLOCK
SHAMELESS_MATH_STUDY_COPY_BEFORE_FORENSICS
```

For BGS, "expanded enough" means the derivation package surpasses the best
available source for each block, not merely matches it. The reason is forensic:
BGS is the target but is compressed and ambiguous; GK/SW/OccBin/Boehl are
cleaner but partial; textbooks explain standard mechanisms but not the exact
BGS composite notation; code witnesses reveal implementation choices but may
not be mathematically authoritative. Therefore the chapter must become the
most detailed consistent derivation object in the local project before any
forensic hypothesis tree or model debugging can claim progress.

Round 4 execution is one bundled junior-PI block, not a sequence of PI-return
micro-steps:

```text
1. source-copy map:
   copy the mathematical sequence/order from the best source family for each
   live block, with source locations and notation harmonization notes;
2. consistency/coherence audit:
   audit the whole chapter for notation, timing, level/log, scaling,
   state/control status, measurement units, and logical ordering;
3. hidden-derivation fill:
   patch the same TeX/PDF with source-compressed FOCs, substitutions,
   coefficient collections, limiting cases, and missing assumptions;
4. forensic readiness boundary:
   only after 1-3 may the plan return to target-paper branch nodes,
   code/source mismatch interpretation, candidate worlds, or model debugging.
```

The best-source comparators for the next Round 4 block are:

| block | best source family to surpass | immediate source-copy target |
| --- | --- | --- |
| SW macro backbone | SW2007 appendix plus Torres/Pfeifer support | clean side-by-side equation order and remaining normalization gaps |
| OccBin baseline | GI2015 method section and NK ZLB example | scalar/two-period worked example that makes guess-and-verify explicit |
| Efficient OBC | Boehl 2021 equations (11)-(21) | scalar spell example and `(l,k)` verification inequalities |
| BGS bank block | BGS Appendix C.3/C.5 plus GK predecessor logic | side-by-side C.22-C.38/C.69-C.77 source table and algebra audit |
| Remaining BGS Appendix C rows | BGS Appendix C.5 plus predecessor chapters | policy, liquidity, purchase identities, fiscal/bond-price rows |

Round 4 primary TeX/PDF repair targets:

```text
ROUND4_OCCBIN_BOEHL_SCALAR_WORKED_EXAMPLE
ROUND4_BGS_APPENDIX_C_SIDE_BY_SIDE_SOURCE_COPY_TABLE
ROUND4_BGS_REMAINING_APPENDIX_C_ROW_DERIVATION
ROUND4_WHOLE_DOCUMENT_NOTATION_AND_TIMING_COHERENCE_AUDIT
ROUND4_HIDDEN_DERIVATION_FILL_LEDGER_TO_SAME_TEX_PATCHES
```

Round 4 vetoes:

```text
sidecar_only_source_copy_without_tex_delta
matched_best_source_but_not_surpassed
forensic_branching_before_source_surpassing_gate
model_debugging_before_source_surpassing_derivation
notation_harmonization_skipped_before_more_derivation
whole_document_coherence_audit_missing
hidden_algebra_left_to_reader
```

Dedicated execution subplan:

```text
docs/plans/bgs_round4_source_surpassing_forensic_derivation_execution_plan_2026_06_16.md
```

The subplan is the active authority for the next rewrite. It requires five
local review-and-rewrite loops before the Claude review gate, and it preserves
the same scientific boundary: rewrite the source-led derivation PDF, do not
enter runtime/model debugging or candidate authoring.

Post-Round-4 row-table execution subplan:

```text
docs/plans/bgs_appendix_c_source_annotated_row_table_execution_plan_2026_06_16.md
```

This is the next pre-forensic substrate step after the 81-page Round 4 PDF:
construct a source-annotated BGS Appendix C row table for C.22-C.96 before
branch-node derivations, candidate worlds, model-file work, or debugging.

## Two-Gate Completeness Standard After PI Correction

The source-surpassing standard has two mandatory gates. A later derivation
chapter or BGS candidate package fails if either gate is skipped.

```text
GATE_A_BEST_SOURCE_EQUATION_INCLUSION_AUDIT
GATE_B_COMPLETE_BGS_DERIVATION_LADDER
```

Gate A asks, for every equation in each best source used as a comparator:

```text
Should this equation be included in the source-surpassing derivation package?
If yes, where and how?
If no, why is it genuinely irrelevant to the BGS foundation?
If deferred, what downstream decision or source access is needed?
```

This gate prevents the agent from reading only the equations it already knows
how to use. The first target sources are:

| source | equation universe | role |
| --- | --- | --- |
| GK2013 | model/QE equations in the existing GK chapter | constrained-bank/QE foundation |
| SW2007/Pfeifer support | medium-scale macro equations and implementation order | macro propagation foundation |
| GI2015 OccBin | method equations and NK ZLB equations | baseline OBC solution method |
| Boehl 2021 | equations (1)-(29), especially (11)-(21) and preprocessing rows | efficient OBC/spell method |
| BGS Appendix C | C.22-C.96 plus GitHub/YAML boundary | target reconstruction object |

Gate B asks, for every BGS Appendix C row:

```text
best predecessor/source row(s)
notation harmonization
BGS delta
derivation path from predecessor to BGS
stuck point or branch node, if any
current TeX coverage
next same-TeX or per-node derivation action
```

Only after both gates are complete may branch-node expansion, candidate-world
construction, `.mod` authoring, YAML interpretation, or runtime/debugging
claim scientific progress.

Failure labels:

```text
best_source_equation_inclusion_audit_missing
source_equation_skipped_without_reason
best_source_not_equation_by_equation_read
bgs_derivation_ladder_missing
bgs_delta_claim_without_predecessor_derivation_path
stuck_point_hidden_as_summary
model_debugging_before_two_gate_derivation_program
```

## Round 9: Post-C.96 YAML/Code Full-Equation Witness Audit

Round 8 integrated the per-node derivation package into the main PDF, but it
left the external Appendix-C boundary unresolved. The next safe BGS decoding
block is:

```text
POST_C96_GITHUB_YAML_FULL_EQUATION_WITNESS_AUDIT
```

This phase is a source-witness and reader-facing derivation phase. It is not
a runtime, model-file, or YAML-editing phase.

### Skeptical Plan Audit

| risk | verdict | control |
| --- | --- | --- |
| wrong baseline | pass with guard | baseline remains GK/SW/OccBin/Boehl source-led derivation; YAML is a target witness, not conceptual baseline |
| proxy metric promoted | pass | row count/hash equality cannot certify correctness; only supports witness separation |
| missing stop condition | pass | stop before `.mod`, YAML edit, Dynare/pydsge, steady/check, simulation, estimation, or branch truth |
| stale context | pass | use current Round 8 PDF/sidecars plus stored official/local YAML witnesses |
| unfair comparison | pass | compare YAML rows against printed Appendix C and predecessor baseline blocks, not against a made-up complete model |
| artifacts would not answer blocker | pass if TeX is patched | sidecar-only audit fails; the PDF must gain a reader-facing post-C.96 witness section |

### Evidence Contract

| field | value |
| --- | --- |
| question | What full-equation material lives outside printed Appendix C.22-C.96 in the BGS YAML/code witness, and how does it change the BGS delta map before any debug contract? |
| baseline/comparator | printed BGS Appendix C.22-C.96 row table and derivation ladder; current source-led GK/SW/OccBin/Boehl/BGS derivation PDF; local and official byte-identical `bgs_rnk_exo.yaml` witnesses |
| primary criterion | A post-C.96 witness audit table exists and the same TeX/PDF is patched with a reader-facing explanation of YAML-only/fuller-system rows, their predecessor blocks, delta role, branch status, and debug implications |
| veto diagnostics | YAML treated as oracle; `.mod` or YAML edited; runtime/debugging started; full-model truth claimed; sidecar created with no TeX/PDF delta; printed C.22-C.96 rows remapped without preserving prior branch nodes |
| explanatory diagnostics | YAML hash equality, line ranges inspected, row-family counts, printed-vs-YAML boundary table, unresolved blocker list, rendered text check |
| artifact preserving result | `round_09_post_c96_yaml_witness_audit.md`, patched `thesis_snapshot_08_sw_occbin_boehl_bgs_delta.tex`, rebuilt PDF/text, `round_09_close_record.md` |
| not concluded | No final BGS model, no singleton corrected model, no BGS correctness, no executable readiness, no runtime readiness, no YAML correctness, no debug authorization |

### Required Round 9 Outputs

```text
round_09_post_c96_yaml_witness_audit.md
round_09_common_sense_persona_read.md
round_09_close_record.md
thesis_snapshot_08_sw_occbin_boehl_bgs_delta.tex
thesis_snapshot_08_sw_occbin_boehl_bgs_delta.pdf
pdf_text_extract.txt
```

### Required Witness Families

The audit must at least classify:

| family | YAML witness rows | role |
| --- | --- | --- |
| sticky-model rows already printed or derivable from C.22-C.96 | model lines 14-78 and 122-141 | confirm printed coverage and existing branch nodes |
| flex-price/flex-wage block | model lines 79-107 | full-system output-gap and efficient-allocation witness outside printed Appendix C |
| helper premia, excess-return, leverage rows | model lines 109-115 | additional spread/leverage definitions used by observables and diagnostics |
| growth-rate helper rows | model lines 116-120 | measurement/observable transformations outside structural Appendix C |
| OBC constraint row | model lines 143-144 | implementation-facing notional/actual-rate boundary |
| observables | model lines 146-157 | data/measurement bridge outside printed Appendix C |
| steady-state/calibration formulas | calibration `parafunc` lines 159-218 and parameters/covariances | steady-state and normalization witness, not derivation proof |

Round 9 may inspect these rows statically and explain their mathematical role.
It must not edit the YAML or convert the rows into a claimed executable model.

Round 4 expected output is a rebuilt PDF, refreshed text extract, source-copy
map, coherence audit, hidden-fill ledger, persona read, and close record. The
PDF body must still contain only derivation, notation harmonization, source
citations, and equation-level ambiguity notes. Governance prose and file
manifest language remain sidecar-only.

### Revision Questions

Each round must answer:

| question | required evidence |
| --- | --- |
| Can the background chapters be read without the original papers open? | chapter-by-chapter confusion map with same-TeX repair targets |
| Are all derivations clear and complete enough for a first-year macro/finance PhD reader? | natural derivation-question list and answerability verdict tied to chapter locations |
| Is notation consistent across GK, SW, OccBin, Boehl, Boehl-Strobel, and BGS? | notation-drift table and patched harmonization notes |
| Are source-compressed transitions unpacked? | list of compressed source transitions and TeX patches adding FOCs/substitutions/timing notes |
| Are BGS ambiguities preserved rather than prematurely resolved? | branch/ambiguity ledger and non-claim check |
| Does the rendered PDF still read like a math derivation chapter, not a governance report? | rendered-text leakage search and persona read |

### Review And Audit Loop

Each material round should use the following sequence:

```text
local_self_containment_read
-> local_derivation_completeness_read
-> local_notation_consistency_read
-> paper_closed_question_test
-> same_TeX_expansion_patch
-> latexmk -pdf
-> pdftotext rendered check
-> Claude read-only review when available
-> MathDevMCP targeted derivation/equality audit for selected equations
-> discrepancy ledger
-> repeat until no material discrepancies remain or a named blocker is reached
```

The `paper_closed_question_test` means the reviewer asks the natural questions a first-year
macro-finance PhD reader would ask with the original papers closed. If the answer requires
reopening GK2013, SW2007, GI2015 OccBin, Boehl 2021, Boehl--Strobel 2020, or BGS, the
round must create a same-TeX repair target. A sidecar confusion map is useful only if it
causes reader-facing repairs in the current derivation chapter.

Claude is a read-only reviewer, not an execution authority. It should look for discrepancies,
missing derivation steps, notation drift, hidden source dependence, and places where the
chapter still requires the original papers open. MathDevMCP is used for targeted
equation/derivation checks where the obligation can be expressed from labeled TeX context or
as a symbolic equality. Neither can waive the human-readable self-containment requirement,
and neither can substitute for patching the TeX body when a discrepancy is found.

### Done Criteria

The loop can close only when:

```text
all_background_chapters_readable_without_original_papers_open
all_material_derivation_questions_answerable_in_chapter
paper_closed_question_test_has_no_material_failures
notation_consistency_discrepancies_resolved_or_explicitly_branch-preserved
source_compressions_patched_with_reader-facing_math
Claude_or_colleague_review_has_no_material_discrepancy_when_available
MathDevMCP_targeted_audits_have_no_material_unresolved_obligation
PDF_compiles
rendered_text_leakage_check_passes
common_sense_persona_read_accepts_as_self-contained_derivation_foundation
```

The page-scale sanity check remains an evidence guardrail, not a substitute for content:
the expected complete range is still about 85-95 pages, but extra pages count only when
they add source-grounded derivation, notation harmonization, ambiguity preservation, or
reader-facing explanation.

Failure labels:

```text
compiled_pdf_misreported_as_self_contained_derivation
background_chapter_still_requires_original_paper_open
derivation_questions_unanswered_after_revision
notation_drift_hidden_by_prose
review_acceptance_substituted_for_TeX_repair
mathdev_audit_skipped_for_checkable_obligation
page_growth_without_derivation_value
paper_closed_question_test_failed
```

## Successor Execution Record: ROUND8_SOURCE_SURPASSING_CHAPTER_INTEGRATION_FROM_NODE_PACKAGE

Date opened: 2026-06-17

Trigger:

```text
Round 7 accepted a current live-branch per-node derivation package, and its
close record states that the next progress-bearing block is same-TeX
integration into the reader-facing derivation chapter.
```

Action now explicitly recorded:

```text
ROUND8_SOURCE_SURPASSING_CHAPTER_INTEGRATION_FROM_NODE_PACKAGE
```

Objective:

Integrate the Round 7 live-node derivations into the main reader-facing BGS
derivation TeX/PDF so that a senior-PI reader does not need to open the
per-node package separately for the core branch logic.

Evidence contract:

| field | value |
| --- | --- |
| scientific question | Can the current live-node package be converted into reader-facing derivation chapter material without governance leakage or branch overclaiming? |
| exact baseline | Round 6 83-page main PDF/TeX plus Round 7 11-page per-node package and close record. |
| primary criterion | The main TeX/PDF visibly integrates C.75, C.77, C.79, EQ8/C.59, liquidity level/log/measurement, C.62, and post-C.96 YAML-boundary node logic in the branch-consequence/final-forensic sections. |
| veto diagnostics | duplicate sidecar dump; governance/status/file-manifest text in PDF body; singleton corrected model claim; YAML-as-oracle claim; printed-typo proof claim; `.mod`, YAML, Dynare, pydsge, simulation, or estimation work; no new compiled main PDF. |
| explanatory diagnostics | TeX label/phrase checks, `latexmk`, PDF page count, `pdftotext`, rendered target phrase search, leakage search, and close record. |
| not concluded | No final BGS model, no full source-surpassing derivation acceptance, no executable readiness, no runtime/debugging authorization. |
| result artifacts | patched `thesis_snapshot_08_sw_occbin_boehl_bgs_delta.tex/pdf`, refreshed `pdf_text_extract.txt`, `round_08_node_package_integration_ledger.md`, `round_08_common_sense_persona_read.md`, and `round_08_close_record.md`. |

Skeptical audit before execution:

| risk checked | verdict | control |
| --- | --- | --- |
| wrong baseline | pass | use the current 83-page main chapter and the accepted Round 7 node package, not older failed candidate surfaces |
| proxy metric drift | pass with guard | page growth and labels are diagnostics only; rendered text must contain reader-facing derivation/consequence logic |
| missing stop conditions | pass | stop before runtime, model-file, YAML, simulation, estimation, or singleton-branch claims |
| unfair comparison | pass | printed paper, official YAML, and predecessor equations stay typed by role; no source is made an oracle |
| hidden assumptions | pass with guard | all seven live nodes remain branch/boundary objects unless source evidence resolves them |
| stale context | pass | incorporates Round 7 package and Round 6 main PDF status |
| environment mismatch | pass | LaTeX/Markdown checks only |
| artifact-answer mismatch | pass | same-TeX integration directly answers the senior-PI readability problem |

Execution verdict:

```text
AUDIT_VERDICT_PASS_FOR_ROUND8_SOURCE_SURPASSING_CHAPTER_INTEGRATION
```
