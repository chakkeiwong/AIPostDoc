# BGS Bank Scaling And Runtime-Readiness Bundle

Date: 2026-06-07

Scope:

```text
Autonomous BGS bank-block scaling bundle after the first and second derivation slices.
Primary source: BGS Appendix C.22-C.38 and C.69-C.77.
Static code witness: bgs_rnk_exo.yaml lines 51-68 and calibration lines 186-204.
```

This is a larger bounded step. It does not add another small slice that requires user
supervision before the next move. It closes the static bank-block scaling explanation as far as the
available BGS source and local YAML witness allow, records a candidate source-code mismatch, and
defines the next runtime-readiness gate. It does not run pydsge, solve the model, validate the OBC
constraint, estimate a likelihood, or certify any empirical QE claim.

## Skeptical Audit

| risk checked | verdict |
| --- | --- |
| wrong baseline | GK2013 remains the accepted primary foundation; BGS remains a target extension |
| proxy metrics | row count and file count do not certify progress; source equations, YAML ratios, and blocker resolution do |
| hidden assumption | static YAML calibration formulas may encode author/code conventions not stated in Appendix C |
| stale context | first slice, second slice, BGS Appendix C text, direct PDF page text, and YAML calibration were inspected |
| environment mismatch | no pydsge/OBC runtime was attempted; this is static/source-led only |
| unfair comparison | the bundle compares BGS source equations to the BGS YAML witness, not to an invented synthetic model |
| stop condition | stop after scaling classification, candidate mismatch log, and runtime gate; no thesis/PDF claim |

## Evidence Contract

Question:

```text
Can the BGS package distinguish the bank-block scaling identities that follow from source equations
from the scaling constants that are code-calibration witnesses, and can it identify what must be
checked before a pydsge/OBC runtime validation is meaningful?
```

Baseline:

```text
BGS first slice: C.22-C.28 and C.31-C.32.
BGS second slice: C.29-C.30, C.33-C.38, and static C.69-C.77 to YAML lines 51-68 map.
```

Primary criterion:

```text
source_led_bank_scaling_derivation_plus_runtime_readiness_gate
```

Veto diagnostics:

- treating YAML calibration formulas as executable validation;
- ignoring a source-code mismatch in YAML line 68;
- claiming full BGS extension closure, OBC validation, posterior evidence, or empirical QE sign;
- generating a new PDF from package-only static notes.

Result:

```text
BGS_BANK_SCALING_RUNTIME_READINESS_BUNDLE_PARTIAL_PASS
STATIC_BANK_SCALING_EXPLANATION_ADVANCED
CANDIDATE_YAML_LINE_68_SOURCE_CODE_MISMATCH_RECORDED
NO_OBC_OR_PYDSGE_RUNTIME_VALIDATION
NO_LIKELIHOOD_POSTERIOR_COUNTERFACTUAL_OR_EMPIRICAL_VALIDATION
NO_THESIS_PROGRESS_CLAIM
```

## Source And Code Anchors

| anchor | location | role |
| --- | --- | --- |
| `BGS-C22-C26` | BGS PDF pages 49-50; Appendix C.22-C.26 | bank balance sheet, old-bank net worth, new-bank net worth, aggregate net worth |
| `BGS-C27-C38` | BGS PDF pages 50-51; Appendix C.27-C.38 | incentive constraint, value guess, FOCs, banker SDF, shadow values |
| `BGS-C69-C77` | BGS PDF pages 56-57; Appendix C.69-C.77 | linearized financial sector |
| `YAML-BANK-51-68` | `bgs_rnk_exo.yaml` lines 51-68 | static bank-block equations |
| `YAML-CAL-186-204` | `bgs_rnk_exo.yaml` lines 186-204 | static calibration formulas for ratios and shadow values |

The direct PDF page check is used here because the existing `pdftotext` extract has awkward line
breaks around C.76-C.77. The PDF page text confirms that C.77 uses bank holdings `Kb` and `Bb`,
not total `K` and `B`.

## Scaling Convention Used

The source states that variables are log deviations from their steady state unless otherwise noted.
For a product of a steady-state level and a log deviation:

