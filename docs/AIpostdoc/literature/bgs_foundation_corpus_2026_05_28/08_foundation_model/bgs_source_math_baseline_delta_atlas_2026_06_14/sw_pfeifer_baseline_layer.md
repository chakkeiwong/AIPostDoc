# SW/Pfeifer Baseline Layer

Date: 2026-06-14

Package:

```text
BGS_SOURCE_MATH_BASELINE_AND_DELTA_ATLAS_BEFORE_DEBUG
```

## Role

The SW/Pfeifer layer is the medium-scale macro backbone around the already accepted GK2013
bank/QE foundation. It is not the primary economic foundation. It supplies the nonfinancial
DSGE blocks that BGS says it combines with the GK-style banking mechanism:

```text
habit Euler
investment adjustment
capital utilization
Tobin's q / capital value
production and marginal cost
Calvo/Kimball price and wage rigidities
Taylor-rule/output-gap structure
macro shocks and observables
```

The local executable witness is Pfeifer's `Smets_Wouters_2007_45.mod`, inspected statically only.
No SW or BGS code was run in this package.

## Source Inputs

| input_id | source | role |
| --- | --- | --- |
| `SW-PI-NOTE` | `05_pi_reading_notes/sw2007_ecbwp722_pi_reading_note.md` | technical reading note for SW2007 |
| `SWMOD-SEQUENCE` | `bgs_historical_predecessor_baseline_2026_06_07/sw2007_mod_study_copy/sw2007_mod_equation_sequence.md` | source-led Pfeifer `.mod` equation order |
| `SW-REFRESH` | `bgs_source_led_baseline_construction_2026_06_11/sw2007_pfeifer_equation_order_refresh.md` | refreshed decision preserving equation order and EQ8 warning |
| `SW-MOD` | `03_code_and_replication_sources/sw2007_pfeifer_dsge_mod/Smets_Wouters_2007_45.mod` | executable macro-backbone witness, not run |
| `BGS-YAML` | `03_code_and_replication_sources/bgs_rnk_exo.yaml` | target-side static alignment witness |

## Equation-Order Skeleton

The source-led order to preserve is `SWMOD-SEQ-001` through `SWMOD-SEQ-034`. The first source-copy
rule is that BGS deltas should be described against this order rather than against candidate IDs.

### Composite Coefficients

Pfeifer `.mod` lines 204-226 define the coefficient layer used by later equations. The most
important objects for BGS comparison are:

| object | source anchor | role |
| --- | --- | --- |
| `cbetabar = cbeta*cgamma^(-csigma)` | SW `.mod` line 211 | growth-adjusted discounting in Euler and Phillips equations |
| `cr = cpie/(cbeta*cgamma^(-csigma))` | SW `.mod` line 212 | steady real rate relation |
| `crk = cbeta^(-1)*cgamma^csigma - (1-ctou)` | SW `.mod` line 213 | steady capital rental return |
| `cikbar = 1-(1-ctou)/cgamma` | SW `.mod` line 216 | capital-law coefficient |
| `ccy`, `ciy`, `crkky` | SW `.mod` lines 220-222 | resource-constraint shares and utilization cost coefficient |
| `conster` | SW `.mod` line 226 | steady federal funds rate in measurement |

BGS YAML carries analogous calibration objects at lines 159-180, including `betabar`, `R`, `RK`,
`k_1`, `I_Y`, `C_Y`, and `rkky`.

### Flexible Economy Block

Pfeifer `.mod` lines 228-251 give the flexible-price/flexible-wage counterpart. BGS needs this
because the Taylor rule and output-gap object require a flexible benchmark.

| source order | compact source math | BGS role |
| --- | --- | --- |
| `SWMOD-SEQ-002` | labor/MPL relation: `a = calfa*rkf + (1-calfa)*wf` up to source normalization | flexible marginal-cost/prod relation |
| `SWMOD-SEQ-003` | `zcapf = (1/(czcap/(1-czcap)))*rkf` | flexible utilization FOC |
| `SWMOD-SEQ-004` | `rkf = wf + labf - kf` | flexible capital rental relation |
| `SWMOD-SEQ-005` | `kf = kpf(-1) + zcapf` | flexible capital services |
| `SWMOD-SEQ-006` | `invef = [invef(-1)+cbetabar*cgamma*invef(1)+(1/(cgamma^2*csadjcost))*pkf]/(1+cbetabar*cgamma)+qs` | flexible investment adjustment |
| `SWMOD-SEQ-007` | `pkf` arbitrage with `rrf`, risk premium, future `rkf`, and future `pkf` | flexible q / capital value |
| `SWMOD-SEQ-008` | habit Euler for `cf` with labor and rate terms | flexible consumption equation |
| `SWMOD-SEQ-009` | `yf = ccy*cf + ciy*invef + g + crkky*zcapf` | flexible resource constraint |
| `SWMOD-SEQ-010` | `yf = cfc*(calfa*kf + (1-calfa)*labf + a)` | flexible production |
| `SWMOD-SEQ-011` | `wf = csigl*labf + cf/(1-h/gamma) - (h/gamma)*cf(-1)/(1-h/gamma)` | flexible wage/labor supply |
| `SWMOD-SEQ-012` | `kpf = (1-cikbar)*kpf(-1)+cikbar*invef+cikbar*cgamma^2*csadjcost*qs` | flexible capital law; EQ8 comparator |

