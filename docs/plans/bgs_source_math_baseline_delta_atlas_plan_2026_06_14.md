# BGS Source-Math Baseline And Delta Atlas Plan

Date: 2026-06-14

Objective:

```text
BGS_SOURCE_MATH_BASELINE_AND_DELTA_ATLAS_BEFORE_DEBUG
```

Master-program row:

```text
0.859BO
```

Plan-integrity note:

```text
ROW_ID_COLLISION_REPAIRED_2026_06_14
```

The first draft of this plan used `0.859BM`, but the master program already uses that row ID for a
completed AI-Postdoc product-proposal repair. The live BGS atlas frontier is therefore renumbered
to `0.859BO`. The completed product row remains unchanged.

## Endpoint-Backward Contract

| field | value |
| --- | --- |
| endpoint | `pre_debug_source_math_baseline_delta_atlas` |
| winning line | accepted GK2013 study-copy/substrate -> add SW/Pfeifer macro baseline layer -> add ZLB/OBC method baseline layer -> build BGS delta/ambiguity atlas -> compile readable PDF -> decide whether a later debug contract is mathematically authorized |
| board state | GK2013 is already the primary foundation substrate; BGS finite-family report says no singleton model is identified; debugging `cand_l64a_l68a_eq8a` remains unauthorized |
| move value | make the math stack legible before runtime debugging, so future `.mod` work debugs a sourced model rather than labels |
| governance drift veto | package must contain actual baseline/delta math atlas content, not only plans, ledgers, or close records |
| board-state update | close record must state what is now mathematically clear, what remains ambiguous, and whether a debug contract is still blocked or ready for a separate authorization decision |

## Evidence Contract