```text
X_t = X * (1 + x_t)  to first order,
Q_t K_t = Q K * (q_t + k_t) for the deviation term.
```

For lagged stock variables divided by current output, balanced growth introduces:

```text
X_{t-1} / Y_t = (X/Y) / gamma
```

when `gamma` is the gross trend-growth factor. This explains the `theta/gamma` and `omega/gamma`
factors in YAML lines 66 and 68. This is a static scaling derivation, not a parser or runtime check.

The source also states that central-bank liquidity has zero steady state in C.71, so `L^q_t` is an
absolute deviation rather than a log deviation. This is why the liquidity terms cannot be treated in
exactly the same way as positive-steady-state asset stocks.

## C.71 Scaling To YAML Line 56

BGS C.71 is the linearized first-order condition for the multiplier of the incentive constraint:

```text
(lambda_hat_k,t - nu_hat_k,t) Kb
+ (lambda_k - nu_k) Kb (q_t + kb_t)
= Qb Bb [nu_b nu_hat_b,t + (nu_b - lambda_b)(qb_t + bb_t)]
+ (nu_L + lambda_L) L^q_t
+ nu_n N (nu_hat_n,t + n_t).
```

Divide by output and use the YAML convention that steady-state bank holdings are represented by
ratios:

```text
Kb/Y      -> KB_Y
Qb Bb/Y   -> QB * BB_Y
N/Y       -> N_Y
```

Then the left side becomes:

```text
KB_Y[(LAMB_K - NU_K)(q + kb) + LAMB_K*lamb_k - NU_K*nu_k].
```

This is YAML line 56:

```text
(LAMB_K-NU_K)*KB_Y*(q+kb) - KB_Y*nu_k*NU_K + KB_Y*LAMB_K*lamb_k
```

The right side becomes:

```text
QB*BB_Y[((NU_B - lamb_b)(qb + bb)) + NU_B*nu_b]
+ NU_N*N_Y*(nu_n+n)
+ (lamb_cbl+NU_CBL)*cbl.
```

This matches YAML line 56 as a static scaling witness. The liquidity term remains special: C.71
uses absolute deviations because steady-state liquidity is zero.

Verdict for C.71:

```text
C71_TO_YAML_LINE_56_STATIC_SCALING_PARTIAL_PASS
NO_RUNTIME_VALIDATION
```

## C.76 Scaling To YAML Line 66

BGS C.24 gives old-bank net worth:

```text
N_e,t = theta[
  R^k_t Q_{t-1} K_{b,t-1}
  + R^b_t Q^b_{t-1} B_{b,t-1}
  - R^d_{t-1} D_{t-1}
  - R^L_{t-1} L^q_{t-1}
].
```

Use the previous-period balance sheet:

```text
D_{t-1} = Q_{t-1}K_{b,t-1} + Q^b_{t-1}B_{b,t-1} - N_{t-1} - L^q_{t-1}.
```

Substitute this into C.24. The old-bank net-worth deviation separates into asset excess-return
terms, the deposit-rate term, the lagged-net-worth term, and the liquidity spread term:

```text
capital asset terms:
  RK*KB_Y*rk + (RK - R)*KB_Y*(q(-1) + kb(-1))

government bond terms:
  RB*QB*BB_Y*rb + (RB - R)*QB*BB_Y*(qb(-1) + bb(-1))

deposit repayment term:
  - R*D_Y*rd(-1)

lagged net worth term:
  + R*N_Y*n(-1)

liquidity term:
  + (R - RCBL) * liquidity_deviation_scaling
```

Balanced-growth normalization of lagged stocks relative to current output adds the `theta/gamma`
factor. Combining old bankers with new bankers gives:

```text
N_Y*n =
theta/gamma * [old-banker deviation terms]
+ N_N*nn.
```

This is the structure of YAML line 66:

```text
n*N_Y = theta/gamma*(RK*KB_Y*rk
  +(RK-R)*KB_Y*(q(-1)+kb(-1))
  +RB*QB*BB_Y*rb
  +(RB-R)*QB*BB_Y*(qb(-1)+bb(-1))
  +(R-RCBL)/Y*cbl(-1)
  -R*D_Y*rd(-1)
  +n(-1)*R*N_Y)
  +nn*N_N
```

