# D12 Dynamic Path Plausibility And Observable Guard Audit Result

Date: 2026-06-18

## Summary

D12 ran four isolated Dynare OccBin path audits after D9-D11 established a working and
horizon-stable ZLB adapter.

All parser and bounded Dynare/OccBin runs exited 0. Shock injection, binding classification, and
ZLB clamp behavior remain consistent with D11.

However, D12 does not pass as a broad dynamic-path plausibility gate. It identifies a material
financial-block magnitude blocker before any policy-IRF, QE-transmission, or BGS-facing
interpretation:

```text
D12_DYNAMIC_PATH_MAGNITUDE_OR_SIGN_BLOCKER
```

The largest overall endogenous response is `mu`, the bank incentive multiplier object in the
NRP-011 bank incentive multiplier FOC / banker SDF block. In the near-threshold binding run
`m145`, `mu` is approximately `-109.61` on impact. The largest watched response is bank net worth
`n`, approximately `19.91` on impact. These are diagnostic paths, not yet economically interpretable
policy responses.

## Summary Table

| label | shock | binding count | max all var | max all abs | max watched var | max watched abs | QE/CBL max abs | growth-helper max abs |
| --- | ---: | ---: | --- | ---: | --- | ---: | ---: | ---: |
| `m140` | -1.40 | 0 | `mu` | 105.884794814 | `n` | 19.2345349394 | 3.03e-14 | 4.80863980264 |
| `m145` | -1.45 | 1 | `mu` | 109.607929513 | `n` | 19.9093315577 | 2.85e-14 | 4.97808034222 |
| `m150` | -1.50 | 1 | `mu` | 112.909208369 | `n` | 20.4964520508 | 2.94e-14 | 5.13094976036 |
| `m175` | -1.75 | 3 | `mu` | 128.301424885 | `n` | 23.1807032541 | 3.10e-14 | 5.8542976755 |

Full tables:

```text
run/path_summary.tsv
run/path_values.tsv
```

## Path Notes

Policy/ZLB:

- Nonbinding edge `m140` has no binding.
- `m145` and `m150` bind in period 2.
- `m175` binds for three periods.
- Clamp error is at floating-point zero when binding.

Macro and growth helpers:

- `Pi`, `y_gap`, `q`, `i`, and growth helpers respond smoothly and decay.
- Magnitudes are large enough that they remain diagnostic rather than economic IRF evidence.
- Growth helpers are nonzero, as expected for a monetary-policy shock path through output,
  consumption, investment, and wage dynamics.

QE/CBL and observable guard:

- `cbl` remains zero.
- QE helper variables remain numerically near zero (`~1e-14`) because this run uses only `e_r` and
  the current calibration has `phi_qeb=0` and `phi_qek=0`.
- No QE/CBL observable-helper blow-up is detected in D12.

Financial block:

- `mu` is the largest overall response and is outside the original D12 watchlist.
- `mu` is tied to:

```text
NRP-011 bank incentive multiplier FOC
mu = LAMB_K/(LAMB_K-NU_K)*(nu_k-lamb_k)
```

and connected to the L64-dependent banker SDF row:

```text
omeg*OM = -rd(-1)*OM + theta*NU_N*((1+MU)*nu_n + MU*mu)
```

- This is a financial-block scale/sign audit blocker before policy/BGS interpretation.

## Verdicts

```text
BGS_CAND_L64A_L68A_EQ8A_D12_DYNAMIC_PATH_PLAUSIBILITY_AND_OBSERVABLE_GUARD_AUDIT_COMPLETE_WITH_LIMITS
D12_DYNAMIC_PATH_MAGNITUDE_OR_SIGN_BLOCKER
D12_OCCBIN_ZLB_INTERFACE_REMAINS_VALID
D12_QE_CBL_OBSERVABLE_GUARD_NO_BLOWUP_FOR_E_R_ONLY
D12_FINANCIAL_BLOCK_MU_SCALE_BLOCKER
D12_BANK_NET_WORTH_MAGNITUDE_REQUIRES_SOURCE_SCALE_AUDIT
ALL_EIGHT_FINITE_CANDIDATES_RETAINED
L64C_REMAINS_SOURCE_BOUNDARY_NOT_EXECUTABLE_CANDIDATE
NO_POLICY_IRF_VALIDATION
NO_QE_TRANSMISSION_VALIDATION
NO_PYDSGE_VALIDATION
NO_BRANCH_TRUTH
NO_FINAL_BGS_MODEL
NO_BGS_CORRECTNESS_CLAIM
```

