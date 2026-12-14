# D65 Candidate-Family Report

Date: 2026-06-22

## Executive Verdict

```text
D65_FINITE_CANDIDATE_FAMILY_REPORT_WITH_LAMB_CBL_NONIDENTIFICATION_BLOCKER
TWO_RUNNABLE_DYNARE_CANDIDATE_FAMILIES_RETAINED
NOT_FINAL_BGS_TRUTH
```

D61-D64 did not produce a fully active 54-parameter BGS posterior. They did
produce two useful package-local Dynare candidate families with finite/PD
mode/covariance evidence and bounded 40-draw mechanics evidence.

The remaining central blocker is active `lamb_cbl`. The source paper permits a
zero-effect liquidity limit, reports `lambda_CBL` close to zero, and D64's
low-support active probe collapsed to that boundary with a nonfinite Hessian
row/column.

## Candidate Families

| family | code artifact | active dimensions | fixed dimensions | gate status |
| --- | --- | --- | --- | --- |
| D63 source-calibrated financial/policy family | `../bgs_d63_final_candidate_mechanics_and_report_2026_06_22/local_inputs/d63_candidate_mh40.mod` | `phi_y`, `LEV` | `lamb_cbl=2`, `pac=1`, `theta=0.95`, `zeta_w=0.7`, `rho_i=0.5`, `rho_w=0.7`, `rho_z=0.7` | finite/PD mode inherited from D62; 40-draw mechanics pass |
| D64 PAC/theta family | `../bgs_d64_remaining_active_support_debug_2026_06_22/local_inputs/d64i_integrated_candidate_mh40.mod` | `pac`, `theta` | `phi_y`, `LEV`, `lamb_cbl`, `zeta_w`, `rho_i`, `rho_w`, `rho_z` fixed on D63/D64 support | finite/PD mode in D64-H; 40-draw mechanics pass in D64-I |

## Runtime Evidence

| evidence item | D63 | D64 |
| --- | --- | --- |
| `.mod` parses | yes | yes |
| Dynare run exits | yes | yes |
| finite mode vector | yes, `43/43` active entries | yes, `43/43` active entries |
| finite/PD covariance | yes, D62/D63 mode surface | yes, D64-H mode surface |
| bounded MH mechanics | `x2 1720/1720`, `logpo2 40/40` finite | `x2 1720/1720`, `logpo2 40/40` finite |
| posterior validity | not claimed | not claimed |
| pydsge-Dynare equivalence | not certified | not certified |

## What Each Family Teaches

| question | D63 evidence | D64 evidence | D65 reading |
| --- | --- | --- | --- |
| Can active `phi_y` and active `LEV` run together? | yes, after source support for persistence/stickiness and fixed `lamb_cbl`, `pac`, `theta` | no direct active test in D64 family because `phi_y` and `LEV` are fixed | D63 is the better family for policy/leverage active estimation experiments |
| Can active `pac` and active `theta` be rescued? | no, D63 fixed them | yes, jointly, when `phi_y`, `LEV`, and `lamb_cbl` are fixed | D64 is the better family for PAC/banker-survival sensitivity experiments |
| Is active `lamb_cbl` repaired? | no | no; low-support active probe collapsed to zero with nonfinite Hessian row | `lamb_cbl` remains the hard blocker |
| Is there one dominant final candidate? | no | no | present both unless a future evidence gate supplies a dominance criterion |

## `lamb_cbl` Finding

The D65 source audit classifies active `lamb_cbl` as a source-backed
boundary/identification blocker:

```text
ACTIVE_LAMB_CBL_SOURCE_BACKED_BOUNDARY_IDENTIFICATION_BLOCKER
```

The key evidence is:

- BGS incentive constraint includes the liquidity-relaxation term
  `-lambda_CBL L_t^q`.
- The paper states that `lambda_CBL=0` means liquidity injections have no
  effect.
- The paper reports posterior mean `0.149`, posterior standard deviation
  `0.124`, 5 percent `0.000`, and 95 percent `0.313`.
- YAML implements `CBL : 0 + cbl`, `cbl = rho_cbl*cbl(-1) + e_cbl`, and
  `(lamb_cbl + NU_CBL) * cbl` in the loan-supply equation.
- D64-A set active `lamb_cbl` support down to `1e-6`, and the mode moved to
  `1.0044806806688224e-06`.
- D64-A then failed the covariance gate because `lamb_cbl` had a full
  nonfinite Hessian row and column.

The result is consistent with a weakly identified or boundary-identified
liquidity-effect scale in this local Dynare reconstruction. It is not evidence
that BGS liquidity effects are truly zero.

## Final-Gate Status

| gate | current status |
| --- | --- |
| runnable package-local Dynare code | PASS_WITH_LIMITS: D63 and D64 candidate families run |
| finite/PD mode/covariance | PASS_WITH_LIMITS: both candidate families have finite/PD evidence |
| bounded mechanics diagnostic | PASS_WITH_LIMITS: both have finite 40-draw mechanics artifacts |
| full active 54-parameter surface | FAIL: active `lamb_cbl` remains blocked; joint active dimensions remain unresolved |
| parameter/observable/data mapping | PARTIAL: Dynare-side candidate mappings documented; pydsge-Dynare matching not certified |
| posterior validity/convergence | FAIL_EXPECTED: no bounded posterior/convergence protocol run |
| shock/counterfactual readiness | FAIL_EXPECTED: not authorized and not supported by posterior evidence |
| senior-PI-readable report | PASS_WITH_LIMITS: D65 report states candidate families, evidence, blockers, and nonclaims |

## Recommended Use Of The Candidate Families

Use D63 as the current best runnable family when the research question needs
active `phi_y` and `LEV`.

Use D64 as the current best runnable family when the research question needs
active `pac` and `theta`.

Do not treat either family as the final BGS model. Both are restricted
candidate families that preserve different parts of the BGS estimation surface.

## Nonclaims

```text
No final BGS truth.
No fully active 54-parameter model.
No posterior validity or convergence.
No pydsge-Dynare equivalence.
No shock extraction or counterfactual readiness.
No QE/CBL headline replication.
No source YAML/data/model edit.
```