BGS YAML lines 79-107 carry a corresponding frictionless block with variables `wf`, `lf`, `keff_f`,
`i_f`, `qf`, `rkf`, `yf`, `kf`, `cf`, `rrf`, and `y_gap`.

### Sticky Economy Block

Pfeifer `.mod` lines 253-313 are the sticky price-wage model. This is the backbone BGS adapts in
YAML lines 14-48 and 36-45.

| source order | compact source math | BGS target-side echo |
| --- | --- | --- |
| `SWMOD-SEQ-013` | `mc = calfa*rk + (1-calfa)*w - a` up to source normalization | YAML line 15: `mc = w - z + alpha*(l-keff)` |
| `SWMOD-SEQ-014` | `zcap = (1/(czcap/(1-czcap)))*rk` | YAML line 17: `mpk = psi/(1-psi)*cap` |
| `SWMOD-SEQ-015` | `rk = w + lab - k` | YAML line 19: `mpk = w+l-keff` |
| `SWMOD-SEQ-016` | `k = kp(-1)+zcap` | YAML line 21: `keff = k(-1)+cap` |
| `SWMOD-SEQ-017` | investment Euler for `inve` with lag, lead, `pk`, and `qs` | YAML line 23: investment Euler for `i` with `q` and `eps_i` |
| `SWMOD-SEQ-018` | value-of-capital arbitrage for `pk` | YAML line 25: capital-return relation for `rk` and `q` |
| `SWMOD-SEQ-019` | habit Euler for representative consumption `c` | YAML lines 27-32 split consumption into Ricardian and H2M households |
| `SWMOD-SEQ-020` | `y = ccy*c+ciy*inve+g+crkky*zcap` | YAML line 37: `y = C_Y*c+I_Y*i+g+rkky*cap` |
| `SWMOD-SEQ-021` | `y = cfc*(calfa*k+(1-calfa)*lab+a)` | YAML line 39: `y = Phi_p*(alpha*keff+(1-alpha)*l+z)` |
| `SWMOD-SEQ-022` | NK price Phillips curve with lag, lead, marginal cost, markup shock | YAML line 41: `Pi` Phillips curve with `kappa*mc` and `eps_p` |
| `SWMOD-SEQ-023` | wage Phillips curve with wage markup | YAML line 43: wage Phillips curve with `kappa_w*(wh-w)+eps_w` |
| `SWMOD-SEQ-024` | Taylor rule responding to inflation and output gap | YAML line 139: notional rate `rn` also responds to credit spread |
| `SWMOD-SEQ-025` to `031` | seven SW shock processes | YAML lines 122-130 add macro and bank/QE shocks |
| `SWMOD-SEQ-032` | capital law | YAML line 45 carries the BGS factor branch |
| `SWMOD-SEQ-033` | seven measurement equations | YAML lines 146-157 add QE and spread observables |

## BGS Delta Slots Over SW

| delta slot | SW baseline | BGS extension |
| --- | --- | --- |
| household block | representative household habit Euler | Ricardian/H2M consumption and labor split, direct asset holdings, portfolio costs |
| capital return | SW q/capital value relation | BGS capital-return relation must interface with GK bank asset returns |
| policy rule | SW Taylor rule with output gap | BGS notional rule adds credit-spread response and ZLB/OBC constraint |
| financial sector | absent in SW | GK/BGS bank balance sheet, incentive constraint, net worth, banker SDF, spreads |
| QE | absent in SW | private-asset QE, government-bond QE, liquidity injections, QE-to-GDP observables |
| observables | seven macro observables | adds Fed balance-sheet and spread observables |
| shocks | seven SW shocks | adds bank-divertibility, QE, liquidity, and policy/forward-guidance shocks |

## EQ8 Warning

The capital law remains a live branch warning:

```text
EQ8_BRANCH_REMAINS_DORMANT_BUT_LIVE
```

The BGS target-side source/YAML witness includes the factor `(1+betabar*gamma)` multiplying the
investment-shock capital-law term:

```text
k = (1-k_1)*k(-1)+k_1*i+(1+betabar*gamma)*k_1*gamma^2*phiss*eps_i
```

Source anchors:

- BGS YAML line 45 for sticky capital;
- BGS YAML line 104 for flexible capital;
- EQ8 witness package, `EQ8-A_BGS_SOURCE_YAML_FACTOR`.

The SW/Pfeifer executable comparator omits that factor in both sticky and flexible capital laws:

```text
kp = (1-cikbar)*kp(-1)+cikbar*inve+cikbar*cgamma^2*csadjcost*qs
```

Source anchors:

- Pfeifer `.mod` line 313 for sticky capital;
- Pfeifer `.mod` line 251 for flexible capital;
- EQ8 witness package, `EQ8-B_SW_PFEIFER_NO_FACTOR`.

Current status:

```text
EQ8_A_SOURCE_FAVORED_FOR_BGS_TARGET_PLANNING_ONLY
EQ8_B_RETAINED_AS_SW_EXECUTABLE_COMPARATOR
NO_SW_CODE_BUG_CLAIM
NO_EQ8_EXECUTABLE_CERTIFICATION
```

## Phase 2 Handoff

Phase 2 should treat the SW/Pfeifer layer as the answer to this question:

```text
Which BGS equations are ordinary medium-scale DSGE backbone equations, and which are genuine BGS
bank/QE/ZLB/measurement deltas?
```

Do not treat this layer as:

```text
final BGS model
proof of BGS correctness
runtime readiness
permission to edit `.mod` or YAML files
```

