# BGS Real Test Phase 8 Subplan: TFP Porting Plan And Skeleton

Date: 2026-05-14
Master program: `docs/plans/dynaremcp_bgs_three_mcp_real_test_master_program_2026-05-14.md`
Primary tool: DynareMCP
Status: governed planning artifact; no execution yet

## Goal

Create a test-first Python/TFP porting plan for the verified reconstructed model world,
deliberately reduced world, or explicitly labeled diagnostic/review-debt branch. Generated code is
allowed only when the evidence supports it; otherwise Phase 8 should produce a porting contract,
blocked items, and tests needed before code generation.

## Governance

Allowed:

- draft Python/TFP scaffold files under the pilot workspace,
- create parity test plans,
- mark posterior/HMC pieces as placeholders.

Requires later human review before production or representative-model claims:

- committing scaffold code to any repo,
- selecting parameter transforms and priors not already reviewed.

Does not require prior human approval:

- drafting a TFP porting contract for a partial or diagnostic branch;
- creating review-debt assumption nodes for parameter transforms, priors, state ordering, and
  measurement choices;
- writing pseudocode/test-plan skeletons that are clearly marked non-executable or exploratory;
- recording what evidence would be needed before scaffold generation.

Forbidden:

- claiming production estimator readiness,
- writing over existing user code,
- starting posterior/HMC tuning before fixed-parameter parity criteria are defined.
- porting paper/code witnesses directly without a surviving reconstruction ledger.

## Inputs

- Phase 7 TFP port contract.
- Dynare prototype and model IR.
- Data contract and state-space readiness output.

## Execution Instructions

1. Read the TFP port contract.
2. If the branch is verified enough for code generation, run DynareMCP scaffold tools into
   `06_tfp_contract/scaffold/`. If not, write a blocked or exploratory scaffold decision and do not
   generate code.
3. Create `tfp_module_plan.md` with:
   - residual functions,
   - parameter transforms,
   - steady-state/calibration functions,
   - transition and measurement functions,
   - likelihood/filter wrappers,
   - blocked posterior/HMC placeholders.
4. Create `tfp_test_plan.md`.
5. Link every generated component to a model block and issue IDs.

## Checks

- Scaffold files include provenance.
- Unsupported blocks are not generated as if complete.
- Tests are defined before posterior/HMC work.

## Outputs

- `06_tfp_contract/tfp_module_plan.md`
- `06_tfp_contract/generated_scaffold_manifest.json`
- `06_tfp_contract/tfp_test_plan.md`
- optional `06_tfp_contract/scaffold/`

## Success Criteria

- TFP port has a bounded, test-first roadmap.
- Generated scaffold, if any, is reviewable and scoped.
- Unsupported posterior/HMC claims remain blocked.

## Veto Conditions

- Do not stop merely because generated code would outrun verified evidence. Produce a porting
  contract, review-debt ledger, and test plan instead. Stop only if the phase would have to generate
  misleading code or overwrite user-authored files.
- Do not stop merely because several safe porting-plan outputs are possible. Queue compatible
  contract-only actions such as tensor-shape inventory, blocked-scaffold manifest updates,
  parity-test planning, and tool-design harvesting.
- Stop if scaffold would overwrite user-authored files.
- Stop if user expects full posterior readiness from a partial model.

## Handoff To Phase 9

Proceed with the process backlog regardless of whether TFP scaffolding is ready.
