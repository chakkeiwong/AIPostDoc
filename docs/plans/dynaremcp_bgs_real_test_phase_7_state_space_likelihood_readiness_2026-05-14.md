# BGS Real Test Phase 7 Subplan: State-Space And Likelihood/Filter Readiness

Date: 2026-05-14
Master program: `docs/plans/dynaremcp_bgs_three_mcp_real_test_master_program_2026-05-14.md`
Primary tool: DynareMCP
Status: governed planning artifact; no execution yet

## Goal

Determine whether the reconstructed model world and tested data contract are ready for
fixed-parameter state-space likelihood/filter validation.

## Governance

Allowed:

- generate state-space skeletons from Dynare artifacts,
- run controlled fixed-parameter filter diagnostics,
- use static LGSSM validation where model structure permits.

Requires human review before production use:

- choosing a fixed parameter vector,
- using pydsge as an optional reference backend,
- accepting synthetic or reduced data for readiness diagnostics.

Does not require prior human approval:

- creating explicit parameter-vector assumption nodes for exploratory diagnostics;
- creating synthetic/reduced-data assumption nodes for readiness analysis;
- documenting why a reference backend is unavailable or not trusted;
- running static shape/order/readiness checks that do not claim production likelihood validity.

Forbidden:

- claiming posterior/HMC readiness,
- using unapproved data transformations,
- making pydsge runtime a release prerequisite,
- treating finite likelihood as full model correctness.
- using likelihood/filter output to paper over unresolved derivation or measurement worlds.

## Inputs

- Phase 5 Dynare artifacts.
- Phase 6 production-approved, exploratory-partial, or blocked data contract.
- Issue ledger.

## Execution Instructions

1. If decision-rule artifacts exist, run `generate_state_space_skeleton`.
2. If a production-approved data contract exists, run fixed-parameter likelihood/filter validation.
3. If only an exploratory-partial contract exists, create explicit assumption nodes and run only
   scoped readiness checks that do not claim production likelihood validity.
4. If the full model is blocked, create a readiness report explaining which layer blocks:
   - model equations,
   - solution artifacts,
   - data contract,
   - parameter vector,
   - reference backend.
5. Record `ready_for_tfp_scaffold`, `ready_with_caveats`, `exploratory_readiness_only`, or
   `blocked`.

## Checks

- State-space payload preserves ordering evidence.
- Data contract status is explicit before observations are used.
- Reference likelihood validation records backend status.
- Posterior/HMC remains out of scope.
- Parameter/data assumptions are represented as assumption nodes when not production-approved.

## Outputs

- `03_dynaremcp/state_space_skeleton.json`
- `03_dynaremcp/reference_likelihood_validation.json`
- `06_tfp_contract/tfp_port_contract.md`
- `06_tfp_contract/blocked_items.json`

## Success Criteria

- TFP readiness decision is evidence-backed.
- Blocking layer is explicit if validation cannot run.
- No finite diagnostic is overclaimed.
- Likelihood diagnostics are treated as tests of a reconstructed world, not proof that paper/code is
  correct.

## Veto Conditions

- Do not stop merely because data semantics or parameter vectors need later human review; create
  explicit assumption nodes and restrict the result to exploratory readiness.
- Do not stop merely because OBC/runtime fixture planning, filter-readiness contract checks, and
  tool-design harvesting are all plausible next steps. If they are safe and non-mutually-exclusive,
  queue them, run the allowed items, and record which diagnostics remain blocked.
- Stop if production likelihood/filter validation would require unapproved data semantics,
  arbitrary untraceable parameters, unsupported package installation, or overclaiming.
- Stop if reference backend requires unsupported package installation.

## Handoff To Phase 8

Proceed only if at least a scoped model subset is ready for TFP scaffold planning.