The source-to-YAML match is strong for the capital, bond, deposit, lagged-net-worth, and
new-banker pieces. The liquidity scaling is source-consistent in sign and role, but the exact
`/Y` convention is a code-calibration witness: C.41 defines liquidity as GDP-scaled in the paper,
while the YAML net-worth law divides `cbl` by `Y`. This must be checked in runtime/parser context
before treating `cbl` magnitudes as executable semantics.

Verdict for C.76:

```text
C76_TO_YAML_LINE_66_STATIC_SCALING_PARTIAL_PASS
LIQUIDITY_LEVEL_VERSUS_GDP_RATIO_CONVENTION_REQUIRES_RUNTIME_OR_AUTHOR_CODE_CHECK
NO_RUNTIME_VALIDATION
```

## C.77 Scaling To YAML Line 68

BGS C.25 says new bankers receive a share of last period's banking-sector asset holdings:

```text
N_{n,t} = omega [Q_{t-1}K_{b,t-1} + Q^b_{t-1}B_{b,t-1}].
```

BGS C.77 linearizes the same object:

```text
N_N*nn_t =
omega/gamma * [Kb(q_{t-1}+kb_{t-1}) + Qb*Bb(qb_{t-1}+bb_{t-1})].
```

Dividing by output gives the expected YAML-style bank-holdings version:

```text
N_N*nn =
omega/gamma * [KB_Y(q(-1)+kb(-1)) + QB*BB_Y(qb(-1)+bb(-1))].
```

The local YAML line 68 instead reads:

```text
nn*N_N = omega/gamma*(KB_Y*(q(-1)+k(-1)) + QB*BB_Y*(qb(-1)+b(-1)))
```

That line uses total capital and total government bond variables `k(-1)` and `b(-1)` rather than
bank-held variables `kb(-1)` and `bb(-1)`. This is a candidate source-code alignment issue because:

- BGS C.25 and C.77 refer to banking-sector asset holdings;
- YAML line 66 uses the bank-held variables `kb(-1)` and `bb(-1)` in the old-bank law;
- YAML market-clearing equations later distinguish total assets `k`, `b` from bank holdings `kb`,
  `bb`, household holdings `kh`, `bh`, and QE shocks.

This bundle does not edit the YAML. The correct next step is to treat line 68 as a runtime-readiness
blocker and, in a later authorized runtime plan, compare the original YAML with a diagnostic variant
that replaces `k,b` by `kb,bb` in line 68.

Verdict for C.77:

```text
C77_SOURCE_SCALING_DERIVED
YAML_LINE_68_CANDIDATE_TOTAL_VERSUS_BANK_HOLDINGS_MISMATCH
NO_CODE_EDIT_MADE
NO_RUNTIME_VALIDATION
```

## Calibration Ratio Classification

| YAML symbol | YAML location | source/code role | classification |
| --- | --- | --- | --- |
| `QB` | line 186 | steady-state long-bond price formula | `code_calibrated_witness_not_derived_here` |
| `BB_Y` | line 188 | bank share of government bonds relative to output | `code_calibrated_partition_witness` |
| `KB_Y` | line 190 | bank share of capital claims relative to output | `code_calibrated_partition_witness` |
| `N_Y` | line 191 | bank net worth ratio from leverage | `source_consistent_from_balance_sheet_and_LEV` |
| `D_Y` | line 192 | deposit ratio from balance sheet and leverage | `source_derived_given_LEV_and_zero_liquidity_steady_state` |
| `N_O` | line 193 | old-bank net worth ratio | `source_derived_from_C24_with_growth_normalization` |
| `N_N` | line 194 | new-bank net worth ratio | `source_derived_from_C26_after_N_O` |
| `omega` | line 195 | new-bank initial net-worth share | `source_derived_from_C25_with_growth_normalization` |
| `asset_growth` | line 196 | old-bank asset growth object for banker SDF calibration | `code_calibrated_witness_from_bank_return_terms` |
| `OM` | line 197 | steady-state banker SDF | `source_consistent_with_C34_C37_but_not_fully_derived_here` |
| `NU_N` | line 198 | steady-state shadow value of net worth | `source_derived_from_C37_given_OM` |
| `NU_B` | line 199 | steady-state shadow value of bonds | `source_derived_from_C36_given_OM` |
| `NU_K` | line 200 | steady-state shadow value of capital | `source_derived_from_C35_given_OM` |
| `LAMB_K` | line 201 | steady-state capital divertibility formula implied by binding IC/FOCs | `source_consistent_code_formula_not_full_identification_claim` |
| `lamb_b` | line 202 | bond divertibility tied to excess-return ratio | `source_consistent_with_C29_C30_and_steady_state_spreads` |
| `MU` | line 203 | steady-state multiplier | `source_derived_from_C29` |
| `NU_CBL` | line 204 | shadow value of central-bank liquidity | `source_consistent_with_C38_but_requires_liquidity_convention_check` |

