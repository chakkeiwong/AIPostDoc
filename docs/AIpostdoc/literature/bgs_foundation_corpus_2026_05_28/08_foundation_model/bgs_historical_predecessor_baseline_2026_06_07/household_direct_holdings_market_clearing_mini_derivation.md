# Household Direct Holdings And Market-Clearing Mini-Derivation

Date: 2026-06-08

Block ID:

```text
MS00C3I_HOUSEHOLD_DIRECT_HOLDINGS_AND_MARKET_CLEARING_MINI_DERIVATION
```

## Purpose

This note closes the smallest missing source-static block in
`bgs_candidate_model_spine_v0.md`: the household direct-holdings and market-clearing rows. It asks:

```text
Can a later model-file planning table specify BGS/YAML rows 33-35 and 75-77 from source-led
predecessor evidence without editing YAML or running pydsge?
```

## Evidence Contract

| field | value |
| --- | --- |
| question | Do GK2013 and BGS Appendix C provide enough source guidance for the direct household holdings and asset-market-clearing rows? |
| baseline/comparator | GK2013 direct household holdings equations (23)-(25), BGS Appendix C.2, C.50-C.56, C.82-C.85, and `bgs_rnk_exo.yaml` lines 33-35, 75-77 |
| primary criterion | record the source equation sequence, map it to YAML rows, and state whether these rows can be specified later in a model-file plan |
| veto diagnostics | treating YAML as source truth, editing YAML, running pydsge/Dynare, claiming a corrected BGS model |
| explanatory diagnostics | GDP-scaled QE rows 131-136 and observables 154-156; calibration rows 187-190, 209-214, and 244 |
| non-claims | no executable model, no runtime validation, no empirical replication, no thesis/final PDF claim |

## Source-Led Equation Sequence

### 1. Household direct holdings are not an optional add-on

BGS Appendix C.1 gives households the option to save in one-period deposits, government bonds
`B_{h,t}`, and capital claims `K_{h,t}`. The capital and bond choices are subject to quadratic
portfolio adjustment costs once holdings exceed source steady-state levels. This is the BGS target
version of the GK2013 section that allows direct household securities holdings with transaction
costs.

The source role is economic, not cosmetic: direct household holdings determine how much of the total
capital and bond stock is absorbed outside banks. Without these rows, the model cannot tell whether
QE changes bank balance-sheet pressure or is offset by household arbitrage.

### 2. The household FOCs give the YAML `kh` and `bh` rows

In BGS Appendix C.5, the linearized direct-holdings equations C.55-C.56 have the form:

```text
kappa * K_h * kh_t = (R^k/R) * (r^k_{t+1} - r^d_t)
kappa * B_h * bh_t = (R^b/R) * (r^b_{t+1} - r^d_t)
```

The corresponding YAML rows are:

```text
line 34: pac*KH*kh = (RK/R)*(rk(+1)-rd)
line 35: pac*BH*bh = (RB/R)*(rb(+1)-rd)
```

Interpretation:

| object | source meaning | YAML witness | status |
| --- | --- | --- | --- |
| `pac` | portfolio adjustment cost curvature `kappa` | line 244 calibration, line 367 prior | source-static mapped |
| `KH`, `BH` | steady-state household capital and bond holdings | lines 213-214; derived from `KH_Y`, `BH_Y` | source-static mapped |
| `kh`, `bh` | log deviations of household holdings | variables line 9; rows 34-35 | source-static mapped |
| `rk(+1)-rd`, `rb(+1)-rd` | excess returns over the deposit/funding rate | rows 34-35; rate rows 47-48 | source-static mapped |

This is enough to specify the direct-holdings rows in a later model-file planning table. It is not
enough to validate the timing convention in an executable solver, because no runtime has been run.

### 3. Market clearing separates total assets from holders

BGS Appendix C.4 states the asset-market clearing identities:

```text
K_t = K_{b,t} + K_{h,t} + K_{cb,t}
B_t = B_{b,t} + B_{h,t} + B_{cb,t}
```

After log-linearization around holder-specific steady-state shares, and using the BGS central-bank
purchase variables, this becomes the YAML market-clearing pair:

