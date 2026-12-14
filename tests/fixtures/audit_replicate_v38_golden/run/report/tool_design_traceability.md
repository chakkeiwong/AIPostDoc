# Tool-Design Requirement Traceability Matrix

Status: LOCAL DESIGN TRACEABILITY ONLY. This is not product readiness, not a fresh pilot, and not final scientific truth.

Source design artifact: `docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v15.tex`

## Summary

- Requirement count: 15
- Tool-design chapter count: 6
- implemented_local_surface: 12
- partial_local_surface: 1
- blocked_pending_authorization: 1
- planned_future_surface: 1

## Requirements

### TD01: chapter_08_intake_scope_and_corpus_tool_design

Requirement: The controller must create a durable run directory that preserves scope, state, evidence contract, phase ledger, report, and review surfaces.

Implementation status: `implemented_local_surface`

Implementation surfaces:
- `initialize_bgs_backtest_run`
- `RUN_DIRECTORIES`
- `REQUIRED_TOP_LEVEL_FILES`

CLI surfaces:
- `dynaremcp audit-replicate init`
- `dynaremcp audit-replicate validate`

Validator/test surfaces:
- `tests/test_audit_replicate_cli.py::test_audit_replicate_init_creates_valid_bgs_backtest_run`

Evidence boundary: Implemented for the BGS replay/backtest surface only.

Next action: Generalize paper ids and corpus intake after protected public-retrieval authorization.

### TD02: chapter_08_intake_scope_and_corpus_tool_design

Requirement: The controller must keep source witnesses with roles and limits instead of treating a folder as a corpus or an official source as an oracle.

Implementation status: `implemented_local_surface`

Implementation surfaces:
- `source_witnesses.jsonl`
- `source_corpus/corpus_manifest.json`
- `_source_witness_records`
- `_source_corpus_manifest_payload`
- `_validate_seed_artifacts`
- `_validate_source_corpus_manifest`

CLI surfaces:
- `dynaremcp audit-replicate init`
- `dynaremcp audit-replicate source-corpus-manifest`
- `dynaremcp audit-replicate validate`

Validator/test surfaces:
- `tests/test_audit_replicate_cli.py::test_audit_replicate_init_blocks_when_seed_artifacts_are_missing`
- `tests/test_audit_replicate_cli.py::test_audit_replicate_source_corpus_manifest_writes_scaffold`
- `tests/test_audit_replicate_cli.py::test_audit_replicate_validate_blocks_malformed_source_corpus_manifest`

Evidence boundary: Current witness ledger and corpus manifest are local scaffolds; they do not fetch or hash a fresh public corpus.

Next action: Add fresh corpus capture and access-hash rows when public retrieval is authorized.

### TD03: chapter_09_foundation_and_derivation_tool_design

Requirement: The controller must require a foundation and derivation gate before broad debugging or artifact synthesis.

Implementation status: `implemented_local_surface`

Implementation surfaces:
- `foundation_contract.json`
- `foundation/source_equation_sequence.json`
- `foundation/derivation_obligation_ledger.json`
- `phase_templates.json`
- `foundation/`
- `write_foundation_contract`
- `write_foundation_workbench`
- `_validate_foundation_contract`
- `_validate_foundation_workbench`
- `_phase_required_artifacts`

CLI surfaces:
- `dynaremcp audit-replicate foundation-contract`
- `dynaremcp audit-replicate foundation-workbench`
- `dynaremcp audit-replicate phase-templates`

Validator/test surfaces:
- `tests/test_audit_replicate_cli.py::test_audit_replicate_init_creates_valid_bgs_backtest_run`
- `tests/test_audit_replicate_cli.py::test_audit_replicate_validate_blocks_malformed_foundation_contract`
- `tests/test_audit_replicate_cli.py::test_audit_replicate_validate_blocks_malformed_foundation_workbench`
- `tests/test_audit_replicate_cli.py::test_audit_replicate_validate_blocks_when_phase_template_loses_evidence_contract`

Evidence boundary: Implemented as a local contract, scaffold writer, and validator that forbids broad debugging, synthetic foundations, artifact synthesis, and truth/product claims before a source-led foundation gate.

