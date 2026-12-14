# Audit-Replicate Compact Implementation Manual

Status: LOCAL CONTROLLER SURFACE MANUAL ONLY. This is not_product_readiness, not_universal_paper_replication, and not_final_BGS_truth.

Source design artifact: `docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v18.tex`

## Summary

- implemented_local_surface: 24
- partial_local_surface: 0
- blocked_pending_authorization: 0
- planned_future_surface: 0

## Command Map

### dynaremcp audit-replicate init

Implementation status: `implemented_local_surface`

Artifacts:
- `run_manifest.json`
- `controller_state.json`
- `tool_implementation_manual.json`

Validator surfaces:
- `validate_audit_replicate_run`

Allowed claim: A local BGS replay/backtest run directory can be initialized with explicit nonclaims.

Forbidden claim: Product readiness, fresh-paper audit, or final BGS truth.

### dynaremcp audit-replicate validate

Implementation status: `implemented_local_surface`

Artifacts:
- `validation JSON payload`

Validator surfaces:
- `all _validate_* routines`

Allowed claim: A current local run directory passes schema, status, and nonclaim checks.

Forbidden claim: Scientific correctness, exact replication, or public retrieval completion.

### dynaremcp audit-replicate status

Implementation status: `implemented_local_surface`

Artifacts:
- `gate-transition status payload`

Validator surfaces:
- `inspect_audit_replicate_status`

Allowed claim: The current gate and next local frontier are inspectable.

Forbidden claim: Endpoint completion unless gates prove it.

### dynaremcp audit-replicate resume

Implementation status: `implemented_local_surface`

Artifacts:
- `resume-readiness payload`

Validator surfaces:
- `resume_audit_replicate_run`

Allowed claim: The run can resume from recorded local frontier state.

Forbidden claim: Safe unsupervised autonomy beyond validated state.

### dynaremcp audit-replicate replay-map

Implementation status: `implemented_local_surface`

Artifacts:
- `bgs_replay_adapter_manifest.json`

Validator surfaces:
- `_validate_replay_adapter`

Allowed claim: Existing D447 evidence is mapped into workflow phases as replay evidence.

Forbidden claim: New BGS replication evidence.

### dynaremcp audit-replicate source-corpus-manifest

Implementation status: `implemented_local_surface`

Artifacts:
- `source_corpus/corpus_manifest.json`

Validator surfaces:
- `_validate_source_corpus_manifest`

Allowed claim: Corpus-intake obligations are scaffolded.

Forbidden claim: Public retrieval, source completeness, or source reading.

### dynaremcp audit-replicate phase-templates

Implementation status: `implemented_local_surface`

Artifacts:
- `phase_templates.json`
- `repair_loop_policy.json`

Validator surfaces:
- `_validate_phase_templates`
- `_validate_repair_loop_policy`

Allowed claim: Workflow phases and repair-loop policy are locally inspectable.

Forbidden claim: Plan acceptance as scientific progress.

### dynaremcp audit-replicate protected-actions

Implementation status: `implemented_local_surface`

Artifacts:
- `protected_actions.json`
- `authorization_records.jsonl`

Validator surfaces:
- `_validate_protected_actions`
- `_validate_authorization_records`

Allowed claim: Safe local and protected actions are inspectable.

Forbidden claim: Runtime, public retrieval, source edits, or publication without explicit authorization.

### dynaremcp audit-replicate check-action

Implementation status: `implemented_local_surface`

Artifacts:
- `action gate payload`

Validator surfaces:
- `check_audit_replicate_action`

Allowed claim: A named action is accepted or blocked under current authorization records.

Forbidden claim: Permission by warning or implication.

### dynaremcp audit-replicate state-machine

Implementation status: `implemented_local_surface`

Artifacts:
- `controller_state_machine.json`

Validator surfaces:
- `_validate_state_machine`

Allowed claim: Local controller state and invalid-stop logic are explicit.

Forbidden claim: Product runtime readiness.

### dynaremcp audit-replicate pilot-screening

Implementation status: `implemented_local_surface`

Artifacts:
- `pilot_screening_package.json`

Validator surfaces:
- `_validate_pilot_screening`

Allowed claim: Fresh-pilot screening criteria exist locally.

Forbidden claim: Fresh-pilot launch.

### dynaremcp audit-replicate no-run-certificate

Implementation status: `implemented_local_surface`

Artifacts:
- `candidate_no_run_certificates.jsonl`

Validator surfaces:
- `_validate_no_run_certificates`

Allowed claim: A blocked candidate can close with a local no-run certificate.

Forbidden claim: Claiming the blocked route was run.

### dynaremcp audit-replicate foundation-contract

Implementation status: `implemented_local_surface`

Artifacts:
- `foundation_contract.json`

Validator surfaces:
- `_validate_foundation_contract`

Allowed claim: Foundation-first obligations are a local gate before broad debugging.

Forbidden claim: Automatic foundation generation or derivation completion.

### dynaremcp audit-replicate foundation-workbench

Implementation status: `implemented_local_surface`

Artifacts:
- `foundation/source_equation_sequence.json`
- `foundation/source_grounded_notation_map.json`
- `foundation/derivation_obligation_ledger.json`
- `foundation/project_delta_map.json`
- `foundation/reader_comprehension_repair_pass.json`
- `inventories/assumption_inventory.json`
- `code/code_or_no_run_alignment.json`

