# Trial-2 Real-Side C.58-C.68 Notation And Timing Dictionary

Date: 2026-05-17
Target class: `chapter_package_candidate`

## Scope

This dictionary covers the narrow real-side package. It is not a complete BGS notation dictionary.
It records the notation needed to compare C.58-C.68 with YAML and diagnostic branch witnesses.

## Core Variables

| Symbol | Local meaning | Timing/status | Witnesses |
| --- | --- | --- | --- |
| `i_t` | investment deviation | C.58 forward-looking investment relation; C.59 capital accumulation input | `W-PDF-REAL-55`, `W-YAML-REAL-ACTUAL` |
| `q_t` / `q_t^k` | Tobin's q / price of capital claims | current driver in C.58; current and lagged in capital return C.62 | same |
| `k_t` | physical capital | predetermined stock, lagged in effective capital and capital return | `W-PDF-REAL-55`, `W-YAML-REAL-ACTUAL` |
| `keff_t` / `bar k_t` | effective capital services | `keff_t = k_{t-1} + cap_t` | same |
| `u_t` / `cap_t` | utilization deviation | paper `u_t`; YAML `cap`; related to marginal product in C.64 | same |
| `mpk_t` | marginal product of capital | static function of factor prices and utilization; linked to utilization FOC | same |
| `mc_t` | real marginal cost | static factor-cost object | same |
| `y_t` | output | production and resource constraint object | same |
| `w_t` | real wage | marginal cost, marginal product, wage Phillips curve | same |
| `l_t` | labor | production/marginal cost input | same |
| `z_t` | technology | production/marginal cost input and AR(1) process | YAML lines 123 etc. |
| `Pi_t` | inflation | forward/backward-looking price Phillips curve | paper C.67, YAML NK Phillips curve |
| `eps_i`, `eps_p`, `eps_w` | investment, price, wage shocks | source shock processes and wedges | YAML lines 41-45, 123-129 |

## Equation Timing

| Equation | Local timing reading | Status |
| --- | --- | --- |
| C.58 | investment depends on lagged investment, expected future investment, current q, and investment shock | `standard_template_candidate` |
| C.59 | physical capital depends on lagged capital, current investment, and investment shock | `locally_supported_gamma_normalization` |
| C.60 | marginal cost is static in wage, technology, labor, effective capital | `source_aligned` |
| C.61 | marginal product is static in wage, labor, effective capital | `source_aligned` |
| C.62 | real return on capital combines current marginal return, current q, and lagged q | `source_aligned_pending_full_asset_pricing_derivation` |
| C.63 | effective capital uses lagged physical capital plus current utilization | `proved_loglinear_identity` |
| C.64 | utilization FOC maps utilization and marginal product | `candidate_derivation` |
| C.65 | production is static in effective capital, labor, and technology | `proved_cobb_douglas_loglinear_identity` |
| C.66 | resource constraint is static in demand components and utilization cost | `candidate_derivation` |
| C.67 | price Phillips curve uses future inflation, lagged inflation, and marginal-cost driver | `standard_calvo_template_candidate` |
| C.68 | wage Phillips curve uses lagged/future wage and inflation indexation plus wage-markup driver | `standard_calvo_wage_template_candidate` |

## Normalization Nodes

| Node | Meaning | Consequence |
| --- | --- | --- |
| `REAL-BETABAR` | `betabar = beta*gamma^(-sig_c)` | paper/YAML use effective discounting in dynamic equations |
| `REAL-GAMMA-CAPITAL` | capital is normalized by current trend growth | steady investment share coefficient `k_1 = 1-(1-delta)/gamma` |
| `REAL-CAP-U` | YAML `cap` is paper utilization `u_t` | makes C.63/C.64 source-aligned |
| `REAL-KEFF` | `keff` is effective capital services, not physical capital | prevents conflating C.59 and C.63 |
| `REAL-RKKY` | `rkky = MPK*K_Y` | maps utilization-cost resource term to YAML `rkky*cap` |
| `REAL-FLEX-PARALLEL` | flexible-side equations mirror actual-side real-side objects | supports output-gap branch, not full proof |

## Branch Nodes

| Node | Candidate worlds | Current status |
| --- | --- | --- |
| `REAL-C58-INVESTMENT` | standard adjustment-cost FOC; YAML-literal investment Euler; paper-rendered coefficient world | local source alignment; coefficient proof partial |
| `REAL-C59-C64-CAPITAL` | physical capital first; effective capital first; utilization-inverted world | local propositions admitted for simple identities |
| `REAL-C67-CALVO` | standard Calvo price curve; YAML NK curve; paper-rendered coefficient world | survives as citation/proof debt |
| `REAL-C68-WAGE` | standard Calvo wage curve; YAML wage curve; paper-rendered coefficient world | survives as citation/proof debt |
| `REAL-FLEX-BLOCK` | full flexible block; reduced flexible boundary; diagnostic output-gap branch | diagnostic branch survived, not full closure |

## Forbidden Shortcuts

- Do not identify physical capital and effective capital.
- Do not call a source-parity branch a solved real-side model.
- Do not use standard template language to bypass coefficient-level checks.
- Do not admit C.67/C.68 as proved without a dedicated Calvo derivation/citation packet.
