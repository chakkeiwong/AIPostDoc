# Documented Candidate Model: DCM-DYN-ITER07B-DIAGNOSTIC-SOURCE-PARITY

Date: 2026-05-19
Operation id: `OP-003`
Source node: `CH-DYN-STEADY-VECTOR-CANDIDATE-02`
Target chapter: Dynare diagnostic portfolio
Review target: `documented_candidate_model`
Status: `documented_candidate_model_pending_claude_review`

## Scope

This candidate documents `bgs-branch-iter07-b` as a diagnostic source/YAML-parity branch with 75
equations and 75 variables. It is meant to preserve a coherent hypothesis world for future tests,
not to certify correctness or implementation readiness.

## Equation Inventory

Inventory path:
`docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter07-b/diagnostic_candidate_mod.mod`.

Branch report path:
`docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter07-b/branch_report.md`.

## Assumptions, Timing, Units, Normalizations, Conventions, Closures

- Uses YAML-normalized household MRS with `h/gamma`, not rendered-paper `h*gamma`.
- Uses diagnostic boundary drivers for unresolved utilization/labor objects.
- Treats zero residual smoke as diagnostic only.
- Treats timing inspection as heuristic static evidence only.
- Does not include trusted OBC runtime semantics or production data/likelihood state-space objects.
- Does not assert source-calibrated steady values.

## Contradiction Audit

No internal contradiction is known inside the declared diagnostic world. The apparent conflicts are
between this world and stronger worlds:

- source-calibrated steady-vector world is blocked;
- OBC/QE runtime world is blocked;
- production likelihood world is blocked;
- final corrected BGS world is blocked.

## Source/Witness Map

| Component | Witness |
| --- | --- |
| branch report | `05_candidate_mods/branches/bgs-branch-iter07-b/branch_report.md` |
| equation inventory | `05_candidate_mods/branches/bgs-branch-iter07-b/diagnostic_candidate_mod.mod` |
| timing inspection | `05_candidate_mods/branches/bgs-branch-iter07-b/inspect_timing.json` |
| no-mod boundary | `deep_research_ops_stopguard150_2026_05_19/nodes/DYN_DEEP_22_no_mod_certificate_v3_final_pre_synthesis.md` |
| badge boundary | `deep_research_ops_stopguard150_2026_05_19/nodes/DYN_DEEP_21_dynare_badge_boundary_v2_after_qe_trace.md` |

## Competing And Rejected Worlds

| World | Disposition |
| --- | --- |
| diagnostic source/YAML-parity branch | documented candidate model |
| source-calibrated steady-vector branch | child node, not admitted |
| implementation-ready `.mod` | rejected current evidence |
| OBC runtime/nonzero-QE feedback branch | rejected current branch; child branch needed |
| likelihood-ready state-space branch | rejected current evidence |

## `.mod` Disposition

Existing diagnostic `.mod` candidate: present.

Path:
`docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter07-b/diagnostic_candidate_mod.mod`.

Promotion badges:

| Badge | Status | Claim limit |
| --- | --- | --- |
| parse | pass diagnostic | no runtime claim |
| count | pass diagnostic 75/75 | no source-calibrated claim |
| timing | pass heuristic | no solve/determinacy claim |
| residual | pass zero-placeholder smoke with unsupported rows | no steady-state claim |
| steady_state | blocked | source-calibrated vector absent |
| determinacy | not attempted | forbidden by scope |
| OBC_runtime | blocked | regime objects absent |
| data_contract | partial diagnostic only | solved state/order absent |
| likelihood_readiness | fail/blocked | no production state-space contract |

## Next-Test Ladder

1. Emit source-value trace for gate-critical objects.
2. Emit source-calibrated steady-vector candidate or a stronger no-vector certificate.
3. Decide baseline exogenous-QE versus nonzero-QE feedback branch explicitly.
4. Add OBC regime metadata only after typed inspector requirements are met.
5. Connect to solved-state/observation contract before any likelihood claim.

## Falsification Or Pruning Rule

Prune this candidate as a documentable diagnostic world only if a later source trace shows the
equation inventory hides an undeclared closure, a sign/timing contradiction internal to the branch,
or an inconsistent variable role that cannot be repaired without changing the declared scope.

## Forbidden Claims

No corrected BGS model, implementation-ready `.mod`, source-calibrated steady state, OBC runtime,
determinacy, likelihood readiness, TFP readiness, or final paper-error claim.
