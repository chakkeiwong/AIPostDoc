# D56D Dynare-Pydsge Matching Diagnostics

Date: 2026-06-20

Work order ID: `BGS-D56D-D57-SUPERVISED-PRIOR-IDENTIFICATION-MATCHING-REPORT`

## Verdict

```text
D56D_MATCHING_HARNESS_PASS_WITH_LIMITS
D56D_POSTERIOR_SURFACE_EQUIVALENCE_BLOCKED
```

D56D improves the D55 non-certificate by building a concrete package-local
matching harness over the live D56-C Dynare estimation bridge and the D54/D55
pydsge artifacts. The harness shows that observable names and data columns are
now matched at the local artifact level, but it does not certify the posterior
or likelihood surfaces as equivalent.

## Matching Summary

| item | result |
| --- | --- |
| declared source artifacts present | `10/10` |
| D56-C Dynare active estimated entries | `52` |
| D56-C mode parameter count | `52` |
| D56-C finite `xparam1` | `52/52` |
| D56-C finite `hh` | `2500/2704` |
| D56-C nonfinite `hh` entries | `204` |
| pydsge YAML observables | `11` |
| Dynare `varobs` entries | `11` |
| matched observable/data columns | `11/11` |
| D56-C data rows | `187` |
| pydsge data rows | `187` |

Primary generated evidence:

```text
run/source_artifact_inventory.tsv
run/parameter_mapping_dynare_pydsge.tsv
run/observable_data_mapping.tsv
run/prior_boundary_issue_ledger.tsv
run/hessian_nonfinite_pairs.tsv
run/d56d_matching_summary.json
run/matching_harness_readout.md
```

## Positive Evidence

The D56D harness now establishes a concrete matching surface for names and
columns:

- the 11 pydsge YAML observables are present as D56-C Dynare `varobs`;
- the D56-C data copy and the pydsge data copy each contain all 11 observable
  columns;
- both local data copies have 187 observations;
- the active Dynare estimated-parameter count matches the D56-C mode-file
  parameter count.

This is better than the earlier D55 state, where D5 had measurement rows only
as comments/source anchors. It is still not a likelihood/posterior equivalence
certificate.

## Blocking Evidence

The D56-C real-mode covariance failure remains material:

| parameter | D56-C mode | support clue | Hessian row/column |
| --- | --- | --- | --- |
| `rho_g` | `0.9978989869` | near upper bound `0.999` | `0/52` finite row and `0/52` finite column |
| `lamb_cbl` | `0.1000000002` | at lower bound `0.1` | `0/52` finite row and `0/52` finite column |

Every nonfinite Hessian entry in the first 204-entry failure pattern involves
either `rho_g` or `lamb_cbl` as row or column.

D56D also discovered a broader bridge-semantics blocker:

```text
D56D-NODE-002_PARAFUNC_DYNARE_BRIDGE_SEMANTICS
```

The pydsge YAML uses `calibration: parafunc:`-style derived quantities. The
D56-C Dynare bridge assigns the analogous derived quantities before estimation.
If Dynare does not recompute those quantities for every estimated parameter
vector, then the D56-C likelihood/mode surface is not the same surface as the
pydsge likelihood/posterior surface, even though observables and data columns
match.

Examples of derived quantities affected by estimated parameters include:

```text
beta, gamma, betabar, PI, R, RB, RK, MPK, K_Y, C_Y, NU_CBL, rho_qe_b1,
rho_qe_k1, rho_qe_b2, rho_qe_k2
```

This is a matching blocker, not a final mathematical proof of non-equivalence.
It is enough to forbid pydsge-Dynare posterior equivalence claims in D57.

## Boundary Repair Diagnostics

Three package-local diagnostic variants were created:

| variant | estimated rows removed | parser | bounded mode diagnostic |
| --- | --- | --- | --- |
| `freeze_rho_g` | `rho_g` | passed | timeout/no mode file; stdout reached final value `1102.964293` |
| `freeze_lamb_cbl` | `lamb_cbl` | passed | not run after two higher-information timeouts; retained as parser-clean variant |
| `freeze_both` | `rho_g`, `lamb_cbl` | passed | timeout/no mode file; stdout reached final value `1115.996803` |

The two executed repair variants are useful but not passing gates. Both produced
optimizer text ending in `Estimation successful` and a finite final objective,
but both were terminated by the timeout before a completed `_mode.mat` appeared.
Both logs contain repeated singular-matrix warnings. Since the evidence gate
requires a completed mode file with finite and usable covariance, these
diagnostics fail the promotion gate.

## Decision

D56D should close as a useful blocked diagnostic, not as a resolved Dynare
posterior bridge. The correct D57 statement is:

```text
The planning-leading pydsge and Dynare artifacts now match at variable,
shock, observable-name, and data-column levels, but the posterior/mode bridge
is blocked. The D56-C real mode has a nonfinite Hessian concentrated on
rho_g and lamb_cbl. Package-local freeze diagnostics did not produce a
completed usable mode/covariance artifact under bounded runtime, and the
Dynare bridge may not yet reproduce pydsge parafunc recomputation semantics.
```

## Non-Claims

D56D does not establish posterior validity, convergence, parameter estimates,
branch truth, final BGS model correctness, shock extraction readiness,
counterfactual readiness, QE/CBL headline validity, or pydsge-Dynare
equivalence.
