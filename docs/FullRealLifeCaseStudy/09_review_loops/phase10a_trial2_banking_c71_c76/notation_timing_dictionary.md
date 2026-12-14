# Trial-2 Banking C.71/C.76 Notation And Timing Dictionary

Date: 2026-05-17
Target class: `chapter_package_candidate`

## Conventions

This dictionary is local to the banking candidate-world package. It records the notation needed to
derive and compare C.69-C.77. It is not a full BGS notation dictionary and does not establish a
global state-space ordering.

## Core Objects

| Symbol | Local meaning | Timing/status | Witnesses |
| --- | --- | --- | --- |
| `Q_t K_{b,t}` | value of bank-held capital claims | current balance-sheet asset in C.22/C.27/C.31; lagged value enters C.76 | `W-PDF-BANK-49`, `W-PDF-BANK-50`, `W-YAML-C71`, `W-YAML-C76` |
| `Q_t^b B_{b,t}` | value of bank-held government bonds | current balance-sheet asset in C.22/C.27/C.31; lagged value enters C.76 | same |
| `N_t` | aggregate bank net worth | current object in incentive constraint; lagged object in old-banker law | `W-PDF-BANK-49`, `W-YAML-C71`, `W-YAML-C76` |
| `D_t` | bank deposits | determined by balance sheet; repayment term uses `R^d_{t-1}D_{t-1}` | `W-PDF-BANK-49`, `W-YAML-C76` |
| `L_t^q` / `cbl` | central-bank liquidity | paper says zero steady state, so C.71 uses absolute deviations; C.76 uses lagged repayment/relaxation term | `W-PDF-BANK-56`, `W-YAML-C71`, `W-YAML-C76` |
| `lambda_{k,t}` / `lamb_k` | divertibility of capital assets | current shock in C.69/C.71 | `W-PDF-BANK-50`, `W-YAML-C69`, `W-YAML-C71` |
| `lambda_b` / `lamb_b` | divertibility of government bonds | steady object in C.70/C.71 | `W-PDF-BANK-50`, `W-YAML-C70`, `W-YAML-C71` |
| `nu_{k,t}`, `nu_{b,t}`, `nu_{n,t}` | value-function coefficients | current coefficient deviations in C.69-C.74 | `W-PDF-BANK-50`, `W-YAML-C69`-`W-YAML-C74` |
| `mu_t` | multiplier on incentive constraint | current static variable in C.69 and C.75 | `W-PDF-BANK-56`, `W-YAML-C69`, `W-YAML-C75` |
| `Omega_t` / `omeg` | banker stochastic discount factor object | C.75 uses lagged deposit-rate component and current banker-value terms; C.72-C.74 use expected future `omeg` | `W-PDF-BANK-57`, `W-YAML-C72`-`W-YAML-C75` |
| `R^k_t`, `R^b_t` / `rk`, `rb` | realized asset returns | current realized returns in C.76 from assets chosen at `t-1`; expected future in C.72-C.73 | `W-PDF-BANK-57`, `W-YAML-C72`, `W-YAML-C73`, `W-YAML-C76` |
| `R^d_{t-1}` / `rd(-1)` | deposit repayment return | lagged repayment term in C.75 and C.76 | `W-PDF-BANK-57`, `W-YAML-C75`, `W-YAML-C76` |
| `theta` | banker survival probability | old-banker net-worth law multiplier | `W-PDF-BANK-49`, `W-PDF-BANK-57`, `W-YAML-C76` |
| `gamma` | gross trend growth normalization | divisor for old/new banker laws in normalized variables | `W-PDF-BANK-57`, `W-YAML-C76`, `W-YAML-C77` |
| `omega` | entry share for new bankers | C.25/C.77 new-banker law | `W-PDF-BANK-49`, `W-PDF-BANK-57`, `W-YAML-C77` |

## Timing Conventions By Equation

| Equation | Local timing reading | Status |
| --- | --- | --- |
| C.69 | static relation between multiplier, capital shadow value, and capital divertibility shock | `source_witnessed` |
| C.70 | static relation between bond and capital shadow values | `source_witnessed` |
| C.71 | static linearized incentive-constraint FOC; current asset values, current net worth, current CBL absolute deviation | `locally_derived_under_assumptions` |
| C.72-C.73 | current value coefficients equal discounted expected future excess-return objects | `source_witnessed_surrounding_closure` |
| C.74 | net-worth value coefficient equals expected future banker SDF plus current deposit return | `source_witnessed_surrounding_closure` |
| C.75 | banker SDF branch: YAML/primitive has `-rd(-1)`; rendered paper crop appears to show `+rd_{t-1}` | `branch_node` |
| C.76 | old-banker net worth uses current realized asset returns on lagged positions, lagged asset prices/quantities, lagged liquidity, lagged deposits, and lagged net worth | `locally_derived_under_assumptions` |
| C.77 | new-banker startup net worth uses lagged asset values; paper uses bank-held assets while YAML uses aggregates | `branch_node` |

## Normalization Nodes

| Node | Assumption | Consequence |
| --- | --- | --- |
| `BANK-NORM-Y` | `KB_Y`, `BB_Y`, `N_Y`, and `D_Y` are output-normalized steady-state values | maps paper level derivations to YAML coefficients |
| `BANK-NORM-GAMMA` | normalized net-worth laws divide lagged balance-sheet stocks by current trend growth `gamma` | explains `theta/gamma` and `omega/gamma` factors in C.76/C.77 |
| `BANK-CBL-ZERO-SS` | central-bank liquidity has zero steady state | C.71 `cbl` is an absolute deviation, not a log deviation |
| `BANK-CBL-OUTPUT-SCALE` | `cbl` in C.76 enters as liquidity divided by output `Y` | yields `(R-RCBL)/Y*cbl(-1)` in YAML |
| `BANK-RETURNS-LOGDEV` | `rk`, `rb`, `rd` are first-order return deviations | supports linear return terms in C.72-C.76 |

## Branch Nodes Still Open

| Node | Competing readings | Current status |
| --- | --- | --- |
| `BANK-C75-SIGN` | paper-rendered positive sign; YAML/primitive negative sign | negative sign is primitive-dominant, final paper-error claim blocked |
| `BANK-C77-ASSET-BASE` | paper bank-held `kb,bb`; YAML aggregate `k,b`; market-clearing substituted world | paper-bank-held and YAML-aggregate are not generically equivalent; both remain candidate worlds |
| `BANK-C71-CBL-SCALE` | CBL as absolute liquidity deviation; CBL as output-normalized variable; CBL as pydsge/YAML data variable | local derivation supports absolute-deviation C.71 but global scale remains review debt |
| `BANK-C76-TIMING` | current realized returns with lagged stocks; alternative all-lagged or all-current timing | rendered/YAML/diagnostic branches support current realized returns on lagged stocks |

## Forbidden Shortcuts

- Do not infer `k=kb` or `b=bb` without explicitly imposing household/QE restrictions.
- Do not infer C.75 final typo status from the SDF sign proof alone.
- Do not infer C.76 global state-space readiness from the local balance-sheet derivation.
- Do not collapse CBL absolute-deviation and output-normalized conventions without a scale map.
