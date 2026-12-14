# BGS Bank Shadow-Value And Linearization Second Slice

Date: 2026-06-07

Scope:

```text
BGS-EXT-GAP-06 and BGS-EXT-GAP-07 second primitive slice:
C.29-C.30, C.33-C.38, and static C.69-C.77 to YAML lines 51-68 mapping.
```

This slice follows `bgs_bank_liquidity_first_derivation_slice.md`. It is source-led and bounded:
it derives the remaining BGS bank shadow-value algebra far enough to explain the financial block
and to map the source's linearized equations to the local YAML witness. It does not run pydsge,
solve the model, validate OBC semantics, or certify empirical QE claims.

## Evidence Contract

Question:

```text
Can BGS C.29-C.30 and C.33-C.38 be reconstructed from the source value-function guess,
binding incentive constraint, Bellman equation, and net-worth law, and can C.69-C.77 be
mapped statically to YAML lines 51-68?
```

Baseline:

```text
first slice: C.22-C.28 and C.31-C.32
source: BGS Appendix C.29-C.38 and C.69-C.77
static code witness: bgs_rnk_exo.yaml lines 51-68
```

Primary criterion:

```text
source_led_shadow_value_derivation_plus_static_linearized_yaml_map
```

Veto diagnostics:

- source timing is changed without explanation;
- static YAML is treated as executable evidence;
- generic KKT prose replaces BGS source equations;
- the slice claims full BGS extension closure, OBC runtime validation, posterior evidence, or
  empirical QE sign.

Result:

```text
BGS_BANK_SHADOW_VALUE_LINEARIZATION_SECOND_SLICE_PARTIAL_PASS
NO_FULL_BGS_EXTENSION_DERIVATION_CLOSURE
NO_OBC_OR_PYDSGE_RUNTIME_VALIDATION
NO_LIKELIHOOD_POSTERIOR_COUNTERFACTUAL_OR_EMPIRICAL_VALIDATION
```

## Slice A: FOCs C.29-C.30 From The Binding IC

Use the BGS value-function guess:

```text
V_t = nu_{k,t} Q_t K_{b,t}
    + nu_{b,t} Q^b_t B_{b,t}
    + nu_{n,t} N_t
    + nu_{L,t} L^q_t.
```

The binding incentive constraint is:

```text
V_t - lambda_{k,t} Q_t K_{b,t}
    - lambda_b Q^b_t B_{b,t}
    + lambda_cbl L^q_t = 0.
```

With multiplier `mu_t` on that constraint, the maximization with respect to bank asset
positions can be represented locally by the augmented objective:

```text
V_t + mu_t [ V_t
             - lambda_{k,t} Q_t K_{b,t}
             - lambda_b Q^b_t B_{b,t}
             + lambda_cbl L^q_t ].
```

For the capital-claim position, the derivative with respect to `Q_t K_{b,t}` is:

```text
nu_{k,t} + mu_t (nu_{k,t} - lambda_{k,t}) = 0.
```

Rearranging gives:

```text
(1 + mu_t) nu_{k,t} = mu_t lambda_{k,t},
nu_{k,t} = lambda_{k,t} mu_t / (1 + mu_t).
```

This is BGS C.29. The government-bond FOC follows analogously:

```text
nu_{b,t} + mu_t (nu_{b,t} - lambda_b) = 0,
nu_{b,t} = lambda_b mu_t / (1 + mu_t).
```

This is BGS C.30. The first slice already used these FOCs only indirectly; this slice now records
their source algebra.

Static YAML witness:

```text
line 52: mu = LAMB_K/(LAMB_K-NU_K)*(nu_k-lamb_k)
line 54: nu_b = nu_k - lamb_k
```

Those rows are linearized/static forms of the multiplier and relative-arbitrage equations. They are
not a runtime validation.

## Slice B: C.33 From C.28-C.32 And C.29

Start from the value-function guess and use the binding-constraint rearrangement from the first
slice:

```text
nu_{n,t} N_t + (nu_{L,t} + lambda_cbl) L^q_t
= (lambda_{k,t} - nu_{k,t}) Q_t K_{b,t}
 + (lambda_b - nu_{b,t}) Q^b_t B_{b,t}.
```

Since C.29 implies:

```text
nu_{k,t} = lambda_{k,t} mu_t/(1+mu_t),
lambda_{k,t} - nu_{k,t} = lambda_{k,t}/(1+mu_t),
```

and analogously:

```text
lambda_b - nu_{b,t} = lambda_b/(1+mu_t),
```

the asset terms in the source value guess can be replaced by `(1+mu_t)` times the
net-worth/liquidity terms, with the liquidity adjustment in the IC adding the `mu_t lambda_cbl`
component. The source's reduced terminal value is therefore:

```text
V_t = (1 + mu_t) nu_{n,t} N_t
    + [(1 + mu_t) nu_{L,t} + mu_t lambda_cbl] L^q_t.
```

This is BGS C.33 up to the source's `lambda_L`/`lambda_cbl` notation. The economic content is that
tightness of the IC scales the value of net worth and liquidity: when `mu_t` is larger, a marginal
relaxation of the constraint has larger franchise value.

## Slice C: Banker SDF And Shadow Values C.34-C.38

BGS defines the banker SDF as:

```text
Omega_t = (Lambda_t / Lambda_{t-1}) [ (1 - theta) + theta (1 + mu_t) nu_{n,t} ].
```

This is C.34. The bracket has two parts:

- with probability `1 - theta`, the banker exits and terminal wealth is paid to the household;
- with probability `theta`, the banker continues and one more unit of net worth is valued through
  the constrained-bank franchise term `(1 + mu_t) nu_{n,t}`.