Next action: Implement actual source-led foundation artifact generation after a fresh pilot target is authorized.

### TD04: chapter_09_foundation_and_derivation_tool_design

Requirement: The controller must map equations, notation, assumptions, and code blocks to evidence rather than treating derivation prose as enough.

Implementation status: `partial_local_surface`

Implementation surfaces:
- `foundation/source_equation_sequence.json`
- `foundation/source_grounded_notation_map.json`
- `foundation/derivation_obligation_ledger.json`
- `inventories/assumption_inventory.json`
- `code/code_or_no_run_alignment.json`
- `phase_templates.json`
- `bgs_replay_adapter_manifest.json`

CLI surfaces:
- `dynaremcp audit-replicate foundation-workbench`
- `dynaremcp audit-replicate replay-map`
- `dynaremcp audit-replicate validate`

Validator/test surfaces:
- `tests/test_audit_replicate_cli.py::test_audit_replicate_foundation_workbench_writes_scaffold_files`
- `tests/test_audit_replicate_cli.py::test_audit_replicate_validate_blocks_malformed_foundation_contract`
- `tests/test_audit_replicate_cli.py::test_audit_replicate_validate_blocks_malformed_foundation_workbench`
- `tests/test_audit_replicate_cli.py::test_audit_replicate_validate_blocks_when_replay_map_phase_is_missing`

Evidence boundary: D447 inventory evidence is referenced and scaffold slots exist, but automatic equation/notation extraction is outside this local surface.

Next action: Connect MathDevMCP or local extraction tools to inventory gates in a bounded pilot.

### TD05: chapter_10_candidate_tree_and_repair_loop_tool_design

Requirement: The controller must preserve ambiguity as ranked hypothesis nodes with source support, diagnostics, and falsifiers.

Implementation status: `implemented_local_surface`

Implementation surfaces:
- `candidate_tree/candidate_family_registry.json`
- `hypothesis_nodes.jsonl`
- `write_candidate_family_registry`
- `write_hypothesis_node`
- `_validate_candidate_family_registry`
- `_validate_hypothesis_nodes`
- `object_surfaces.jsonl`
- `best_reconstruction_verdicts.jsonl`

CLI surfaces:
- `dynaremcp audit-replicate candidate-family-registry`
- `dynaremcp audit-replicate hypothesis-node`
- `dynaremcp audit-replicate validate`

Validator/test surfaces:
- `tests/test_audit_replicate_cli.py::test_audit_replicate_init_creates_valid_bgs_backtest_run`
- `tests/test_audit_replicate_cli.py::test_audit_replicate_candidate_family_registry_writes_scaffold`
- `tests/test_audit_replicate_cli.py::test_audit_replicate_validate_blocks_malformed_candidate_family_registry`
- `tests/test_audit_replicate_cli.py::test_audit_replicate_validate_blocks_malformed_hypothesis_node`

Evidence boundary: Static BGS replay nodes, local node-card authoring, and a candidate-family registry scaffold exist; the controller does not yet discover or rank fresh candidate nodes algorithmically from paper/code evidence.

Next action: Connect node authoring to fresh source/code inspection in an authorized pilot.

### TD06: chapter_10_candidate_tree_and_repair_loop_tool_design

Requirement: The repair loop must continue on fixable blockers, rerun focused checks, and stop only at true blockers or protected boundaries.

Implementation status: `implemented_local_surface`

Implementation surfaces:
- `repair_loop_policy.json`
- `_validate_repair_loop_policy`

CLI surfaces:
- `dynaremcp audit-replicate phase-templates`
- `dynaremcp audit-replicate validate`

Validator/test surfaces:
- `tests/test_audit_replicate_cli.py::test_audit_replicate_validate_blocks_unsafe_repair_loop_policy`

Evidence boundary: Implemented as a local policy and validator; not yet a long-running supervisor runtime.

Next action: Use the policy as the gate contract for future supervised worker execution.

### TD07: chapter_10_candidate_tree_and_repair_loop_tool_design

