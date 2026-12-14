# Branch-Stress Verdict

Date: 2026-06-13

## Verdict

```text
BGS_BRANCH_STRESS_RESIDUAL_SENSITIVITY_PORTFOLIO_CLASSIFIED_WITH_LIMITS
```

## What Passed

| check | result |
| --- | --- |
| isolated comparator files generated | `PASS`: 20 files = 4 authorable branch vectors times 5 probes |
| parser/preprocessor | `PASS`: all 20 Dynare preprocessor runs exited 0 |
| residual-only runtime | `PASS_WITH_ENVIRONMENT_WARNINGS`: all 20 Octave/Dynare `resid(1);` runs exited 0 |
| zero-init parity | `PASS`: `BASE-A`, `L64-B`, `L68-B`, and `EQ8-B` all print zero residuals at the all-zero initval baseline |
| L64 branch sensitivity | `PASS`: under the `l64` probe, NRP-015 flips sign between `BASE-A` and `L64-B` |
| L68 branch sensitivity | `PASS`: under the `l68` probe, NRP-017 is zero for `BASE-A` and nonzero for `L68-B` |
| EQ8 branch sensitivity | `PASS`: under the `eq8` probe, NRP-009 sticky/flex residual magnitudes differ between `BASE-A` and `EQ8-B` |
| L64C handling | `PASS_WITH_BLOCKER`: closed as source-blocked rather than fake-authored |
| hard stops | `PASS`: no `steady`, `check`, solver, simulation, estimation, likelihood/posterior, MCMC/HMC, empirical code, YAML edit, or undocumented branch edit was run |

## Main Signatures

| branch family | diagnostic signature | interpretation |
| --- | --- | --- |
| L64 | `BASE-A` NRP-015 residual `+0.014488` vs `L64-B` NRP-015 residual `-0.014488` under the `l64` probe | sign branch is mechanically distinguishable in the targeted banker-SDF row |
| L68 | `BASE-A` NRP-017 residual `0` vs `L68-B` NRP-017 residual `-0.0006922` under the `l68` probe | total-asset entrant row is mechanically distinguishable from bank-held entrant row |
| EQ8 | `BASE-A` NRP-009 residuals `-0.0035012` vs `EQ8-B` NRP-009 residuals `-0.0017546` under the `eq8` probe | capital-law shock coefficient branch is mechanically distinguishable in sticky and flex rows |
| Guard rows | guard probe produces QE/CBL residuals, with max absolute guard-family residual `0.1001` | guard rows are sensitive to artificial QE/CBL perturbations; this does not solve CBL units, QE measurement, or OBC/ZLB method semantics |

## Interpretation

This is stronger than the all-zero residual entry gate because the retained branches were actually
placed into isolated Dynare files and probed away from the homogeneous zero baseline. The result
confirms the branch portfolio is mechanically live: L64, L68, and EQ8 alternatives can be carried
as executable residual-only comparators without syntax or residual-entry blockage.

This is still much weaker than model validity. The probes are artificial static residual probes,
not steady states, not simulations, not determinacy checks, not data moments, and not empirical
replication evidence.

## Recommended Next Frontier

```text
BGS_BRANCH_STRESS_INTERPRETATION_AND_NEXT_RUNTIME_GATE_SELECTION
```

The next package should decide, from the now-classified branch signatures, whether to:

```text
1. keep BASE-A as the planning-leading branch and prepare a strictly limited Dynare `check` gate;
2. repair/expand branch probes before any `check`;
3. run a source-led derivation adjudication for L64/L68/EQ8 before more runtime;
4. build a parameterized branch-family package rather than one-off comparator files.
```

The default recommendation is not to jump directly to a broad solver/debugging campaign. A narrow
`check` gate may be reasonable only if it carries the branch portfolio, L64C blocker, CBL/OBC/QE
guards, and non-claims forward.

## Non-Claims

```text
NO_BRANCH_TRUTH_CERTIFIED
NO_BGS_CORRECTNESS_CLAIM
NO_SINGLETON_OR_CORRECTED_MODEL_CLAIM
NO_STEADY_RUN
NO_CHECK_RUN
NO_SOLVER_RUN
NO_SIMULATION_RUN
NO_EMPIRICAL_REPLICATION_CLAIM
NO_EXECUTABLE_READINESS_CLAIM
NO_RUNTIME_READINESS_CLAIM
NO_THESIS_PROGRESS_CLAIM
```
