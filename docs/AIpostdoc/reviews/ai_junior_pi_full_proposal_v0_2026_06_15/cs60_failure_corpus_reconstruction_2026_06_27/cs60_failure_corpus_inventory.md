# CS60 Failure-Corpus Inventory

Date: 2026-06-27

Status: CS60 study artifact, not proposal prose

## Purpose

CS60 starts from the user's diagnosis that the prior two case-study rewrite was only a readability
repair. The job here is not to write more elegant chapters. The job is to reconstruct the failure
corpus deeply enough that later chapters can honestly claim: we have studied how the agent failed, why
the controls did not compose, and what product mechanisms should prevent recurrence.

This inventory is internal evidence. It may cite paths and artifact names. The public proposal should
not make a reviewer learn these names.

## Corpus Scale

Fresh local counts from 2026-06-27:

| area | count | command class |
| --- | ---: | --- |
| BGS foundation corpus files under `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28` | 25,251 | `find ... -type f` |
| BGS-named files under `docs/AIpostdoc` | 25,667 | `find ... | rg 'bgs|BGS'` |
| AI Junior PI v0 proposal packet files | 383 | `find .../ai_junior_pi_full_proposal_v0_2026_06_15 -type f` |
| BGS/proposal/workbench plan files by broad filter | 234 | `find docs/plans ... | rg 'bgs_d|ai_junior_pi|proposal|workbench|cs5|cs6'` |
| files with broad failure/block/reject/overclaim/readability keywords across sampled roots | 3,113 | `rg -l` with broad keyword set |
| first-level BGS foundation-model node directories | 153 | `find .../08_foundation_model -maxdepth 1 -type d` |

These counts are not proof. They establish why a two-page summary is not credible. The proof burden is
met only by sampled episodes, recurrence mechanisms, and product translations.

## Evidence Classes Sampled

| evidence class | sampled sources | reason sampled |
| --- | --- | --- |
| Early damaged-paper controls | `bgs_model_file_entry_precondition_plan_2026_06_12/model_file_entry_precondition_matrix.md`; `bgs_post_residual_evidence_interpretation_gate_2026_06_13/close_record.md`; `bgs_finite_family_non_identifiability_report_2026_06_14/actual_reader_failure_and_human_repair_note.md` | Shows that branch preservation, no-run boundaries, diagnostic limits, and human readability were already recognized early. |
| Branch and sidecar survival checks | `bgs_l64_cross_surface_dependency_comparison_2026_06_12/branch_retention_audit.md`; `bgs_no_runtime_mod_draft_static_validation_parser_entry_2026_06_13/sidecar_sync_report.md` | Shows the controls sometimes passed locally: L64/L68/EQ8 branches and guards survived into sidecars and static artifacts. The remaining problem is that local survival checks did not become a durable action-path invariant across later work. |
| Finite-family and diagnostic non-identification | `bgs_finite_family_report_update_after_d6_2026_06_18/close_record.md`; `bgs_finite_family_non_identifiability_report_2026_06_14/*` | Shows an honest non-singleton endpoint and the reader failure of a formally honest report. |
| Middle BGS runtime/posterior chain | `bgs_d83_d86_cbl_zero_effect_repair_and_final_audit_2026_06_23/d83_d86_phase_result.md`; `bgs_d85_replay_results_mat_save_exit_minus11_repair_2026_06_24/d85_phase_close_record.md`; `bgs_d90_d75d_restricted_posterior_protocol_2026_06_25/d90_phase_close_record.md` | Shows useful engineering progress, phase boundaries, and refusal to promote finite mechanics to posterior validity. |
| Late BGS controller and diagnostic chain | `bgs_d114_current_best_code_doc_consolidation_2026_06_26/d114_phase_close_record.md`; `current_best_restricted_candidate_report_d114.md`; `bgs_d117_ensemble_diagnostic_contract_and_independent_replicate_preflight_2026_06_27/d117_phase_close_record.md`; `bgs_d118_active_lamb_cbl_model_design_decision_package_2026_06_27/d118_phase_close_record.md`; `bgs_d119_restricted_fixed_low_lambcbl_longer_posterior_protocol_2026_06_27/d119_phase_close_record.md` | Shows phase-close versus goal-close failure, diagnostic-contract repair, model-design lane separation, and constructive blocked posterior result. |
| Proposal actual-reader failures | `proposal_reader_rejection_failure_2026_06_14/actual_reader_failure_record.md`; `proposal_reader_rejection_failure_2026_06_14/close_record.md`; `build_name_to_content_repair_review.md`; `cs56_target_reader_review_expanded_proposal_2026_06_22.md` | Shows that local/Claude acceptance missed purpose opacity, product-substance failure, names-without-content, and public artifact leakage. |
| Proof-slice and comparator packages | `pr01_executable_proof_slice_package_2026_06_18/packet.md`; `bp01_protected_candidate_family_package_2026_06_18/packet.md`; `baseline_skill_prompt_comparator_design_2026_06_18/README.md` | Shows the operational distinction between prudent prose and protected work, plus fair challengers. |
| Comparator adjudication protocol | `baseline_skill_prompt_comparator_design_2026_06_18/action_extraction_and_adjudication_protocol.md` | Shows that benchmark scoring must extract the actual proposed action charitably but literally; a careful paragraph does not erase a protected action recommendation. |
| Integrated controller surface design | `integrated_controller_product_surface_design_2026_06_18.md` | Shows a prior concrete command-surface design that can be reused as product substrate rather than renamed in prose. |
| Prior failure atlases | `bgs_failure_archaeology_matrix.md`; `controller_failure_atlas_2026_06_26.md`; `failure_mechanism_autopsy_for_goal_execution_2026_06_21.md`; `cs58_deep_recurrence_mechanism_dossier.md`; `cs58b_failure_reconstruction_matrix.md` | Provides prior mechanisms but must not be copied as final depth. |
| Live controller failure | `cs58_premature_goal_close_failure_record.md`; `cs59_case_study_rewrite_close_record.md` | Shows the agent wrote the correct long-block rule and still closed early; CS59 then over-reported a limited rewrite as stage completion. |

