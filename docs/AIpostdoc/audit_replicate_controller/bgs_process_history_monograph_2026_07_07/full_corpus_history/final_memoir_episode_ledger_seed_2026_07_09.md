# Final Memoir Episode Ledger Seed

Date: 2026-07-09

Plan:

```text
docs/plans/bgs_process_history_v29_failure_recovery_master_plan_2026_07_09.md
```

This is a seed ledger for the final BGS process-history/tool-design memoir
rewrite. It converts existing episode/delta dossiers into rewrite obligations.
It is not a claim that all 37k inventory files were read, and it is not final
monograph prose.

## Source Substrate

Primary indexes:

```text
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/episode_dossier_index.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/deep_episode_dossier_delta_index.md
```

Available substrate counted on 2026-07-09:

```text
20 shallow episode/disposition files
18 deep episode/delta dossier files
```

## Ledger

| Episode | Source/dossier path | Current evidence status | How V29 underused it | Intended final-memoir use | Design implication |
| --- | --- | --- | --- | --- | --- |
| Active liquidity, QE, and CBL model design | `deep_episode_dossiers/M01_active_liquidity_qe_and_cbl_model_design.md` | Deep dossier exists. | V29 states the active-liquidity issue but does not give enough mathematical/process detail showing how a numerical Cholesky-style failure became a model-design branch. | Write a full scene from prior intuition through rank/curvature evidence to restricted-surface verdict. | Model-design ambiguity must create candidate nodes, not blind optimizer branches. |
| Appendix I-L same-object and best reconstruction | `deep_episode_dossiers/M02_appendix_i_l_same_object_and_best_reconstruction.md` | Deep dossier exists with D444 correction. | V29 compresses I-L into a few pages and does not fully show the shift from exact-public-route blockage to best-available scientific reconstruction. | Expand into four appendix lane chapters or one long chapter with I, J, K, L subsections, each with claim, route, failed evidence, best reconstruction, falsifier. | Exact-replication failure must trigger best-reconstruction protocol, not nonclaim endpoint. |
| D447 final committee report and final audit | `deep_episode_dossiers/M03_d447_final_committee_report_and_final_audit.md` | Deep dossier exists. | V29 describes D447 as anchor but not enough as a reader-facing transformation from evidence packets into committee prose. | Write the story of how a report becomes readable: claim ladder, figures, appendices, final verdict, nonclaims. | Report readiness must be an objective-delta/readback gate, not build success. |
| Dynare bridge and same-surface likelihood | `deep_episode_dossiers/M04_dynare_bridge_and_same_surface_likelihood.md` | Deep dossier exists with concrete surprises. | V29 explains pydsge/Dynare complementarity but underuses evidence that posterior-looking logs and same-surface matching can mislead. | Add a detailed bridge chapter: data, observables, parameter mapping, likelihood accounting, what matched, what did not. | Evidence-class ledger must prevent posterior-looking output and parity checks from overclaiming. |
| Early governance, monograph standard, and reader discovery | `deep_episode_dossiers/M05_early_governance_monograph_standard_and_reader_discovery.md` | Deep dossier exists with key reader-failure surprise. | V29 says old governance existed, but it does not dramatize the actual reader veto: "no humans can understand this report." | Make this a central early chapter: why formal honesty and local review passed while human readability failed. | Add rendered-reader veto as a hard gate, with actual-reader override stronger than persona comfort. |
| Final report assembly and committee submission | `deep_episode_dossiers/M06_final_report_assembly_and_committee_submission.md` | Deep dossier exists. | V29 treats D447 assembly as one episode; final memoir needs committee-submission pressure and repeated gap closure. | Write a report-assembly arc showing blockers, scientific gates, code/doc gates, and final restricted claim. | Completion state must distinguish phase close, report candidate, and submission-ready artifact. |
| OBC lower-bound exactness and approximation | `deep_episode_dossiers/M08_obc_lower_bound_exactness_and_approximation.md` | Deep dossier exists. | V29 has a toy explanation but likely not the requested 4-5 page self-contained explanation plus OccBin comparison history. | Expand into an explanatory chapter: exact OBC, perfect-foresight approximation, accepted approximation, author method versus OccBin. | Solver validation must classify accepted approximation separately from exact structural validation. |
| Posterior, sampler, prior, and ridge debugging | `deep_episode_dossiers/M09_posterior_sampler_prior_and_ridge_debugging.md` | Deep dossier exists. | V29 names posterior traps but does not tell the long ridge/nonidentification debugging story. | Write a sampler chapter with short-run traps, prior-boundary issues, flat ridges, convergence evidence, and nonclaims. | Sampler evidence must be gated by surface, sample, chain length, diagnostics, and claim class. |
| Process-history monograph repair | `deep_episode_dossiers/M10_process_history_monograph_repair.md` plus v29 failed baseline record | Deep dossier thin; new failure record added. | V29 itself repeats the failure it describes: checkpoint accepted under narrow target and then rejected by user under final target. | Make v1-v29 a full meta-episode, including page-padding, short-doc regression, template-design regression, and v29 failure. | Target-class transfer must be blocked by validators; checkpoint acceptance cannot certify final target. |
| Published figures, tables, and counterfactual replay | `deep_episode_dossiers/M11_published_figures_tables_and_counterfactual_replay.md` | Deep dossier exists. | V29 mentions published outputs but not enough about same-object route, stored author outputs, graph replication, and non-replication evidence. | Write a replication-output chapter separating stored-output replay, independent reproduction, and best-available reproduction. | Output replay must be classified by same-object route and independence level. |
| Source-led foundation and candidate tree | `deep_episode_dossiers/M13_source_led_foundation_and_candidate_tree.md` | Deep dossier exists. | V29 explains source-led tree but not enough of the historical transition from local candidate search to foundation-first academic reconstruction. | Write a foundation/candidate-tree arc: failed no-baseline search, GK/SW/OBC baseline, BGS delta, source-backed nodes. | Candidate trees require baseline ancestry and source/code evidence before expansion. |
| Synthetic data recovery and validation | `deep_episode_dossiers/M14_synthetic_data_recovery_and_validation.md` | Deep dossier exists. | V29 compresses implementation parity versus known-truth recovery. | Add an implementation-validation chapter with synthetic parity, recovery limits, and why this mattered for TensorFlow handoff. | Synthetic tests must separate likelihood parity from recovery and economic truth. |
| Trial 1 candidate mods and tool lessons | `deep_episode_dossiers/M15_trial_1_candidate_mods_and_tool_lessons.md` | Deep dossier exists. | V29 gives Trial 1 credit but not enough concrete archaeology of candidate `.mod` files as diagnostic microscopes. | Write a Trial 1 chapter showing what was genuinely useful and why it failed to bind later execution. | Diagnostic model files must be labeled as microscopes, not corrected models. |
| Trial 1 phase plans and governance | `deep_episode_dossiers/M16_trial_1_phase_plans_and_governance.md` | Deep dossier exists but only 2 rows; likely thin. | V29 says governance existed, but this needs more evidence to avoid vague claims. | Expand dossier before final rewrite; use it to explain why plans failed without executable enforcement. | Governance must compile into state checks, not remain prose. |
| Trial 1 reports, reviews, and process logs | `deep_episode_dossiers/M17_trial_1_reports_reviews_and_process_logs.md` | Deep dossier exists. | V29 underdevelops how earlier serious runs added substance but left frontier open. | Add an early-history chapter using concrete reports/reviews/process logs. | A serious run may narrow a frontier without closing the endpoint. |
| Trial 1 research dossiers and proposition packets | `deep_episode_dossiers/M18_trial_1_research_dossiers_and_proposition_packets.md` | Deep dossier exists. | V29 does not clearly distinguish dossier middle layers from final reader-facing chapters. | Use in the architecture chapter to explain evidence substrate versus final prose. | Dossiers are substrate; promotion requires transformation into reader prose. |
| pydsge/YAML runtime compatibility and setup | `deep_episode_dossiers/M20_pydsge_yaml_runtime_compatibility_and_setup.md` | Deep dossier exists with data/parser/environment surprises. | V29 says pydsge archaeology mattered but underuses details: old Python stack, UNKNOWN versions, delimiter/date parsing, YAML witness limits. | Write a runtime archaeology chapter: environment, data, YAML, compatibility shims, package-local evidence, handoff. | Runtime setup is reproducibility evidence, not replication evidence until surface and data contracts pass. |
| Unmapped early support corpus | `deep_episode_dossiers/UNMAPPED_unmapped_early_support_corpus.md` | Deep dossier exists; needs triage. | V29 risks ignoring or overclaiming unmapped material. | Triage into support, new episodes, or discard before final architecture. | Corpus honesty gate must state what is unmapped and why. |
| Artifact inventory and corpus scope | `bgs_artifact_inventory_summary.md`, `corpus_scope.md` | Inventory exists. | V29 cites corpus size but does not translate corpus coverage into narrative confidence and limits. | Add a methods chapter on how the corpus was sampled, inspected, and bounded. | Artifact count is not absorption; corpus methods must be explicit. |
| Cross-episode lesson matrix | `cross_episode_lesson_matrix.tsv`, `cross_episode_lesson_synthesis.md` | Lesson substrate exists. | V29 uses lessons but not always with episode-level proof. | Use as synthesis after episode chapters, not as replacement for them. | Recurring lessons require multi-episode support. |
| Failure-mode preflight and regression audits | `v27_failure_mode_preflight.md`, `v27_failure_regression_audit.md`, `v29_objective_delta_audit.md` | Audit substrate exists, but v29 audit used narrow target. | V29 passed local audits but failed user standard, proving the audits had target-class weakness. | Add a meta-audit chapter showing how validators themselves can be too weak. | Validators must include target-class transfer checks and real reader veto. |
| AI Junior PI mission-control/product lane | `docs/AIpostdoc/mission_control.md`, `docs/AIpostdoc/audit_replicate_controller/state.json` | Control-plane evidence exists. | V29 does not fully connect BGS failures to the product/controller milestone design. | Add a tool-design bridge chapter explaining what the one-command tool must store and reject. | Mission control must govern live stops and transitions, not merely record history. |

