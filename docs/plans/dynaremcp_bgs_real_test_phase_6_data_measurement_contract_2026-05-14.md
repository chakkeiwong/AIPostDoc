# BGS Real Test Phase 6 Subplan: Data And Measurement Contract

Date: 2026-05-14
Master program: `docs/plans/dynaremcp_bgs_three_mcp_real_test_master_program_2026-05-14.md`
Primary tool: DynareMCP
Status: governed planning artifact; no execution yet

## Goal

Build an explicit data and measurement contract as part of forensic reconstruction before any
likelihood/filter or TFP-port claim. Treat paper measurement equations, code transforms, and data
scripts as fallible witnesses.

## Governance

Allowed:

- inspect data semantics from paper, scripts, and local pilot files,
- draft and validate data contracts,
- preview transforms without writing transformed data.

Requires human review before production use:

- observable order,
- units/scaling,
- sample window,
- missing-data policy,
- ELB/ZLB transformations,
- measurement-noise conventions,
- using author script transformations as intended economics.
- accepting author script transformations as correct without testing against paper, data source
  definitions, and related-literature measurement conventions.

Does not require prior human approval:

- collecting bounded public source/data-documentation evidence with citations;
- creating exploratory data-contract assumption nodes for observable order, units, sample windows,
  scaling, missingness, ELB/ZLB transformations, and measurement-noise conventions;
- previewing formula-level implications without materializing transformed production data.

Forbidden:

- silently applying transforms,
- dropping/imputing missing data without approved policy,
- treating script preprocessing as correct without review.
- treating missing sample/source/missingness semantics as harmless.

## Inputs

- Phase 5 Dynare prototype or blocked model observable list.
- Phase 2 source/data triage, if available.
- Phase 4 measurement/data note.

## Execution Instructions

1. Inventory observables and data transformations from paper/code/literature witnesses.
2. Form measurement worlds:
   - literal Appendix A world,
   - YAML/code-transform world,
   - standard macro-data convention world,
   - missing/buggy documentation world.
3. Run DynareMCP:
   - `inspect_observation_mapping`,
   - `draft_data_contract`,
   - `validate_data_contract`,
   - `preview_data_contract_transforms`.
4. Create test records for each assumption.
5. For hidden or ambiguous data assumptions, create explicit assumption nodes and score competing
   data-contract worlds rather than stopping.
6. If public documentation evidence is missing, collect bounded public evidence with citations and
   update the external evidence ledger.
7. If row-level data inspection, documentation lookup, transform-preview drafting, and tool-design
   harvesting are all safe but incomplete, queue all of them in dependency order. Do not ask the
   user to choose among compatible exploratory actions.
8. Update data appendix in the model note.
9. Mark contract as production-approved, exploratory-partial, blocked, or unresolved-crossworld.

## Checks

- Contract separates facts from assumptions.
- Preview output shows row counts and transform effects.
- Missing-data policy is explicit.
- No materialized transformed dataset is written unless separately approved.

## Outputs

- `03_dynaremcp/data_contract_draft.json`
- `03_dynaremcp/data_contract_approved_or_blocked.json`
- `03_dynaremcp/transform_preview.json`
- `04_model_note/data_measurement_appendix.tex`
- `07_process_logs/data_contract_decisions.md`

## Success Criteria

- Data semantics are production-approved, exploratory-partial, or explicitly blocked with evidence.
- Likelihood/filter readiness has a contract input.
- Ambiguous transformations are recorded as assumption nodes or blockers.

## Veto Conditions

- Do not stop merely because observable mapping, transforms, or missingness need later human review;
  make the alternatives explicit assumption nodes and continue with exploratory contract analysis.
- Do not stop merely because several safe data-contract next actions remain. Convert them into a
  bounded queue and execute the allowed queue items before marking the phase blocked.
- Stop if data semantics would require private data, large downloads, untraceable transformations,
  or production likelihood/filter claims.
- Stop if data files are unavailable and no synthetic/controlled substitute can be documented for
  exploratory diagnostics.

## Handoff To Phase 7

Proceed only with a production-approved contract for production validation, or an explicitly scoped
exploratory-partial contract for readiness analysis.