Substitute C.33 into the Bellman recursion C.23 and use the old-bank net-worth law C.24. The value
of one more unit of each state or asset payoff is then the household discount factor times the
banker continuation adjustment `Omega_{t+1}`.

For capital claims, the marginal contribution is the expected excess payoff over deposits:

```text
nu_{k,t} = beta E_t Omega_{t+1} (R^k_{t+1} - R^d_t).
```

For government bonds:

```text
nu_{b,t} = beta E_t Omega_{t+1} (R^b_{t+1} - R^d_t).
```

For net worth:

```text
nu_{n,t} = beta E_t Omega_{t+1} R^d_t.
```

For central-bank liquidity:

```text
nu_{L,t} =
  beta E_t Omega_{t+1} (R^d_t - R^L_t)
  + theta rho_cbl E_t[ (Lambda_{t+1}/Lambda_t)
      ((1 + mu_{t+1}) nu_{L,t+1} + mu_{t+1} lambda_cbl) ].
```

These are BGS C.35-C.38. The first term in C.38 is the spread between deposit funding and the
liquidity return. The second term is the continuation value of future liquidity because the source
assumes the liquidity process follows an AR(1) in logs with persistence `rho_cbl`.

## Slice D: Static C.69-C.77 To YAML Lines 51-68 Map

This table is a static alignment map. It does not prove pydsge semantics, solution behavior, or
posterior evidence.

| BGS source row | source role | YAML witness | mapping verdict |
| --- | --- | --- | --- |
| C.69 | linearized capital-asset FOC/multiplier relation | line 52 `mu = LAMB_K/(LAMB_K-NU_K)*(nu_k-lamb_k)` | `static_scaling_match_for_multiplier_relation` |
| C.70 | linearized bond FOC/relative arbitrage | line 54 `nu_b = nu_k - lamb_k` | `static_relative_arbitrage_match` |
| C.71 | linearized loan supply / IC FOC | line 56 loan-supply equation with `KB_Y`, `QB*BB_Y`, `NU_N*N_Y`, and `(lamb_cbl+NU_CBL)*cbl` | `static_scaling_match_for_C31_C32_linearization` |
| C.72 | shadow value of capital assets | line 58 `nu_k*NU_K = betabar*OM*((RK-R)*omeg(+1) + rk(+1)*RK - rd*R)` | `static_shadow_value_match` |
| C.73 | shadow value of government bonds | line 60 `nu_b*NU_B = betabar*OM*((RB-R)*omeg(+1) + rb(+1)*RB - rd*R)` | `static_shadow_value_match` |
| C.74 | shadow value of net worth | line 62 `nu_n = omeg(+1)+ rd` | `static_net_worth_shadow_match` |
| C.75 | banker SDF | line 64 `omeg*OM = -rd(-1)*OM + theta*NU_N*((1+MU)*nu_n + MU*mu)` | `static_banker_sdf_match_with_timing_note` |
| C.76 | linearized old-bank net-worth law | line 66 net-worth equation with asset return terms, liquidity term, deposit repayment, lagged net worth, and new bankers | `static_net_worth_law_match_with_scaling_note` |
| C.77 | new-bankers starting net worth | line 68 `nn*N_N = omega/gamma*(...)` | `static_new_banker_net_worth_match` |

Timing/scaling notes:

- YAML line 64 uses `rd(-1)`, while the source row C.75 is written as a linearized banker SDF
  expression around the identity involving the household SDF and deposit return. This is a timing
  convention that remains static-alignment only.
- YAML line 66 includes ratios such as `KB_Y`, `BB_Y`, `D_Y`, `N_Y`, `theta/gamma`, and `N_N`.
  These are steady-state scaling and growth-normalization witnesses. This slice maps their source
  role, but does not independently derive every normalization constant.
- Source C.71 notes that liquidity has zero steady state and is therefore treated as an absolute
  deviation rather than a log-deviation; YAML line 56's `cbl` term is consistent with that static
  treatment.

## Updated Blockers

| blocker | status after this slice |
| --- | --- |
| C.29-C.30 multiplier FOCs | `partial_pass_source_algebra_derived` |
| C.33 reduced terminal value | `partial_pass_source_algebra_derived` |
| C.34-C.38 shadow-value system | `partial_pass_source_algebra_derived_static_only` |
| C.69-C.77 to YAML lines 51-68 | `partial_pass_static_alignment_map` |
| full scaling derivation for every YAML steady-state ratio | `superseded_by_bgs_bank_scaling_and_runtime_readiness_bundle_partial_pass_with_runtime_blockers` |
| pydsge/OBC runtime semantics | `blocked_no_run` |
| posterior, counterfactual, or empirical QE sign | `blocked_no_run_and_no_empirical_evidence` |

## Narrow Verdict

```text
BGS_EXT_DER_006_SECOND_SLICE_PARTIAL_PASS_C29_C30_C33
BGS_EXT_DER_007_SECOND_SLICE_PARTIAL_PASS_C34_C38_STATIC_C69_C77_YAML_MAP
BGS_Q07_PARTIALLY_ANSWERED_STATIC_LINEARIZATION_MAP_ONLY
FULL_BGS_EXTENSION_DERIVATION_STILL_BLOCKED_PENDING_FULL_SCALING_AND_RUNTIME_EVIDENCE
NO_OBC_OR_PYDSGE_RUNTIME_VALIDATION
NO_LIKELIHOOD_POSTERIOR_COUNTERFACTUAL_OR_EMPIRICAL_VALIDATION
```
