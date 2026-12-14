# D65 `lamb_cbl` Identification Decision Audit

Date: 2026-06-22

## Verdict

```text
ACTIVE_LAMB_CBL_SOURCE_BACKED_BOUNDARY_IDENTIFICATION_BLOCKER
NO_MORE_BLIND_LAMB_CBL_RUNTIME
NEXT_LAMB_CBL_RUNTIME_REQUIRES_NEW_MEASUREMENT_OR_PARAMETERIZATION_HYPOTHESIS
```

D65 classifies active `lamb_cbl` as a source-backed boundary/identification
blocker, not as an ordinary numerical nuisance. The BGS paper explicitly allows
the zero-effect limit, reports a posterior close to zero, and the package-local
D64 low-support probe moved to that same boundary with a nonfinite
`lamb_cbl` Hessian row/column.

## Source Role Of `lambda_CBL`

| source item | location | implication |
| --- | --- | --- |
| bank balance sheet includes emergency liquidity `L_t^q` | `bgs_qe_primary_pdftotext.txt` lines 326-337 | CBL is an exogenous liquidity/funding object in the bank block |
| incentive constraint contains `- lambda_CBL L_t^q` | text lines 380-384 | `lambda_CBL` relaxes the bank incentive constraint |
| larger `lambda_CBL` makes liquidity more effective | text lines 398-400 | sign/economic interpretation is clear |
| liquidity process is AR(1) and measured as percent of GDP | text lines 539-544 | the observable has its own shock/persistence; `lambda_CBL` is an effect scale, not the process itself |
| data construction sums Fed liquidity facilities over nominal GDP | text lines 774-779 | the CBL observable is a constructed balance-sheet series |
| prior is wide/agnostic; `lambda_CBL=0` means no liquidity effect | text lines 850-853 | the zero boundary is economically meaningful in the paper |
| Table 2 reports low posterior mass | text lines 1341-1357 | posterior mean `0.149`, posterior sd `0.124`, 5 percent `0.000`, 95 percent `0.313` |

The source therefore supports two facts simultaneously:

1. `lambda_CBL` is economically meaningful in the model.
2. `lambda_CBL` near zero is not an impossible or obviously wrong outcome.

## YAML/Code Role

| code item | location | implication |
| --- | --- | --- |
| loan-supply equation includes `(lamb_cbl + NU_CBL) * cbl` | `bgs_rnk_exo.yaml` line 56 | local linearized dynamics use `lamb_cbl` only through the CBL channel and derived `NU_CBL` |
| bank net-worth law includes lagged CBL carry term | YAML line 66 | CBL also affects bank net worth through lagged liquidity funding |
| CBL shock follows `cbl = rho_cbl*cbl(-1) + e_cbl` | YAML line 133 | CBL observable has its own AR(1) shock |
| observable `CBL : 0 + cbl` | YAML line 155 | measurement maps the observed series directly to `cbl` |
| `NU_CBL` depends on `theta`, `rho_cbl`, `MU`, `lamb_cbl`, `OM`, and `R` | YAML line 204 | active `lamb_cbl` curvature can be entangled with banker survival and CBL persistence |
| calibration sets `lamb_cbl : 2` | YAML line 230 | source code has a calibration/start value above the posterior table's reported mean |
| prior sets `lamb_cbl: [gamma,3.0,3.0]` | YAML line 370 | prior is broad and positive, with substantial low-value support |

The local code does not reveal a simple sign or mapping error. It does reveal a
fragile identification geometry: `lamb_cbl` affects the likelihood through a
constructed CBL observable and through `NU_CBL`, which is itself a derived
banker object.

## Runtime Evidence

| diagnostic | result |
| --- | --- |
| D64 active low-support variant | `d64a_lcbl_low_support.mod` |
| parser | return code `0` |
| Dynare runtime | return code `0`, about `173.949` seconds |
| mode file | present |
| `xparam1` | `44/44` finite |
| mode value of `lamb_cbl` | `1.0044806806688224e-06` |
| covariance/Hessian | fails finite/PD gate |
| Hessian finite count | `1849/1936` |
| row/column diagnostic | `lamb_cbl` has `44` row nonfinite and `44` column nonfinite entries |

The D64-A result is important because it removed the old artificial lower bound
problem. Once the support was lowered below `0.1`, active `lamb_cbl` did not
move to a stable positive interior estimate. It collapsed to the numerical
zero-effect boundary and destroyed Hessian curvature.

## Decision Logic

The evidence does not justify another blind active-`lamb_cbl` optimization run.
It justifies one of two future paths:

| path | admissible? | required evidence before runtime |
| --- | --- | --- |
| keep `lamb_cbl` fixed in candidate families | yes | report as a restriction/non-identification decision |
| estimate transformed/spike-near-zero `lamb_cbl` | not yet | explicit source/code/math hypothesis for a boundary-aware parameterization |
| repair CBL measurement/data mapping | not yet | source/data audit showing current `CBL : 0 + cbl` mapping is wrong or incomplete |
| change source YAML/model equations | no under current authorization | senior-PI authorization plus source-backed derivation |
| keep rerunning optimizer with active `lamb_cbl` | no | classified as blind runtime |

## Current D65 Recommendation

D65 should close with a finite-family/non-identifiability report. The report
should present D63 and D64 as runnable candidate families and state that active
`lamb_cbl` remains unresolved.

The next legitimate `lamb_cbl` node, if pursued later, should be source-led:

```text
D66-LCBL-MEASUREMENT-OR-BOUNDARY-PARAMETERIZATION-REPAIR
```

That node must first decide whether the problem is:

1. weak/non-identification of a zero-effect liquidity channel;
2. a measurement mismatch in the constructed CBL observable;
3. a parameterization mismatch for a parameter whose posterior has mass at zero;
4. an interaction with `theta`, `rho_cbl`, `MU`, or banker admissibility through
   `NU_CBL`.

No runtime should occur until one of those hypotheses has a concrete source or
code rationale.

## Nonclaims

```text
D65 does not prove that true BGS liquidity effects are zero.
D65 does not prove the BGS paper is wrong.
D65 does not certify posterior validity or convergence.
D65 does not certify pydsge-Dynare equivalence.
D65 does not authorize shock extraction or counterfactuals.
D65 does not produce final BGS truth.
```