Requirement: The state machine must reject invalid stops when a local artifact finishes but the research endpoint remains open.

Implementation status: `implemented_local_surface`

Implementation surfaces:
- `controller_state_machine.json`
- `stop_checks.jsonl`
- `check_audit_replicate_stop`
- `_validate_stop_checks`

CLI surfaces:
- `dynaremcp audit-replicate state-machine`
- `dynaremcp audit-replicate stop-check`

Validator/test surfaces:
- `tests/test_audit_replicate_cli.py::test_audit_replicate_init_creates_valid_bgs_backtest_run`
- `tests/test_audit_replicate_cli.py::test_audit_replicate_stop_check_rejects_invalid_artifact_stop`
- `tests/test_audit_replicate_cli.py::test_audit_replicate_stop_check_accepts_budget_frontier_with_state_preserved`

Evidence boundary: Implemented as a local command and ledger validator; not yet a long-running supervisor runtime.

Next action: Wire the same stop-check into a real supervised execution wrapper.

### TD08: chapter_11_runtime_validation_and_no_run_tool_design

Requirement: Runtime status must be split into parse, setup, likelihood, posterior mechanics, parity, and scientific interpretation rungs.

Implementation status: `implemented_local_surface`

Implementation surfaces:
- `runtime_rungs.jsonl`
- `validation_rungs.jsonl`
- `write_runtime_rung`
- `_validate_runtime_rungs`

CLI surfaces:
- `dynaremcp audit-replicate validate`
- `dynaremcp audit-replicate runtime-rung`

Validator/test surfaces:
- `tests/test_audit_replicate_cli.py::test_audit_replicate_init_creates_valid_bgs_backtest_run`
- `tests/test_audit_replicate_cli.py::test_audit_replicate_runtime_rung_appends_diagnostic_only_record`
- `tests/test_audit_replicate_cli.py::test_audit_replicate_validate_blocks_malformed_runtime_rung`

Evidence boundary: Implemented as local rung evidence authoring and validation; no pydsge or Dynare runtime is launched here.

Next action: Connect authorized runtime commands to this rung surface in a bounded pilot.

### TD09: chapter_11_runtime_validation_and_no_run_tool_design

Requirement: Cross-implementation claims must be tied to a declared same-object bridge before residuals or likelihoods are interpreted.

Implementation status: `implemented_local_surface`

Implementation surfaces:
- `object_surfaces.jsonl`
- `same_object_bridges.jsonl`
- `write_same_object_bridge`
- `_validate_same_object_bridges`

CLI surfaces:
- `dynaremcp audit-replicate replay-map`
- `dynaremcp audit-replicate same-object-bridge`
- `dynaremcp audit-replicate validate`

Validator/test surfaces:
- `tests/test_audit_replicate_cli.py::test_audit_replicate_init_creates_valid_bgs_backtest_run`
- `tests/test_audit_replicate_cli.py::test_audit_replicate_same_object_bridge_appends_scoped_record`
- `tests/test_audit_replicate_cli.py::test_audit_replicate_validate_blocks_malformed_same_object_bridge`

Evidence boundary: Implemented as local same-object bridge authoring and validation; no new bridge diagnostics are computed here.

Next action: Connect declared bridges to DynareMCP comparison tools in a bounded authorized pilot.

### TD10: chapter_11_runtime_validation_and_no_run_tool_design

Requirement: A no-run certificate must be a real close route when evidence, authorization, code, data, or runtime routes are missing.

Implementation status: `implemented_local_surface`

Implementation surfaces:
- `candidate_no_run_certificates.jsonl`
- `_validate_no_run_certificate_row`

CLI surfaces:
- `dynaremcp audit-replicate no-run-certificate`

Validator/test surfaces:
- `tests/test_audit_replicate_cli.py::test_audit_replicate_no_run_certificate_blocks_unknown_action`
- `tests/test_audit_replicate_cli.py::test_audit_replicate_validate_blocks_malformed_no_run_certificate`

Evidence boundary: Implemented for local no-run candidate certificates.

Next action: Use certificates during fresh screening when public retrieval/runtime is not authorized.