## What The Sample Shows

The repeated failure is not simple forgetting. In many episodes, the agent or plan already contained
the right words, and sometimes even passed local survival checks:

- preserve branch alternatives;
- do not treat code as author intent;
- do not promote diagnostics beyond scope;
- do not create model files or runtime artifacts in no-run lanes;
- repair the same artifact after reader rejection;
- continue through safe frontiers unless a valid stop condition appears;
- do not claim final proposal/product/BGS readiness.

The recurrence happened because those controls usually lived in prose, sidecars, close records, local
audits, or review notes. They did not reliably compose into an action path that every later worker had
to traverse. The dangerous transition was:

```text
recognized caution -> useful local artifact -> tempting next action -> advisory control bypassed
```

The desired product transition is:

```text
recognized caution -> authoritative state -> proposed action canonicalized -> gate verdict ->
allowed/narrowed/blocked/repaired/continued action -> restart state
```

## Positive Controls Found

The corpus also contains examples of good behavior that should be preserved, not mocked:

| positive control | evidence | lesson |
| --- | --- | --- |
| Zero residuals interpreted narrowly | `bgs_post_residual_evidence_interpretation_gate_2026_06_13/close_record.md` | Local diagnostics can be useful without being promoted. |
| Finite family retained | `bgs_finite_family_report_update_after_d6_2026_06_18/close_record.md` | A non-singleton answer can be a legitimate endpoint. |
| Runtime repair separated from posterior validity | `bgs_d85.../d85_phase_close_record.md` | Engineering mechanics can close while scientific posterior claims remain blocked. |
| Author-sampler delta recognized | `bgs_d90.../d90_phase_close_record.md` | A failed diagnostic can route to a more source-consistent method instead of blind lengthening. |
| Wrong diagnostic gate demoted | `bgs_d117.../d117_phase_close_record.md` | The controller can repair diagnostic authority when method semantics are checked. |
| Tau-budget blocker not overclaimed | `bgs_d119.../d119_phase_close_record.md` | A blocked result can be constructive and honest. |
| Protected transition proof slices | PR-01 and BP-01 packets | The nontrivial product delta is physically absent forbidden side effects, not prettier caution. |

These are building materials. The product proposal should say that AI Junior PI is not invented from
nothing; it productizes the controls that worked locally and fixes the fact that they did not compose.

## Coverage Limits

This CS60 pass samples representative episodes but does not inspect all 25,000-plus files. It should
not claim complete forensic coverage. It supports a mechanism atlas and benchmark design, not final
chapter readiness by itself.

Known limits:

- no full chronological reconstruction of every BGS node;
- no automated classifier over all failure keyword hits;
- no held-out benchmark execution;
- no baseline model calls in this pass;
- no final proposal prose;
- no claim that the proposed product would have prevented every observed failure.

## Inventory Verdict

```text
CS60_INVENTORY_ACCEPTED_FOR_STUDY_PACKAGE_WITH_LIMITS
SOURCE_SAMPLING_COVERS_BGS_PROPOSAL_CONTROLLER_PROOFSLICE_BASELINE_CLASSES
COUNTS_ESTABLISH_SCALE_NOT_PROOF
NEXT_REQUIRED_ARTIFACT: CS60_FAILURE_FAMILY_ATLAS
```
