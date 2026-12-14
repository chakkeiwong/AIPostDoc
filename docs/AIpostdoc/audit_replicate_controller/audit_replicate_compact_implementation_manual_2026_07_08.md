# Audit-Replicate Compact Implementation Manual

Date: 2026-07-08

Status:

```text
local_controller_surface_manual_not_product_readiness
```

This manual is the compact developer-facing companion to the V18 BGS process
history. It maps the current local `dynaremcp audit-replicate` command surface
to the files it writes, the validators that guard it, the claim it may support,
and the claim it must not support.

## Nonclaims

```text
not_product_readiness
not_universal_paper_replication
not_final_BGS_truth
not_exact_full_paper_replication
not_public_retrieval_completion
not_runtime_authorization
not_automatic_derivation
not_fresh_pilot_launched
```

The current surface is a local BGS replay/backtest controller substrate. It
does not fetch fresh public sources, run pydsge or Dynare, run MCMC, edit source
YAML/data/model files, derive a new foundation, or produce a final committee
report for a fresh paper.

## Status Vocabulary

```text
implemented_local_surface
partial_local_surface
blocked_pending_authorization
planned_future_surface
```

Current traceability count:

```text
implemented_local_surface = 12
partial_local_surface = 1
blocked_pending_authorization = 1
planned_future_surface = 1
```

## Command Map

| Command | Status | Main artifact(s) | Validator coverage | Allowed claim | Forbidden claim |
| --- | --- | --- | --- | --- | --- |
| `audit-replicate init --paper BGS --out RUN` | implemented_local_surface | Full local run directory, including manifest, state, ledgers, foundation, source, candidate, report, and control files | `validate_audit_replicate_run`; focused init test | A local BGS replay/backtest run directory can be initialized with nonclaims. | Product readiness, fresh-paper audit, final BGS truth. |
| `audit-replicate validate RUN` | implemented_local_surface | Validation JSON payload | All `_validate_*` routines tied to required run files | Current local run directory passes schema and nonclaim checks. | Scientific correctness, exact replication, public retrieval completion. |
| `audit-replicate status RUN` | implemented_local_surface | Gate-transition status payload | Controller-state and gate-transition checks | Current gate and next local frontier are inspectable. | Endpoint completion unless gates prove it. |
| `audit-replicate resume RUN` | implemented_local_surface | Resume-readiness payload | Resume gate checks for known/noncontiguous gates | Run can resume from recorded local frontier. | Safe unsupervised autonomy beyond validated state. |
| `audit-replicate replay-map RUN` | implemented_local_surface | `bgs_replay_adapter_manifest.json` | Replay adapter validator | Existing D447 evidence is mapped into workflow phases as replay evidence. | New BGS replication evidence. |
| `audit-replicate source-corpus-manifest RUN` | implemented_local_surface | `source_corpus/corpus_manifest.json` | Source-corpus manifest validator | Corpus-intake obligations are scaffolded. | Public retrieval, source completeness, source reading. |
| `audit-replicate phase-templates RUN` | implemented_local_surface | `phase_templates.json`, `repair_loop_policy.json` | Phase-template and repair-loop validators | Each workflow phase has entry, evidence, checks, claims, handoff, and repair-loop policy. | Review acceptance as scientific progress. |
| `audit-replicate protected-actions RUN` | implemented_local_surface | `protected_actions.json`, `authorization_records.jsonl` | Protected-action and authorization validators | Safe local actions and protected actions are inspectable. | Runtime/public retrieval/source edits without explicit authorization. |
| `audit-replicate check-action RUN --action ACTION` | implemented_local_surface | Action gate payload | Protected-action policy lookup | A named action is allowed or blocked under current authorization records. | Permission by warning or implication. |
| `audit-replicate state-machine RUN` | implemented_local_surface | `controller_state_machine.json` | State-machine validator | Local controller state and invalid-stop logic are explicit. | Product runtime readiness. |
| `audit-replicate pilot-screening RUN` | implemented_local_surface | `pilot_screening_package.json` | Pilot-screening validator | Fresh-pilot screening criteria exist locally. | Fresh-pilot launch. |
| `audit-replicate no-run-certificate RUN ...` | implemented_local_surface | `candidate_no_run_certificates.jsonl` | No-run certificate validator | A blocked candidate can close with a local no-run certificate and best local reconstruction note. | Claiming the blocked route was run. |
| `audit-replicate foundation-contract RUN` | implemented_local_surface | `foundation_contract.json` | Foundation-contract validator | Foundation-first obligations are a local gate before broad debugging. | Automatic foundation generation or derivation completion. |
| `audit-replicate foundation-workbench RUN` | implemented_local_surface | `foundation/source_equation_sequence.json`, `foundation/source_grounded_notation_map.json`, `foundation/derivation_obligation_ledger.json`, `foundation/project_delta_map.json`, `foundation/reader_comprehension_repair_pass.json`, `inventories/assumption_inventory.json`, `code/code_or_no_run_alignment.json` | Foundation-workbench validators | Foundation-workbench slots exist and are honest empty scaffolds. | Source-derived foundation or automatic derivation. |
| `audit-replicate hypothesis-node RUN ...` | implemented_local_surface | `hypothesis_nodes.jsonl` | Hypothesis-node validator | A local source-backed hypothesis node card can be appended. | Algorithmic discovery or final candidate truth. |
| `audit-replicate candidate-family-registry RUN` | implemented_local_surface | `candidate_tree/candidate_family_registry.json` | Candidate-family registry validator | Candidate families, ranking policy, and falsifier policy are scaffolded. | Final candidate set or exact replication. |
| `audit-replicate runtime-rung RUN ...` | implemented_local_surface | `runtime_rungs.jsonl` | Runtime-rung validator | A local runtime-evidence record can be appended without launching runtime. | Runtime execution or scientific interpretation beyond the rung. |
| `audit-replicate same-object-bridge RUN ...` | implemented_local_surface | `same_object_bridges.jsonl` | Same-object bridge validator | A cross-implementation bridge contract can be recorded before interpreting parity. | Function-level equality or parity without object mapping. |
| `audit-replicate report-blueprint RUN` | implemented_local_surface | `human_report_blueprint.json` | Report-blueprint validator | Reader-facing report architecture and required evidence objects are contracted. | Generated final report. |
| `audit-replicate report-readiness RUN` | implemented_local_surface | `human_report_readiness.json` | Report-readiness validator | Report gaps are visible chapter by chapter. | Reader prose completion. |
| `audit-replicate report-draft-scaffold RUN` | implemented_local_surface | `report/human_report_draft_scaffold.md` | Report-draft scaffold validator | Draft-only report placeholders can be written with nonclaims. | Final report or committee-ready prose. |
| `audit-replicate tool-traceability RUN` | implemented_local_surface | `tool_design_traceability.json`, `report/tool_design_traceability.md` | Tool-traceability validators | V18/V15 tool-design lessons map to implementation status and gaps. | Product readiness. |

