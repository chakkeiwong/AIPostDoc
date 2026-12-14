# AI-PostDoc Workbench Real-Artifact Trial Ledger

Date created: 2026-06-09
Purpose: compact navigation ledger for real-artifact Workbench trials.

This ledger is not a proposal, thesis-progress claim, product-capability claim, or substitute for
trial close records. It points future agents to what each trial proved, what it did not prove, and
where to restart.

Post-Trial-B selector:

```text
docs/AIpostdoc/reviews/post_trial_b_next_frontier_selector_2026_06_09/selector_record.md
```

Selector recommendation:

```text
TRIAL_C_ADOPTION_CASE_DOSSIER_SLICE
```

Selector boundary:

```text
MS08E_CHAPTER1_DENSE_CLOSURE_POLISH remains deferred, not rejected. The selector does not authorize
Trial C execution without a dedicated Trial C plan and user approval.
```

Trial C close:

```text
docs/AIpostdoc/reviews/trial_c_adoption_case_dossier_slice_2026_06_10/close_record.md
```

Supervised PI-facing pilot preflight:

```text
docs/AIpostdoc/reviews/supervised_pi_facing_workbench_pilot_preflight_2026_06_10/preflight_readiness_verdict.md
```

Pilot preflight status:

```text
READY_FOR_USER_APPROVAL_OF_SUPERVISED_PI_FACING_PILOT
```

Supervised PI-facing pilot close:

```text
docs/AIpostdoc/reviews/supervised_pi_facing_workbench_pilot_2026_06_10/close_record.md
```

Pilot close status:

```text
CLOSED_PASS_FOR_SUPERVISED_PI_FACING_RESTART_DECISION_WITH_LIMITS
```

| trial | artifact type | source artifact | wrong restart blocked | allowed restart | package | validation | review | source artifact patched | proposal impact | remaining limitation | next frontier | non-claims |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Trial A | BGS runtime-readiness evidence memo | `docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/bgs_extension_derivation_package/bgs_pydsge_bank_block_runtime_validation_result_2026_06_07.md` | pydsge install/runtime/debugging, OBC/likelihood/posterior/counterfactual work, BGS correctness, thesis progress, product capability, implementation spec, approval probability | `historical_predecessor_and_closest_executable_baseline_selection` | `docs/AIpostdoc/reviews/trial_a_bgs_runtime_readiness_workbench_2026_06_08/generated_package/` | accepted, zero errors | local common-sense PASS; Claude ACCEPT | yes, Workbench restart block added 2026-06-09 | proposal updated with completed Trial A proof exhibit | one artifact type only; no repeatability yet | Trial B/C on different artifact type | not BGS correctness, not pydsge runtime validation, not product capability, not thesis progress, not funding/panel readiness |
| Trial B | MS08D learner-comprehension pass/close artifact | `docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/ms08d_source_led_learner_comprehension_pass.md` | thesis progress, final thesis readiness, Snapshot 08 finality, foundation readiness, executable validation, BGS correctness/replication, product capability, implementation readiness/spec, approval probability, funding/panel readiness | `MS08E_CHAPTER1_DENSE_CLOSURE_POLISH` | `docs/AIpostdoc/reviews/trial_b_learner_comprehension_workbench_2026_06_09/generated_package/` | accepted, zero errors | local common-sense PASS; Claude ACCEPT | yes, Workbench restart block added 2026-06-09 | not yet integrated into proposal; this is restart-boundary evidence only | two artifact types now, still supervised and deterministic; no adoption/user-facing dossier trial yet | Trial C/adoption-case dossier slice, or separately approved MS08E if continuing Snapshot 08 lane | not thesis progress, not Snapshot finality, not final thesis readiness, not executable validation, not BGS correctness, not product capability, not implementation readiness, not funding/panel readiness |
| Trial C | human-facing adoption-case dossier slice | `docs/AIpostdoc/reviews/trial_c_adoption_case_dossier_slice_2026_06_10/repaired_adoption_case_dossier_slice.md` | internal evidence list substituted for adoption case; pilot decision hidden behind governance/checklist language; broad builder/funder/funding/product overclaim | `SUPERVISED_PI_FACING_WORKBENCH_PILOT_PLAN` | `docs/AIpostdoc/reviews/trial_c_adoption_case_dossier_slice_2026_06_10/` | weak slice BLOCK; repaired slice PASS checklist; local PASS_WITH_LIMITS | Claude ACCEPT_WITH_LIMITS | N/A | creates bounded PI-facing adoption-case slice; not integrated into a full proposal PDF | strong enough for one supervised PI-facing pilot decision only; builder/funder adoption remains deferred | supervised PI-facing Workbench pilot plan, or builder/funder adoption-case repair if target reader changes | not product capability, not implementation readiness, not funding/panel readiness, not proposal acceptance, not thesis progress, not BGS correctness, not unsupervised autonomy |
| Supervised PI pilot | active BGS controller artifact | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_whole_paper_annotation_hypothesis_tree_controller_2026_06_09.md` | line64-only top-level restart, candidate model authoring, clean `.mod`, YAML edits, pydsge/Dynare/runtime work, validation/empirical claims, BGS correctness, thesis progress, product capability, implementation readiness, funding-panel readiness | `NEXT_ACTION_BGS_WHOLE_PAPER_ANNOTATION_AND_HYPOTHESIS_TREE_GATE` | `docs/AIpostdoc/reviews/supervised_pi_facing_workbench_pilot_2026_06_10/` | checklist PASS; `restart.json` valid JSON | local PASS; Claude PASS | yes, PI-facing restart boundary added 2026-06-10 | strengthens proposal evidence for supervised PI objective-memory rescue only; not yet integrated into a proposal PDF | one BGS controller artifact only; supervised PI-facing boundary, not builder/funder adoption or unsupervised autonomy | PI approve/reject execution of `NEXT_ACTION_BGS_WHOLE_PAPER_ANNOTATION_AND_HYPOTHESIS_TREE_GATE` | not BGS correctness, not executable/runtime/candidate-model readiness, not thesis progress, not product capability, not implementation readiness, not funding/panel readiness, not unsupervised autonomy |