### TD11: chapter_12_final_report_and_reviewer_tool_design

Requirement: The report generator must enforce human-readable chapters, anti-padding rules, and final verdict boundaries.

Implementation status: `implemented_local_surface`

Implementation surfaces:
- `human_report_blueprint.json`
- `human_report_readiness.json`
- `report/human_report_draft_scaffold.md`

CLI surfaces:
- `dynaremcp audit-replicate report-blueprint`
- `dynaremcp audit-replicate report-readiness`
- `dynaremcp audit-replicate report-draft-scaffold`

Validator/test surfaces:
- `tests/test_audit_replicate_cli.py::test_audit_replicate_validate_blocks_weak_report_blueprint`
- `tests/test_audit_replicate_cli.py::test_audit_replicate_validate_blocks_report_readiness_overclaim`
- `tests/test_audit_replicate_cli.py::test_audit_replicate_validate_blocks_report_draft_scaffold_overclaim`

Evidence boundary: Implemented as report contract/readiness/scaffold surfaces, not final prose generation.

Next action: Build real reader-facing report generation only after fresh target evidence exists.

### TD12: chapter_12_final_report_and_reviewer_tool_design

Requirement: The controller must preserve positive scientific verdicts with explicit nonclaims instead of replacing interpretation with administrative caution.

Implementation status: `implemented_local_surface`

Implementation surfaces:
- `best_reconstruction_verdicts.jsonl`
- `blocker_certificates.jsonl`
- `report_gate.json`

CLI surfaces:
- `dynaremcp audit-replicate validate`

Validator/test surfaces:
- `tests/test_audit_replicate_cli.py::test_audit_replicate_validate_blocks_when_required_nonclaim_is_removed`

Evidence boundary: Implemented for BGS replay verdict and nonclaim preservation.

Next action: Generalize verdict authoring for fresh pilots.

### TD13: chapter_13_roadmap_from_bgs_to_one_command_tool

Requirement: Protected actions must be blocked unless explicit authorization names scope, provenance, budget, and nonclaims.

Implementation status: `implemented_local_surface`

Implementation surfaces:
- `protected_actions.json`
- `authorization_records.jsonl`
- `_validate_protected_actions`

CLI surfaces:
- `dynaremcp audit-replicate protected-actions`
- `dynaremcp audit-replicate check-action`

Validator/test surfaces:
- `tests/test_audit_replicate_cli.py::test_audit_replicate_validate_blocks_protected_action_allowed_by_default`

Evidence boundary: Implemented for local authorization checks.

Next action: Keep using protected-action records before fresh retrieval, runtime, source edits, or publication.

### TD14: chapter_13_roadmap_from_bgs_to_one_command_tool

Requirement: A fresh-paper pilot must pass screening criteria or close with a no-run certificate before launch.

Implementation status: `blocked_pending_authorization`

Implementation surfaces:
- `pilot_screening_package.json`
- `candidate_no_run_certificates.jsonl`

CLI surfaces:
- `dynaremcp audit-replicate pilot-screening`
- `dynaremcp audit-replicate no-run-certificate`

Validator/test surfaces:
- `tests/test_audit_replicate_cli.py::test_audit_replicate_validate_blocks_incomplete_pilot_screening`

Evidence boundary: The screening package exists, but public retrieval and runtime are not authorized in this local phase.

Next action: Request explicit bounded fresh-pilot authorization before launch.

### TD15: chapter_13_roadmap_from_bgs_to_one_command_tool

Requirement: The one-command tool ultimately needs generic paper ids, public corpus capture, executable diagnostics, report assembly, and product-readiness review.

Implementation status: `planned_future_surface`

Implementation surfaces:
- `milestones.json`
- `mission_control.md`
- `state.json`

CLI surfaces:
- `python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py`

Validator/test surfaces:
- `tests/test_audit_replicate_cli.py`

Evidence boundary: The local BGS replay skeleton is not a generic product.

Next action: Use a bounded fresh small-paper pilot and then a product-readiness review.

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
- `not_product_readiness`
- `not_fresh_pilot_launched`
- `not_final_report_generated`
