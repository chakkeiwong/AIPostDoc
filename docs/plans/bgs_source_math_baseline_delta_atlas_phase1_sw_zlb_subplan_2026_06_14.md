# BGS Source-Math Atlas Phase 1 Subplan: SW/Pfeifer And ZLB/OBC Layers

Subplan ID:

```text
BGS-ATLAS-PHASE1-SW-ZLB-2026-06-14
```

Master row / authorized frontier:

```text
0.859BO / BGS_SOURCE_MATH_BASELINE_AND_DELTA_ATLAS_BEFORE_DEBUG
```

Phase objective:

```text
Consolidate the two missing baseline layers, SW/Pfeifer and ZLB/OBC, after the already-available
GK2013 layer and before the BGS delta/ambiguity atlas.
```

Status:

```text
execution
```

## Entry Conditions

| entry condition | source artifact / close record | required state | present? |
| --- | --- | --- | --- |
| GK2013 layer available | `canonical_study_copy/`, `source_equation_inventory.md`, `source_grounded_notation_contract.md`, `derivation_obligation_ledger.md` | accepted as the primary bank/QE foundation layer for this package | yes |
| Phase 0 package created | `runbook.md`, `input_manifest.md`, `source_copy_consistency_policy.md`, `baseline_stack_summary.md`, `pre_debug_decision_table.md` | package exists and states no-runtime boundary | yes |
| SW/Pfeifer source inputs available | `sw2007_ecbwp722_pi_reading_note.md`, `sw2007_mod_equation_sequence.md`, `sw2007_pfeifer_equation_order_refresh.md`, `Smets_Wouters_2007_45.mod` | static source/code witnesses only; no run | yes |
| ZLB/OBC source inputs available | `gi2015_occbin_pi_reading_note.md`, `boehl_strobel_2020_zlb_pi_reading_note.md`, `boehl_2021_obc_pi_reading_note.md`, `dynare_occbin_example.mod` | method witnesses only; no run | yes |
| Row ID collision repaired | top-level plan and master program | live BGS row is `0.859BO`, not the collided initial `0.859BM` draft | yes |
| Runtime/debug boundary preserved | top-level plan hard stops | no `.mod` edit, YAML edit, candidate generation, simulation, estimation, posterior, or debug command | yes |

## Required Artifacts