Validator surfaces:
- `_validate_foundation_workbench`

Allowed claim: Foundation-workbench slots exist and are honest empty scaffolds.

Forbidden claim: Source-derived foundation or automatic derivation.

### dynaremcp audit-replicate hypothesis-node

Implementation status: `implemented_local_surface`

Artifacts:
- `hypothesis_nodes.jsonl`

Validator surfaces:
- `_validate_hypothesis_nodes`

Allowed claim: A local source-backed hypothesis node card can be appended.

Forbidden claim: Algorithmic discovery or final candidate truth.

### dynaremcp audit-replicate candidate-family-registry

Implementation status: `implemented_local_surface`

Artifacts:
- `candidate_tree/candidate_family_registry.json`

Validator surfaces:
- `_validate_candidate_family_registry`

Allowed claim: Candidate families, ranking policy, and falsifier policy are scaffolded.

Forbidden claim: Final candidate set or exact replication.

### dynaremcp audit-replicate objective-delta

Implementation status: `implemented_local_surface`

Artifacts:
- `report_objective_deltas.jsonl`

Validator surfaces:
- `_validate_objective_deltas`

Allowed claim: A report checkpoint can show a reader-facing body delta tied to a named gap.

Forbidden claim: Prose quality, committee readiness, or product readiness.

### dynaremcp audit-replicate runtime-rung

Implementation status: `implemented_local_surface`

Artifacts:
- `runtime_rungs.jsonl`

Validator surfaces:
- `_validate_runtime_rungs`

Allowed claim: A local runtime-evidence record can be appended without launching runtime.

Forbidden claim: Runtime execution or scientific interpretation beyond the rung.

### dynaremcp audit-replicate same-object-bridge

Implementation status: `implemented_local_surface`

Artifacts:
- `same_object_bridges.jsonl`

Validator surfaces:
- `_validate_same_object_bridges`

Allowed claim: A cross-implementation bridge contract can be recorded before interpreting parity.

Forbidden claim: Function-level equality or parity without object mapping.

### dynaremcp audit-replicate report-blueprint

Implementation status: `implemented_local_surface`

Artifacts:
- `human_report_blueprint.json`

Validator surfaces:
- `_validate_report_blueprint`

Allowed claim: Reader-facing report architecture and required evidence objects are contracted.

Forbidden claim: Generated final report.

### dynaremcp audit-replicate report-readiness

Implementation status: `implemented_local_surface`

Artifacts:
- `human_report_readiness.json`

Validator surfaces:
- `_validate_report_readiness`

Allowed claim: Report gaps are visible chapter by chapter.

Forbidden claim: Reader prose completion.

### dynaremcp audit-replicate report-draft-scaffold

Implementation status: `implemented_local_surface`

Artifacts:
- `report/human_report_draft_scaffold.md`

Validator surfaces:
- `_validate_report_draft_scaffold`

Allowed claim: Draft-only report placeholders can be written with nonclaims.

Forbidden claim: Final report or committee-ready prose.

### dynaremcp audit-replicate tool-traceability

Implementation status: `implemented_local_surface`

Artifacts:
- `tool_design_traceability.json`
- `report/tool_design_traceability.md`

Validator surfaces:
- `_validate_tool_design_traceability`

Allowed claim: Tool-design lessons map to implementation status and gaps.

Forbidden claim: Product readiness.

### dynaremcp audit-replicate implementation-manual

Implementation status: `implemented_local_surface`

Artifacts:
- `tool_implementation_manual.json`
- `report/tool_implementation_manual.md`

Validator surfaces:
- `_validate_implementation_manual`

Allowed claim: Current local command/artifact/status map is generated and validated.

Forbidden claim: Product readiness, universal replication, public retrieval, runtime, or automatic derivation.

## Protected Actions

- `bounded_public_retrieval`
- `run_pydsge_runtime`
- `run_dynare_runtime`
- `run_broad_mcmc`
- `edit_source_yaml`
- `edit_source_data`
- `edit_source_model`
- `external_disclosure`
- `publication_or_committee_submission`
- `final_scientific_truth_claim`
- `product_readiness_claim`

## Gap Map

- `implemented_local_surface`: Local BGS replay/backtest controller surfaces can write and validate contracts, ledgers, scaffolds, reports, and protected-action records.
- `partial_local_surface`: Fresh-paper generalization remains partial because public source capture, source reading, foundation derivation, code/data inspection, and bounded diagnostics are not performed here.
- `blocked_pending_authorization`: Fresh small-paper pilot launch is blocked until bounded public retrieval and any needed runtime are explicitly authorized.
- `planned_future_surface`: Product-quality one-command execution across fresh papers remains future work.

## Nonclaims

- `not_final_BGS_truth`
- `not_exact_full_paper_replication`
- `not_final_full_BGS_surface_authority`
- `not_exact_same_object_appendix_I_L_replication`
- `not_exact_official_mask_OBC_structural_validation`
- `not_publication_grade_posterior_convergence`
- `not_clean_full_amplitude_known_DGP_synthetic_recovery`
- `not_upstream_pydsge_repair`
- `not_function_level_pydsge_Dynare_likelihood_equality`
- `not_committee_acceptance`
- `not_product_ready_audit_replicate_automation`
- `not_universal_paper_replication_capability`