| field | value |
| --- | --- |
| scientific question | Can we create a source-faithful baseline-plus-delta mathematical atlas showing how BGS is built from GK2013, SW/Pfeifer, and ZLB/OBC layers, and where BGS becomes ambiguous or under-specified before executable debugging? |
| exact baseline | Existing GK2013 study-copy/substrate, SW/Pfeifer `.mod` and study-copy/alignment package, BGS source-equation inventory/notation/project-extension map, BGS paper PI note, YAML witness, and OBC/ZLB method notes. |
| primary criterion | A reader-facing atlas exists that states the baseline stack, normalizes notation, records SW/Pfeifer and ZLB/OBC baseline layers, maps BGS deltas, and lists ambiguity/branch implications before any debug command. |
| veto diagnostics | atlas starts from BGS candidates instead of baseline stack; SW/Pfeifer or ZLB/OBC baseline omitted; GK2013 substrate ignored; candidate IDs replace mathematical explanation; ambiguity ledger missing; branch implications missing; final singleton/debug readiness claim; bulk copied prose presented as original final exposition; no rendered/PDF check if PDF is compiled. |
| explanatory diagnostics | coverage rows for baseline blocks, notation-consistency rows, BGS delta rows, ambiguity/branch rows, PDF/page count, text extraction, local readability check. |
| artifact preserving result | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_source_math_baseline_delta_atlas_2026_06_14/` |
| not concluded | No final BGS model, no branch truth, no BGS correctness, no executable/runtime readiness, no estimation/replication, no thesis progress, no authorization to debug. |

## Source-Copy And Consistency Policy

The exercise is source-led. It should follow canonical mathematical order and notation closely.

Allowed and encouraged:

- copy/reproduce mathematical expressions, equation ordering, variable definitions, and model
  sequence with attribution and source locations;
- mirror source notation first, then add a unified-notation column;
- quote short source-prose snippets only where exact wording is needed to diagnose ambiguity;
- paraphrase longer prose while preserving the source's technical meaning;
- flag every inconsistency, missing transition, or notation conflict instead of smoothing it over.

Not allowed in the final reader-facing report:

- bulk verbatim prose copying from papers or books;
- un-attributed source text;
- replacing source-order reconstruction with invented textbook exposition;
- treating source consistency as correctness of BGS.

## Scope

In scope:

1. Reuse accepted GK2013 source-copy/substrate as baseline layer 1.
2. Add or consolidate SW/Pfeifer macro baseline layer as baseline layer 2.
3. Add or consolidate ZLB/OBC method baseline layer as baseline layer 3.
4. Build the BGS delta atlas:
   - source math;
   - unified notation;
   - BGS delta from baseline;
   - ambiguity/missing step;
   - branch/candidate implication;
   - pre-debug decision.
5. Compile a readable PDF if the atlas body is substantive.

Out of scope:

- new runtime/debug commands;
- `.mod` or YAML edits;
- candidate generation;
- simulation, estimation, likelihood, posterior, MCMC/HMC;
- claims that BGS is now correct or identified.

## Required Artifacts

```text
runbook.md
input_manifest.md
baseline_stack_summary.md
source_copy_consistency_policy.md
sw_pfeifer_baseline_layer.md
zlb_obc_baseline_layer.md
bgs_delta_ambiguity_atlas.md
notation_consistency_matrix.md
pre_debug_decision_table.md
bgs_source_math_baseline_delta_atlas.md
bgs_source_math_baseline_delta_atlas.tex or no_pdf_compile_note.md
bgs_source_math_baseline_delta_atlas.pdf if compiled
bgs_source_math_baseline_delta_atlas_pdf_text.txt if compiled
local_readability_and_coverage_check.md
senior_pi_readout.md
close_record.md
```

## Skeptical Plan Audit

| risk checked | verdict |
| --- | --- |
| wrong baseline | `PASS_WITH_CONSTRAINT`: starts from GK2013/SW/Pfeifer/ZLB-OBC baseline stack, not BGS candidate IDs. |
| proxy metrics | `PASS_WITH_LIMITS`: page count and row count cannot certify usefulness; consistency and delta clarity are primary. |
| missing stop condition | `PASS`: stop after atlas PDF/readability check and pre-debug decision table. |
| unfair comparison | `PASS`: SW/Pfeifer and OBC/ZLB are baseline/method layers, not suppressed because GK2013 is primary. |
| hidden assumptions | `PASS_WITH_LIMITS`: baseline stack is inherited from accepted substrate; gaps must remain visible. |
| stale context | `PASS`: consumes 0.859BH actual-reader failure and finite-family conclusion. |
| environment mismatch | `PASS`: no runtime; PDF compile is local document build only. |
| artifacts answer question | `PASS`: atlas and delta table directly answer whether debugging is mathematically grounded. |

Audit verdict:

```text
PASS_TO_EXECUTE_SOURCE_MATH_BASELINE_DELTA_ATLAS_WITH_NO_RUNTIME
```

## Phase Plan

| phase | objective | outputs | stop/check |
| --- | --- | --- | --- |
| Phase 0 | package setup and input manifest | `runbook.md`, `input_manifest.md`, `source_copy_consistency_policy.md` | inputs resolve or blocker recorded |
| Phase 1 | baseline stack consolidation | `baseline_stack_summary.md`, `sw_pfeifer_baseline_layer.md`, `zlb_obc_baseline_layer.md` | SW and ZLB/OBC layers are not omitted |
| Phase 2 | BGS delta and ambiguity atlas | `bgs_delta_ambiguity_atlas.md`, `notation_consistency_matrix.md`, `pre_debug_decision_table.md` | line 64, line 68, EQ8, CBL, OBC/ZLB, QE/YAML are covered |
| Phase 3 | reader-facing report and PDF | `bgs_source_math_baseline_delta_atlas.md`, optional PDF/text | body substantive; candidate IDs demoted behind math explanation |
| Phase 4 | local checks and closeout | coverage/readability check, senior PI readout, close record | no debug/runtime authorization claimed |

## Phase Subplans

The SW/Pfeifer and ZLB/OBC additions are long enough that Phase 1 must run under a dedicated
subplan rather than as an informal continuation. GK2013 is already available as the accepted
primary layer, so Phase 1 should spend its effort on the two missing layers and on the exact
handoff into the BGS delta atlas.

| subplan_id | phase | path | status | required close before next phase? |
| --- | --- | --- | --- | --- |
| `BGS-ATLAS-PHASE1-SW-ZLB-2026-06-14` | Phase 1 | `docs/plans/bgs_source_math_baseline_delta_atlas_phase1_sw_zlb_subplan_2026_06_14.md` | closed pass with limits | yes |
| `BGS-ATLAS-PHASE2-DELTA-AMBIGUITY-2026-06-14` | Phase 2 | `docs/plans/bgs_source_math_baseline_delta_atlas_phase2_delta_atlas_subplan_2026_06_14.md` | closed pass with limits | yes |

Phase 1 may close only after:

- `sw_pfeifer_baseline_layer.md` exists and preserves SW/Pfeifer equation order, macro-family
  roles, BGS deltas, and the EQ8 warning;
- `zlb_obc_baseline_layer.md` exists and distinguishes the economic ZLB constraint from the
  OBC/OccBin/Boehl solution-method layer;
- `phase1_sw_zlb_close_record.md` states what Phase 2 inherits and what remains blocked;
- the next Phase 2 delta-atlas subplan is drafted or explicitly recorded as the first required
  action after Phase 1.

## Hard Stops

```text
NO_RUNTIME
NO_MOD_EDIT
NO_YAML_EDIT
NO_CANDIDATE_GENERATION
NO_FINAL_DEBUGGED_MODEL_CLAIM
NO_SINGLETON_CORRECTED_MODEL_CLAIM
NO_BRANCH_TRUTH_CERTIFIED
NO_BGS_CORRECTNESS_CLAIM
NO_EXECUTABLE_READINESS_CLAIM
NO_RUNTIME_READINESS_CLAIM
NO_THESIS_PROGRESS_CLAIM
NO_BULK_VERBATIM_PROSE_IN_FINAL_REPORT
```

## 2026-06-15 Correction: Atlas Is Not The Derivation Chapter

Actual-reader and PI discussion on 2026-06-15 supersedes this plan as a sufficient route to a BGS
derivation foundation. The 11-page atlas and its sidecars remain useful as source-disposition
evidence, but they are not a real derivation chapter and must not be treated as the foundation for
debugging or BGS delta inference.

Corrected successor frontier:

```text
BGS_EXPANDED_SOURCE_LED_DERIVATION_CHAPTER_GK_SW_OCCBIN_BOEHL_BGS_DELTA
```

The successor must build from the actual `thesis_snapshot_08` GK derivation document, keep the
30-page GK chapter intact, and add dense source-led derivation chapters in this order:

```text
GK2013 existing derivation chapter
-> SW2007/Pfeifer macro derivation chapter
-> GI2015 OccBin derivation chapter
-> Boehl 2021 OBC derivation chapter
-> Boehl-Strobel/BGS applied ZLB/OBC bridge
-> BGS delta and ambiguity chapter
```

GI2015 OccBin must precede Boehl 2021 because OccBin is the baseline OBC solution-method layer
from which Boehl's closed-form spell-duration work is best understood. Boehl 2021 is then the
primary source for the efficient OBC method used downstream by BGS-style work. Boehl-Strobel 2020
and BGS code/paper evidence enter after that as applied estimation/BGS-near witnesses.

Veto for successor work:

```text
thin_atlas_substituted_for_real_derivation_chapter
boehl_obc_summarized_without_occbin_foundation
occbin_dynare_example_treated_as_bgs_implementation
zlb_max_rule_written_without_solution_method_derivation
debugging_authorized_before_gk_sw_occbin_boehl_delta_chapter
```