```text
line 76: k = KH/K*kh + KB/K*kb + eps_qe_k
line 77: b = BH/B*bh + BB/B*bb + eps_qe_b
```

Interpretation:

| object | source meaning | YAML witness | status |
| --- | --- | --- | --- |
| `k`, `b` | total capital and total bond stock deviations | lines 76-77 | total stock, not bank holdings |
| `kb`, `bb` | bank-held capital and bond positions | lines 56, 66, 76-77 | bank holding stock |
| `kh`, `bh` | household-held capital and bond positions | lines 34-35, 76-77 | household holding stock |
| `eps_qe_k`, `eps_qe_b` | central-bank capital and bond purchase quantities | lines 76-77, 131-132, 140-141 | QE purchase residuals/static witness |
| `KH/K`, `KB/K`, `BH/B`, `BB/B` | steady-state holder shares | calibration lines 187-190, 209-214 | source-static mapped |

This mapping also explains why YAML line 68 is a real hazard. Line 68 uses total `k(-1), b(-1)` for
new-bankers starting net worth, while BGS C.25/C.77 refer to banking-sector holdings. Since lines
76-77 explicitly separate total from bank-held quantities, `k` and `kb` are not interchangeable.

### 4. QE observable scaling is downstream of market clearing

BGS C.82-C.85 define central-bank capital and bond purchases as residuals from total market clearing
and then express them relative to annualized GDP. The YAML witness is:

```text
line 131: eps_qe_b_GDP = QB*B_Y/4*eps_qe_b
line 132: eps_qe_k_GDP = K_Y/4*eps_qe_k
line 154: CB_Bonds_10Y = eps_qe_b_GDP
line 156: CB_Loans = eps_qe_k_GDP
```

For the present block, this is enough to say that rows 76-77 feed the QE observables. It is not
enough to validate the measurement layer or posterior replication. It also does not close the
separate `cbl` liquidity-scaling blocker.

## Row-Level Model-Planning Verdict

| row family | source anchors | YAML target | planning verdict |
| --- | --- | --- | --- |
| household capital direct holding | GK2013 eq. (23); BGS C.2 and C.55 | line 34 | `SPECIFIABLE_STATIC_SOURCE_LED` |
| household bond direct holding | GK2013 eq. (23); BGS C.2 and C.56 | line 35 | `SPECIFIABLE_STATIC_SOURCE_LED` |
| capital market clearing | GK2013 eqs. (24)-(25); BGS C.50 and C.82 | line 76 | `SPECIFIABLE_STATIC_SOURCE_LED` |
| bond market clearing | GK2013 eqs. (24)-(25); BGS C.51 and C.83 | line 77 | `SPECIFIABLE_STATIC_SOURCE_LED` |
| QE-to-GDP observables | BGS C.84-C.85 | lines 131-132, 154, 156 | `STATIC_MAPPING_ONLY_NO_EMPIRICAL_CLAIM` |

## Binary Verdict

```text
MS00C3I_LOCAL_PASS_DIRECT_HOLDINGS_ROWS_SPECIFIABLE_STATIC_SOURCE_LED
```

Reason:

```text
The source path from GK2013 direct household holdings to BGS C.2/C.50-C.56/C.82-C.85 is coherent
enough to specify YAML rows 33-35 and 75-77 later in a row-level model-file plan. This closes
`BLOCK-HH-DIRECT` as a source-static planning blocker.
```

Still blocked:

```text
BLOCK-L64-C75
BLOCK-LIQ-SCALE
BLOCK-METHOD-OBC
BLOCK-RUNTIME
```

## Non-Claims

```text
NO_SINGLETON_BGS_MODEL
NO_CORRECTED_BGS_MODEL
NO_EXECUTABLE_BGS_MOD
NO_DYNARE_RUNTIME_VALIDATION
NO_PYDSGE_RUNTIME_VALIDATION
NO_EMPIRICAL_REPLICATION
NO_THESIS_PROGRESS_OR_FINAL_PDF_CLAIM
NO_YAML_EDIT_AUTHORIZED
```
