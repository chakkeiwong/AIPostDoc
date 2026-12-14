# D13 Financial Block Scale Sign Source Audit Result

Date: 2026-06-18

## Summary

D13 classifies one narrow D12 financial-block magnitude symptom without editing
YAML, source `.mod`, or candidate-family files: the impact `mu` spike and
impact bank-net-worth response in the D12 diagnostic monetary-shock paths.
D13 does not resolve a general unit issue, dynamic-plausibility issue, or branch
truth question.

The D12 `mu` magnitude is not caused by a bad NRP-011 multiplier denominator.
The coefficient in

```text
mu = LAMB_K/(LAMB_K-NU_K)*(nu_k-lamb_k)
```

is only:

```text
1.01213202621913
```

In the D12 `e_r`-only runs, `lamb_k` remains zero. Thus `mu` is almost a
one-for-one copy of `nu_k`.

The real amplifier is NRP-012:

```text
nu_k*NU_K = betabar*OM*((RK-R)*omeg(+1) + RK*rk(+1) - R*rd)
```

because `NU_K = 0.0110799381576251`. After division by `NU_K`, the coefficient
on current `rd` is about `-130.76` and the coefficient on future `rk` is about
`131.76`. This is a source-normalization and unit-interpretation issue, not
direct evidence of an NRP-011 sign error.

## Extracted D12 Financial Path Facts

Full table:

```text
run/d12_financial_path_extract.tsv
```

Representative near-threshold binding run `m145`:

| variable | max abs | value at max | period | impact |
| --- | ---: | ---: | ---: | ---: |
| `mu` | 109.607929513 | -109.607929513 | 1 | -109.607929513 |
| `nu_k` | 108.294102620 | -108.294102620 | 1 | -108.294102620 |
| `lamb_k` | 0 | 0 | 1 | 0 |
| `nu_n` | 5.549153630 | -5.549153630 | 1 | -5.549153630 |
| `omeg` | 6.598930263 | -6.598930263 | 1 | -6.598930263 |
| `n` | 19.909331558 | 19.909331558 | 1 | 19.909331558 |
| `nn` | 12.044363912 | 12.044363912 | 2 | 0 |
| `lev` | 7.864967646 | -7.864967646 | 1 | -7.864967646 |
| `rd` | 1.929465403 | -1.929465403 | 2 | -1.744870469 |
| `rk` | 11.377988286 | 11.377988286 | 1 | 11.377988286 |
| `q` | 11.735868289 | 11.735868289 | 1 | 11.735868289 |

Steady-state coefficient table:

```text
run/steady_state_scale_coefficients.tsv
```

## Classification

```text
D13_FINANCIAL_BLOCK_SCALE_SIGN_AUDIT_PASS_WITH_LIMITS
D13_SHOCK_SIZE_ARTIFACT_CLASSIFIED
D13_FINANCIAL_BLOCK_NORMALIZATION_AMPLIFIER_IDENTIFIED
D13_NO_IMMEDIATE_NRP011_SIGN_REPAIR_JUSTIFIED
D13_NO_IMMEDIATE_L64_BRANCH_RECHECK_REQUIRED_BY_D12_MU_MAGNITUDE
D13_NO_IMMEDIATE_L68_BRANCH_RECHECK_REQUIRED_BY_D12_IMPACT_N_MAGNITUDE
ALL_EIGHT_FINITE_CANDIDATES_RETAINED
L64C_REMAINS_SOURCE_BOUNDARY_NOT_EXECUTABLE_CANDIDATE
NO_POLICY_IRF_VALIDATION
NO_QE_TRANSMISSION_VALIDATION
NO_PYDSGE_VALIDATION
NO_BRANCH_TRUTH
NO_FINAL_BGS_MODEL
NO_BGS_CORRECTNESS_CLAIM
```

## Interpretation

D12 still correctly blocked broad economic interpretation. The D12 shocks were
diagnostic shocks chosen to force or bracket the lower-bound regime. For
example, the `m145` run uses an `e_r=-1.45` innovation and `eps_r=-1.45` on
impact. With the YAML parameter `sig_r=0.3`, this is a large diagnostic move
if interpreted against the source standard deviation.

The D13 verdict is narrower:

1. The `mu` row itself does not look like a source/sign defect.
2. The large `mu` path is mostly the large `nu_k` path, because `lamb_k=0` and
   the NRP-011 scale factor is approximately one.
3. The large `nu_k` path follows from the BGS financial-block normalization by
   the small steady-state capital excess-return value `NU_K`.
4. The period-1 `n` response comes through the aggregate/surviving-bank net
   worth law NRP-016. It is not primarily an L68 entrant-net-worth impact,
   because `nn` is zero on impact and first responds in period 2.
5. L64 and L68 remain live branch boundaries. D13 only says that this specific
   D12 `mu` and impact-`n` magnitude symptom does not by itself force immediate
   L64/L68 branch repair or candidate pruning. It does not clear L64/L68 for
   all downstream dynamic questions.

## Next Boundary

D13 clears the specific D12 `mu`/impact-`n` magnitude blocker only as a narrow
source/sign audit. It does not make the paths economically interpretable and
does not certify any general scaling convention.

The next safe debug step is:

```text
BGS_CAND_L64A_L68A_EQ8A_D14_FINANCIAL_NORMALIZATION_AND_SHOCK_SIZE_LADDER
```

The D14 objective should use existing D10/D11/D12 saved runs where possible to
extract normalized financial responses across smaller and near-threshold
shocks. It should report both raw percent-style linear variables and
unit-normalized interpretations, then decide whether any further runtime work
needs a branch comparator or just a clearer scaling contract.