## Thin Or Missing Episode Work

These episodes need expansion before a final rewrite:

1. Process-history monograph repair after v29, especially target-class transfer
   failure.
2. Trial 1 phase plans and governance, because the deep dossier has only two
   rows.
3. Unmapped early support corpus triage.
4. Why-controls-failed synthesis across prompts, goal feature, plans, runbooks,
   reviews, and user authorizations.
5. Reader comprehension failure as a concrete, repeated phenomenon, not a
   style complaint.
6. Tool implementation design from failure evidence, including actual schemas,
   validator inputs, and fixture examples.

## First Rewrite Frontier

Do not rewrite the whole TeX yet. The next phase should create expanded
episode dossiers for:

```text
E01_v29_target_class_failure
E02_actual_reader_veto_no_humans_understand
E03_governance_existed_but_did_not_bind
E04_pydsge_runtime_archaeology_data_yaml_environment
E05_appendix_i_l_best_available_reconstruction
E06_dynare_bridge_same_surface_claim_ladder
E07_obc_exactness_vs_accepted_approximation
E08_final_report_assembly_to_D447
E09_trial1_candidate_tree_to_source_led_tree
E10_goal_and_runbook_stop_failure
```

Each dossier should be 1--3 pages and must include: background, chronology,
artifacts inspected, user critique, failure mechanism, repair, lesson, design
implication, and falsifier.

## Nonclaims

This ledger seed does not claim final episode coverage, total corpus reading,
monograph repair, product readiness, universal paper replication, final BGS
truth, or committee acceptance.
