# D13 Financial Block Equation Map

Date: 2026-06-18

## Row Map

| NRP row | candidate equation | source/YAML status | D13 role |
| --- | --- | --- | --- |
| NRP-011 | `mu = LAMB_K/(LAMB_K-NU_K)*(nu_k-lamb_k)` | BGS C.69 / YAML L52 | `mu` is a scaled copy of `nu_k-lamb_k`; D12 has `lamb_k=0` for the `e_r`-only shock. |
| NRP-011 | `nu_b = nu_k-lamb_k` | BGS C.70 / YAML L54 | D12 has `nu_b=nu_k` because `lamb_k=0`. |
| NRP-011 | incentive/liquidity row | BGS C.71 / YAML L56 | explains bank capacity, net worth, and liquidity interaction; not the direct source of D12 `mu` impact. |
| NRP-012 | `nu_k*NU_K = betabar*OM*((RK-R)*omeg(+1)+RK*rk(+1)-R*rd)` | BGS C.72 / YAML L58 | main D12 amplifier because `NU_K` is small. |
| NRP-013 | `nu_b*NU_B = betabar*OM*((RB-R)*omeg(+1)+RB*rb(+1)-R*rd)` | BGS C.73 / YAML L60 | same structure as NRP-012, with even smaller `NU_B`; constrained by NRP-011 equality in this branch. |
| NRP-014 | `nu_n = omeg(+1)+rd` | BGS C.74 / YAML L62 | contributes to NRP-015A and net-worth valuation, but is not the large `mu` amplifier. |
| NRP-015A | `omeg*OM = -rd(-1)*OM + theta*NU_N*((1+MU)*nu_n+MU*mu)` | BGS C.75 / YAML L64 | L64-A coherent planning branch; remains branch-annotated and not source-certified. |
| NRP-016 | aggregate bank net-worth law | BGS C.76 / YAML L66 | explains large impact response of `n`; impact is old/surviving-bank row, not L68 entrant row. |
| NRP-017A | `nn*N_N = omega/gamma*(KB_Y*(q(-1)+kb(-1))+QB*BB_Y*(qb(-1)+bb(-1)))` | BGS C.77 source-favored branch; YAML L68 total-stock comparator retained | explains `nn` from period 2 onward; not the period-1 `n` impact. |

## Algebraic D13 Finding

The D12 `mu` row is not itself a large multiplier:

```text
LAMB_K/(LAMB_K-NU_K) = 1.01213202621913
```

Therefore the D12 `mu` magnitude comes from `nu_k`, not from a near-zero
denominator in NRP-011.

The D12 `nu_k` row has large coefficients after division by `NU_K`:

```text
NU_K = 0.0110799381576251
coefficient on current rd in nu_k row       = -130.763073305084
coefficient on future rk in nu_k row        =  131.763073305084
coefficient on future omeg in nu_k row      =  1
```

This is expected from the source row's normalization by the steady-state
capital excess-return object, but it makes path magnitudes easy to misread
unless units are carried explicitly.

## Branch Classification

| branch | D13 status |
| --- | --- |
| L64-A | remains coherent planning branch; D13 does not certify source truth |
| L64-B/L64-C | remain live branches; D13 does not require immediate pruning or repair |
| L68-A | source-favored planning branch used in D12; not the source of period-1 `mu` or `n` magnitude |
| L68-B | retained comparator because YAML line 68 uses total stocks; D13 does not prune it |