## Runtime-Readiness Gate For The Next Autonomous Step

Runtime validation is now better specified, but still not authorized or completed by this bundle.
A later executable plan should not simply "run pydsge" and hope the result answers the question. It
should use the following gate.

| gate item | required evidence before runtime claim |
| --- | --- |
| parser/import | pydsge environment, package version, and YAML parse log |
| calibration evaluation | evaluated values for `QB`, `KB_Y`, `BB_Y`, `N_Y`, `D_Y`, `N_N`, `omega`, `OM`, `NU_*`, `MU`, `NU_CBL` |
| static residual check | bank block residuals at zero shocks / steady state under evaluated calibration |
| line-68 diagnostic | original YAML compared to a diagnostic variant using `kb(-1), bb(-1)` in the new-banker law |
| liquidity convention check | determine whether `cbl` is level, GDP ratio, percent, or parser-scaled observable inside pydsge |
| OBC semantics | constrained-rate hook tested separately from bank scaling |
| veto diagnostics | parse failure, nonzero steady residuals, indeterminacy, line-68 material difference, liquidity scaling ambiguity, or OBC hook mismatch |
| non-claims | no posterior, no counterfactual, no empirical sign/magnitude, no thesis progress from a smoke run |

Suggested next artifact:

```text
docs/plans/bgs_pydsge_bank_block_runtime_validation_plan_2026_06_07.md
```

This runtime plan should be separate from the derivation package and should include a run manifest,
environment, exact commands, pass/fail criteria, and a negative result interpretation table.

## Decision Table

| decision | primary criterion status | veto status | main uncertainty | next justified action | not concluded |
| --- | --- | --- | --- | --- | --- |
| Bank scaling bundle | `partial_pass` | no runtime claim made; line-68 issue recorded | line 68 total-vs-bank holdings and liquidity `/Y` convention need executable/code-authority check | create separate pydsge bank-block runtime-validation plan if runtime evidence is desired | no full BGS derivation closure, no OBC validation, no posterior/counterfactual/empirical claim, no thesis progress |

## Narrow Verdict

```text
BGS_BANK_SCALING_RUNTIME_READINESS_BUNDLE_PARTIAL_PASS
C71_TO_YAML_LINE_56_STATIC_SCALING_PARTIAL_PASS
C76_TO_YAML_LINE_66_STATIC_SCALING_PARTIAL_PASS
C77_SOURCE_SCALING_DERIVED_WITH_YAML_LINE_68_CANDIDATE_MISMATCH
RUNTIME_VALIDATION_GATE_SPECIFIED_NOT_EXECUTED
FULL_BGS_EXTENSION_DERIVATION_STILL_BLOCKED_PENDING_RUNTIME_AND_REMAINING_PRIMITIVE_DERIVATIONS
NO_OBC_OR_PYDSGE_RUNTIME_VALIDATION
NO_LIKELIHOOD_POSTERIOR_COUNTERFACTUAL_OR_EMPIRICAL_VALIDATION
NO_THESIS_PROGRESS_CLAIM
```