| artifact | path | required before close? | role in next phase |
| --- | --- | --- | --- |
| SW/Pfeifer baseline layer | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_source_math_baseline_delta_atlas_2026_06_14/sw_pfeifer_baseline_layer.md` | yes | tells Phase 2 which macro equations are baseline, which are BGS deltas, and which carry EQ8 risk |
| ZLB/OBC baseline layer | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_source_math_baseline_delta_atlas_2026_06_14/zlb_obc_baseline_layer.md` | yes | tells Phase 2 how to treat constrained policy rates and OBC methods without confusing method with economics |
| Phase 1 close record | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_source_math_baseline_delta_atlas_2026_06_14/phase1_sw_zlb_close_record.md` | yes | states exact Phase 2 handoff and remaining blockers |
| Phase 2 subplan draft | `docs/plans/bgs_source_math_baseline_delta_atlas_phase2_delta_atlas_subplan_2026_06_14.md` | before Phase 2 starts | prevents automatic drift from baseline copying into candidate-debug work |

## Decision Inputs For Next Phase

| decision input | why the next phase needs it | produced by this phase? | artifact/source |
| --- | --- | --- | --- |
| SW macro-family map | Phase 2 must know what BGS borrows from SW before calling something a BGS delta | yes | `sw_pfeifer_baseline_layer.md` |
| EQ8 branch status | Phase 2 must not silently choose between SW paper/code capital-law variants | yes | `sw_pfeifer_baseline_layer.md` |
| SW-to-BGS delta slots | Phase 2 needs named places for H2M/Ricardian split, bank block, QE, policy, observables, and risk-premium/return timing | yes | `sw_pfeifer_baseline_layer.md` |
| ZLB economic constraint semantics | Phase 2 must distinguish notional policy rule, actual constrained policy rate, and constraint inequality | yes | `zlb_obc_baseline_layer.md` |
| OBC solution-method semantics | Phase 2 must not treat OccBin/Boehl method evidence as proof of economic correctness | yes | `zlb_obc_baseline_layer.md` |
| No-run code/method boundary | Phase 2 must preserve that Dynare OccBin and Boehl/pydsge evidence are static witnesses only | yes | `zlb_obc_baseline_layer.md` |

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the SW/Pfeifer macro backbone and ZLB/OBC method layer be made explicit enough that the BGS delta atlas can identify true deltas and ambiguities rather than debugging labels? |
| baseline/comparator | GK2013 accepted layer is inherited; SW/Pfeifer equation order and `.mod` are the macro-backbone comparator; GI2015, Boehl-Strobel 2020, Boehl 2021, and Dynare OccBin example are method comparators. |
| primary criterion | Two source-led layer artifacts exist: one SW/Pfeifer layer preserving equation order/families/EQ8 warning, and one ZLB/OBC layer separating economic constraint semantics from solution/inference method semantics. |
| veto diagnostics | SW/Pfeifer omitted because GK2013 exists; ZLB/OBC omitted or treated as ordinary Taylor-rule text; EQ8 warning suppressed; BGS candidate IDs dominate the layer artifacts; method evidence promoted to economic truth; no source locations; runtime/debug authorization claimed. |
| explanatory diagnostics | coverage of SW families, ZLB/OBC method rows, source/code anchors, notation collisions, BGS-delta slots, and branch/guard implications. |
| not concluded | No final BGS model, no branch truth, no BGS correctness, no executable/runtime readiness, no estimation/replication, no `.mod`/YAML authorization, no thesis progress, and no authorization to debug. |

## Skeptical Plan Audit

| risk checked | verdict |
| --- | --- |
| wrong baseline | `PASS`: GK2013 remains the primary bank/QE layer; Phase 1 only fills the two missing surrounding layers. |
| proxy metrics | `PASS_WITH_LIMITS`: row count/page count cannot certify success; source-role clarity and Phase 2 handoff are primary. |
| missing stop condition | `PASS`: Phase 1 stops after two layer artifacts, close record, and Phase 2 subplan draft. |
| unfair comparison | `PASS`: SW/Pfeifer is a macro-backbone comparator, not a rival to GK2013; ZLB/OBC is method evidence, not economic foundation. |
| hidden assumptions | `PASS_WITH_RECORDED_RISKS`: inherited source roles are audited below as defaults/hypotheses. |
| stale context | `PASS`: consumes the actual-reader failure of the finite-family report and the user's instruction to work backward from source math, not candidate labels. |
| environment mismatch | `PASS`: no runtime or external fetch is needed for Phase 1. |
| artifacts answer question | `PASS`: the two layer files are exactly the missing inputs needed before a BGS delta atlas. |

Audit verdict:

```text
PASS_TO_EXECUTE_PHASE1_SW_ZLB_BASELINE_LAYER_CONSOLIDATION_WITH_NO_RUNTIME
```

## Default And Assumption Audit

| material choice | provenance | justification | failure mode | early diagnostic | promotion status |
| --- | --- | --- | --- | --- | --- |
| Treat GK2013 as already available layer | accepted study-copy/substrate and `baseline_stack_summary.md` | user and prior package agree GK2013 is already mostly built | Phase 1 wastes time rewriting GK instead of filling missing layers | Phase 1 outputs cite GK as inherited and do not rederive it | baseline |
| Treat SW/Pfeifer as macro backbone | SW2007 PI note, Pfeifer `.mod` study copy, source-led refresh | BGS inherits much of the nonfinancial medium-scale DSGE structure from SW-like equations | BGS delta map mislabels ordinary SW equations as BGS inventions | SW layer must preserve SWMOD sequence families and BGS-delta slots | reviewed default for this package |
| Preserve EQ8 as live warning | SW/Pfeifer study-copy and refresh rows | capital-law source/code discrepancy has branch consequences | later debug silently builds the wrong capital law | SW layer must include explicit EQ8 warning and no branch truth claim | active hypothesis/warning |
| Treat ZLB/OBC as method layer | GI2015, Boehl-Strobel 2020, Boehl 2021 notes and OccBin example | BGS uses a constrained policy-rate method; this is not the same as the economic bank/QE model | method success is confused with BGS economic correctness | ZLB/OBC layer must separate constraint, regime logic, and solution/inference method | reviewed default for this package |
| Keep Phase 1 no-run | top-level hard stops and current debug boundary | this is documentation/math atlas work before debugging | accidental runtime creates false readiness or new branch evidence | close record must state no runtime/model/YAML edits occurred | boundary condition |

## Required Checks / Tests / Reviews

| check | command or review target | pass condition | phase-blocking? |
| --- | --- | --- | --- |
| Input path resolution | local file inspection using `sed`, `rg`, `wc`, or equivalent | all cited source/input files are readable or a precise missing-source blocker is recorded | yes |
| SW layer coverage | `sw_pfeifer_baseline_layer.md` | covers SW flex block, production/capital/investment, household/wage/price, policy/shocks/observables, and EQ8 warning | yes |
| ZLB/OBC layer coverage | `zlb_obc_baseline_layer.md` | covers GI2015, Boehl-Strobel 2020, Boehl 2021, Dynare OccBin static witness, and BGS constrained-rate relevance | yes |
| Source-copy/prose boundary | same two layer files | mathematical sequence and definitions are attributed; no bulk verbatim source prose is presented as original final exposition | yes |
| Forbidden-action scan | same two layer files and close record | no runtime/debug/model-file/readiness/final-model authorization language appears | yes |
| Phase handoff | `phase1_sw_zlb_close_record.md` | states what Phase 2 inherits and what remains ambiguous or blocked | yes |
| Next subplan readiness | Phase 2 subplan draft or close-record first action | Phase 2 entry conditions are explicit before delta-atlas execution starts | yes |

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
NO_DEBUGGING_AUTHORIZATION_CLAIM
NO_THESIS_PROGRESS_CLAIM
NO_BULK_VERBATIM_PROSE_IN_FINAL_REPORT
```

