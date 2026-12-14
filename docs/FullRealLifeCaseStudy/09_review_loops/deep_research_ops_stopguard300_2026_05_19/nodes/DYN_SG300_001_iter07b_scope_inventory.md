# DYN-SG300-001: Iter07-b Diagnostic Scope And Equation Inventory

Date: 2026-05-19
Operation id: `OP-001`
Selected node: `CH-DYN-STEADY-VECTOR-CANDIDATE-02`
Primary node: `DYN-SG300-ITER07B`
Target chapter: Dynare diagnostic portfolio
Review target: `documented_candidate_model`

## Research Question

Is `bgs-branch-iter07-b` sufficiently explicit to be documented as a branch-local candidate model,
even though it is not implementation-ready and lacks a source-calibrated steady vector?

## Evidence Read

- Branch report:
  `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter07-b/branch_report.md`.
- Diagnostic `.mod`:
  `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter07-b/diagnostic_candidate_mod.mod`.
- Timing inspection:
  `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter07-b/inspect_timing.json`.
- Stopguard150 no-mod certificate:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard150_2026_05_19/nodes/DYN_DEEP_22_no_mod_certificate_v3_final_pre_synthesis.md`.

## Scope Inventory

`bgs-branch-iter07-b` is a broad diagnostic YAML-parity branch with 75 equations and 75 variables.
Its branch report says source parse, equation/variable count, and static timing inspection pass
diagnostically; residual smoke at zero placeholders is explicitly not a steady-state proof.

The `.mod` file includes:

- Ricardian/H2M household consumption and wage equations;
- actual-side real block C.58-C.68-style equations;
- flexible-side analogues;
- banking, market-clearing, QE, fiscal, growth, return-spread, leverage, and shock definitions;
- explicit diagnostic boundary drivers for unresolved real-side/labor objects.

## Documentation Implication

The branch is documentable as a diagnostic source/YAML-parity world because its scope and equation
inventory are explicit. It is not documentable as a corrected model, solved model, OBC runtime
model, likelihood-ready model, or source-calibrated steady-state model.

## Claim Delta

`bgs-branch-iter07-b` moves from "diagnostic branch in portfolio" to
`candidate_for_documented_candidate_model_review`, with implementation promotion still blocked.