## Protected Actions

The current run directory distinguishes safe local actions from protected
actions. Safe local actions include validation, status, resume, local scaffold
writes, local hypothesis-node writes, local runtime-rung records, local bridge
records, and local report-scaffold writes.

Protected actions include:

```text
bounded_public_retrieval
run_pydsge_runtime
run_dynare_runtime
broad_mcmc_or_posterior_sampling
source_yaml_data_model_edit
external_disclosure
publication_or_committee_submission
final_scientific_truth_claim
product_readiness_claim
```

These protected actions require explicit authorization records with scope,
provenance, budget or expiry when relevant, and nonclaim boundaries. Warnings
are not permission.

## Current Gap Map

Implemented local surfaces:

- BGS replay/backtest run directory creation and validation.
- Gate/status/resume state inspection.
- Replay-adapter mapping.
- Phase templates and repair-loop policy.
- Protected-action and authorization records.
- State-machine and invalid-stop schema.
- Pilot-screening and no-run certificate scaffolds.
- Foundation contract and foundation-workbench scaffolds.
- Source-corpus manifest scaffold.
- Hypothesis-node and candidate-family registry scaffolds.
- Runtime-rung and same-object bridge records.
- Report blueprint, readiness, draft scaffold, and traceability surfaces.

Partial local surface:

- Fresh-paper generalization remains partial. The BGS replay surface is rich,
  but a fresh target still needs public source capture, source reading,
  foundation derivation, code/data inspection or no-run certification, and
  bounded diagnostics under explicit authorization.

Blocked pending authorization:

- Fresh small-paper pilot launch is blocked until bounded public retrieval and
  any needed runtime are explicitly authorized.

Planned future surface:

- Product-quality one-command execution across fresh papers, including
  retrieval, source parsing, derivation generation, runtime diagnostics, report
  generation, review gates, and product-readiness evaluation.

## Developer Notes

The safest next local work is not a runtime launch. It is to keep turning the
manual into executable checks: command coverage, artifact coverage,
validator-message clarity, and a fresh-pilot authorization packet that states
exactly what protected actions would be needed.

The next protected work is a bounded fresh small-paper pilot. That should only
begin after explicit authorization for public retrieval and any runtime
diagnostics. The pilot should be small enough to test the controller rather
than repeat the whole BGS ordeal.

## Checks Supporting This Manual

```text
python3 -m py_compile src/dynaremcp/audit_replicate.py src/dynaremcp/cli.py
python3 -m pytest tests/test_audit_replicate_cli.py
python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py
python3 docs/AIpostdoc/validate_mission_control.py
```

Latest Phase 54 checks passed before this manual was closed.