## Next-Phase Handoff Contract

The next phase is:

```text
Phase 2: BGS delta and ambiguity atlas
```

| next-phase entry condition | produced by this phase? | artifact path | verifier/check |
| --- | --- | --- | --- |
| SW/Pfeifer macro layer complete enough to compare against BGS | yes | `sw_pfeifer_baseline_layer.md` | SW layer coverage check |
| ZLB/OBC method layer complete enough to classify BGS ZLB rows | yes | `zlb_obc_baseline_layer.md` | ZLB/OBC layer coverage check |
| EQ8 warning carried forward | yes | `sw_pfeifer_baseline_layer.md` | explicit `EQ8_BRANCH_REMAINS_DORMANT_BUT_LIVE` or equivalent |
| Method/economics boundary carried forward | yes | `zlb_obc_baseline_layer.md` | explicit no-run/no-economic-truth language |
| No runtime/debug boundary preserved | yes | `phase1_sw_zlb_close_record.md` | forbidden-action scan |

Decision inputs handed forward:

| next-phase decision input | produced by this phase? | artifact/source | verifier/check |
| --- | --- | --- | --- |
| Which SW equation families are baseline | yes | `sw_pfeifer_baseline_layer.md` | family map present |
| Which BGS features are deltas over SW | yes | `sw_pfeifer_baseline_layer.md` | delta-slot rows present |
| Which ZLB/OBC objects must appear in BGS atlas | yes | `zlb_obc_baseline_layer.md` | constraint/method rows present |
| Which open warnings cannot be collapsed in Phase 2 | yes | both layer files and close record | warnings listed |

## Next Subplan Draft / Refresh

Next subplan path:

```text
docs/plans/bgs_source_math_baseline_delta_atlas_phase2_delta_atlas_subplan_2026_06_14.md
```

Next subplan must state:

```text
phase objective
entry conditions inherited from Phase 1
required artifacts
required checks/tests/reviews
evidence contract
forbidden claims/actions
exact next-phase handoff conditions
stop conditions
```

## Next-Subplan Review Loop

Reviewer:

```text
local_only_for_draft; Claude_read_only_optional_if_Phase_1_finds_material_source_conflict
```

Review question:

```text
Is the Phase 2 delta-atlas subplan consistent, correct, feasible, artifact-complete, boundary-safe,
and capable of being executed without re-discovering the SW/Pfeifer and ZLB/OBC layers?
```

Maximum rounds:

```text
5
```

| round | reviewer | verdict | repair applied | rerun checks | close status |
| --- | --- | --- | --- | --- | --- |
| 0 | local skeptical audit | `PASS_TO_EXECUTE_PHASE1` | current subplan created before baseline-layer execution | input path and coverage targets stated | active |

If review finds a fixable problem, patch the same subplan visibly and rerun focused checks. Do not
create a parallel subplan unless the existing subplan is explicitly superseded and closed.

## Stop Conditions

```text
human_direction_required
permission_blocker
privacy_or_external_disclosure_blocker
runtime_or_model_file_authorization_required
missing_source_evidence
handoff_contract_missing
previous_phase_failed_to_produce_next_phase_entry_conditions
phase1_artifacts_substitute_candidate_ids_for_source_math
sw_layer_omits_eq8_warning
zlb_obc_layer_promotes_method_evidence_to_economic_truth
bulk_verbatim_prose_boundary_violation
```

## Result / Close

Verdict:

```text
PENDING_PHASE1_EXECUTION
```

Close record path:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_source_math_baseline_delta_atlas_2026_06_14/phase1_sw_zlb_close_record.md
```

Authorized next frontier:

```text
After Phase 1 closes: draft or execute Phase 2 BGS delta/ambiguity atlas under the Phase 2 subplan.
```

Non-claims:

```text
No final BGS model, no branch truth, no BGS correctness, no executable/runtime readiness, no
debugging authorization, no `.mod` or YAML authorization, no thesis progress.
```

## 2026-06-15 Correction: Method Order For Real Derivation Chapter

This Phase 1 subplan is retained as a historical atlas-layer plan, but it is too thin for the next
derivation objective. For the real expanded derivation chapter, the ZLB/OBC method sequence must be:

```text
GI2015 OccBin first
-> Boehl 2021 efficient OBC method second
-> Boehl-Strobel 2020 / BGS applied ZLB-OBC bridge third
```

Rationale:

- OccBin is the canonical baseline method for piecewise-linear occasionally binding constraints.
- Boehl 2021 should be understood as an efficient closed-form/spell-duration development relative
  to that baseline, not as an isolated black-box method.
- Boehl-Strobel 2020 and BGS use the method lane in applied estimation context; they should not
  replace the foundational OccBin-to-Boehl derivation sequence.
- `dynare_occbin_example.mod` is an implementation-pattern fallback and syntax witness only; it is
  not a BGS Dynare OccBin implementation.

The successor plan must therefore create a real LaTeX derivation chapter rather than another
`zlb_obc_baseline_layer.md` summary. Required new artifact class:

```text
expanded_derivation_chapter_occbin_then_boehl_then_bgs_delta_pdf
```
