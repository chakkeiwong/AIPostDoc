# BGS Derivation Ladder

Date started: 2026-06-16

Purpose: for each BGS Appendix C row, record the derivation path from best
predecessor/source equations to the BGS target row, including notation
harmonization and stuck points. This is the ladder that must exist before
branch-node expansion or model-file debugging.

## Ladder Columns

```text
BGS row id
best predecessor/source row(s)
notation harmonization
BGS delta
derivation path
stuck point / branch node
current TeX coverage
next action
```

## Initial Ladder Slice: BGS C.22-C.51

| BGS row | best predecessor/source row(s) | notation harmonization | BGS delta | derivation path | stuck point / branch node | current TeX coverage | next action |
| --- | --- | --- | --- | --- | --- | --- | --- |
| C.22 | GK2013 bank balance sheet; BGS C.22 | GK private securities become `K_b`; GK long bonds become `B_b`; add `L^q` | liquidity enters bank funding side | Start from bank assets = net worth + deposits; add central-bank liquidity as additional funding support | sign/log convention only if implementation differs | covered | Keep as foundation row. |
| C.23 | GK banker terminal-value recursion; BGS C.23 | household multiplier `Lambda_t`; survival probability `theta` | same recursive banker objective with BGS assets downstream | Survival lottery gives Bellman recursion for terminal wealth | timing of `Lambda_{t+1}/Lambda_t` matters for C.34/C.75 | partial | Add same-TeX display near C.34 later. |
| C.24 | GK net-worth law; BGS C.24 | add bond return and liquidity repayment | surviving-bank retained earnings include capital, bonds, deposits, liquidity | Substitute asset returns and liability costs into surviving-bank net worth | deposit timing/liquidity repayment sign affects C.76 | covered | Keep linked to C.76. |
| C.25 | GK new banker startup asset share; BGS C.25 | asset base is bank-held `QK_b+Q^bB_b` | BGS includes bond holdings in startup base | New entrants receive fraction `omega` of last-period bank asset holdings | L68-A bank-held vs L68-B total-stock branch | covered | Create per-node derivation. |
| C.26 | GK aggregation; BGS C.26 | aggregate `N=N_e+N_n` | none except BGS variables | Sum surviving and entering banker net worth | depends on C.25 branch | covered | Keep as identity. |
| C.27 | GK incentive constraint; BGS C.27 | `theta`/divertibility becomes `lambda_k`, `lambda_b`; liquidity coefficient added | liquidity subtracts from divertible value | continuation value >= divertible assets minus liquidity support | liquidity coefficient notation `lambda_cbl` vs `lambda_L` | covered | Harmonize notation against code/source. |
| C.28-C.33 | GK value guess and FOC solution; BGS C.28-C.33 | coefficients `nu_k,nu_b,nu_n,nu_L`; multiplier `mu` | liquidity coefficient and bond asset included | Guess value function, impose incentive constraint, derive FOCs, solve capital demand, substitute into value | source prose typo `nu_d`/`nu_n`; denominator typo in extract | covered | Typos logged; no branch unless code follows typo. |
| C.34-C.38 | GK/BGS Bellman verification; BGS C.34-C.38 | intermediary SDF `Omega`; shadow values of capital/bond/net-worth/liquidity | liquidity shadow value and BGS SDF timing | Substitute reduced value into Bellman, match coefficients | C.34 timing feeds C.75 sign/timing ambiguity; C.38 later omitted from equilibrium dynamics | partial/covered mix | Same-TeX tightening for C.23/C.34/C.38. |
| C.39-C.40 | SW Taylor rule; GI/Boehl ZLB method; BGS C.39-C.40 | notional `R^s`; actual `R^n`; gross-to-net log conversion | spread response and lower-bound operator | Take log of notional Taylor rule; actual rate is max lower bound; OBC selector uses notional path | exact output-gap growth notation; code/YAML comparison needed | covered | Compare to YAML/code later. |
| C.41 | BGS liquidity process; C.27 liquidity term | observed `tilde L=L^q/(PY)` vs level `L^q` | exogenous liquidity policy tool relaxes bank constraint | GDP-scaled process maps to level liquidity in bank balance sheet | source says logs, but zero steady state implies absolute deviation in linear block | covered with warning | Branch/notation node needed. |
| C.42-C.43 | BGS QE purchase processes | GDP-scaled purchase observables | AR(2) exogenous QE tools | process rows define paths for capital and bond purchases | no current branch | covered | Link to C.82-C.85. |
| C.44-C.46 | SW/fiscal spending and tax closure | government spending and tax notation | fiscal block used to close bond budget | spending process plus debt-sensitive taxes feed government budget | not central unless observables or fiscal row branch | source_row/partial | Keep sidecar unless needed in TeX. |
| C.47-C.48 | GK/BGS long bond return and government budget | long-bond price `Q^b`, return `R^b`, debt `B` | long-bond accounting in BGS fiscal block | linearize return formula and government budget | coefficient naming in C.47/C.79 extraction (`kappa_b` vs `kappa_tau`) | covered | Compare rendered source/code before model-file use. |
| C.49-C.51 | SW resource constraint; BGS asset clearing | total `K,B` vs bank/household/central-bank holdings | explicit central-bank holdings in market clearing | resource constraint plus asset-clearing identities derive purchase residuals | guards L68 total-vs-bank branch | covered | Keep as branch guard. |

## Ladder Slice: BGS C.52-C.68

| BGS row | best predecessor/source row(s) | notation harmonization | BGS delta | derivation path | stuck point / branch node | current TeX coverage | next action |
| --- | --- | --- | --- | --- | --- | --- | --- |
| C.52 | SW2007 eq. (2); SW appendix consumption and bond FOCs; Pfeifer `SWMOD-SEQ-019`; BGS C.52 | SW `lambda/gamma` becomes BGS `h/gamma`; SW policy/risk-premium term becomes BGS `r^n_t-E_t pi_{t+1}+v_{u,t}` via C.53-C.54 | mostly inherited SW habit Euler with BGS deposit/policy notation | Derive marginal utility with habit, combine with bond FOC, substitute deposit and Fisher rows | risk-premium scaling bridge across SW paper, Pfeifer code, and BGS notation | covered | Add compact same-TeX substitution/scaling note for C.52-C.54. |
| C.53 | SW risk-premium/deposit wedge support; BGS C.53 | `r^d_t` is the household/intermediary deposit rate; `rr_t` is real safe rate; `v_{u,t}` is the wedge | BGS separates the deposit wedge from the Fisher equation | Start from deposit return equal real safe return plus wedge; use as one piece of C.52 substitution | scaling/timing of `v_u` relative to SW `epsilon^b` and Pfeifer `b` | covered | Preserve as notation bridge; no runtime use before scaling contract. |
| C.54 | SW ex ante real-rate term; Fisher equation; BGS C.54 | `rr_t=r^n_t-E_t pi_{t+1}` where `r^n_t` is nominal policy/notional rate | BGS makes the Fisher relation explicit before substituting into C.52 | Substitute C.54 into C.53, then into C.52 | no standalone branch; shares C.52-C.53 scaling risk | covered | Add compact same-TeX C.52-C.54 substitution note. |
| C.55 | GK direct household capital holdings; BGS level direct-holding FOC; BGS C.55 | GK direct private securities become BGS `K_h`; transaction-cost slope `kappa K_h`; spread uses `R^k/R` | true BGS capital-portfolio delta over SW | Differentiate direct capital-holding budget cost, divide by deposit FOC, linearize around zero marginal transaction cost | direct-holding expectation/timing and stock/log normalization | covered | Create per-node derivation or same-TeX tightening before model-file work. |
| C.56 | GK direct household bond holdings; BGS level direct-holding FOC; BGS C.56 | GK direct long-bond holdings become BGS `B_h`; transaction-cost slope `kappa B_h`; spread uses `R^b/R` | true BGS bond-portfolio delta over SW | Same derivation as C.55 with long-bond payoff in place of capital payoff | direct-holding normalization plus inherited long-bond coefficient issue from C.47/C.79 | covered | Keep paired with C.55 and C.47/C.79 before model-file work. |
| C.57 | SW wage markup/MRS eq. (12); SW appendix labor FOC; BGS C.57 | BGS `w^h_t` is efficient/no-union wage; habit notation uses `h gamma` convention | inherited SW MRS row used as input to BGS wage Phillips curve | Divide labor FOC by consumption FOC, log-linearize MRS, name result `w^h_t` | effective notation mismatch only; no branch | partial/covered | Add explicit C.57-to-C.68 cross-reference in TeX. |
| C.58 | SW investment Euler eq. (3); SW appendix investment FOC; Pfeifer `SWMOD-SEQ-017`; BGS C.58 | growth-adjusted `beta gamma^(1-sigma_c)` is compressed into BGS `beta`; `q_t` becomes `q^k_t` | inherited SW investment adjustment equation | Linearize adjustment-cost FOC, collect lag/lead investment and q coefficient | no standalone branch; shock normalization feeds C.59 | covered | Keep as inherited SW row. |
| C.59 | SW capital law eq. (8); SW appendix capital law; Pfeifer `SWMOD-SEQ-032`; BGS C.59/YAML | BGS writes hatted investment and shock `v_i`; factor `(1+beta)gamma^2S''` depends on shock normalization | BGS adopts factor branch; Pfeifer code omits factor comparator | Start from primitive capital law; distinguish primitive investment-efficiency shock from divided investment-Euler shock; derive coefficient | `STUCK-EQ8-CAPITAL-SHOCK-NORMALIZATION` / EQ8-A vs EQ8-B | covered with branch | Write per-node derivation ledger entry before any model authoring. |
| C.60 | SW price markup/marginal-cost eq. (9); firm cost FOCs; BGS C.60 | SW `mu^p=-mc` relation becomes BGS direct `mc_t=w_t-z_t+alpha(l_t-k_t)` | inherited SW marginal cost row | Divide firm FOCs; express real marginal cost as wage minus technology plus capital-labor term | no branch | covered | Keep as C.67 input. |
| C.61 | SW rental-rate/capital-labor relation eq. (11); firm cost FOCs; BGS C.61 | BGS writes `mpk_t=w_t-k_t+l_t`; SW distinguishes effective capital services | inherited cost-minimization object but source-compressed in BGS | From firm capital/labor FOCs derive marginal product/rental relation and map to `mpk` | `STUCK-EFFECTIVE-CAPITAL-NOTATION`: installed vs effective `k_t` in C.61/C.63/C.65 | partial | Add notation node/TeX repair. |
| C.62 | SW q arbitrage eq. (4); SW appendix capital Euler; GK/BGS risky capital return notation; BGS C.62 | BGS row uses realized/expected return notation `R^k r^k_t`, resale term `q_t-q_{t-1}`, and payoff `MC^*MPK(...)` | explicit BGS exception to SW inheritance | Derive from level gross return on capital claim: rental/marginal-product payoff plus undepreciated resale value, then linearize | `STUCK-C62-CAPITAL-RETURN-DERIVATION`: timing, scale, and q-index need full source-led derivation | partial | Create per-node derivation before treating capital return row as model-ready. |
| C.63 | SW capital services eq. (6); BGS C.63 | SW utilization `z_t` becomes BGS `u_t`; BGS uses `k_t` in both installed/services contexts | inherited SW effective-capital-services row with notation change | Effective capital services equal lagged installed capital plus utilization | same effective-capital notation stuck point as C.61/C.65 | covered/partial | Tie C.63 to C.61 notation repair. |
| C.64 | SW utilization eq. (7); SW appendix utilization FOC; BGS C.64 | BGS maps SW rental rate/utilization relation to `mpk_t` and `u_t` | inherited SW utilization row with BGS marginal-product notation | Utilization FOC maps marginal utilization cost to rental/marginal product, giving `(1-psi)/psi` coefficient | depends on C.61 `mpk_t` mapping | covered | Tie C.64 to C.61/C.63 notation repair. |
| C.65 | SW production eq. (5); BGS C.65 | SW `phi_p`/fixed cost becomes BGS `Phi`; BGS `k_t` should denote effective capital services in production | inherited SW production row | Log-linearize fixed-cost Cobb-Douglas production in effective capital, labor, and technology | effective-capital notation in C.65 | covered | Add notation note linking C.65 `k_t` to C.63. |
| C.66 | SW resource constraint eq. (1); BGS C.49/C.66 | spending/investment/utilization shares use BGS notation `G/Y`, `C/Y`, `I/Y`, `R^kK/Y` | inherited SW accounting row | Divide resource constraint by steady-state output and log-linearize absorption terms | no branch | covered | Keep; C.66 also links back to C.49. |
| C.67 | SW price Phillips eq. (10); reset-price and price-index derivation; BGS C.67 | BGS substitutes marginal-cost expression directly into Phillips curve | inherited SW Calvo/Kimball row | Reset-price recursion plus price-index law, collect current inflation, substitute `mc` | no branch | covered | Current Round 2/R TeX is adequate for sidecar gate. |
| C.68 | SW wage markup eq. (12), wage Phillips eq. (13); wage-index derivation; BGS C.68 | BGS uses efficient-wage gap `w^h_t-w_t` instead of `-mu^w_t`; growth-adjusted beta compressed | inherited SW Calvo/Kimball wage row with BGS `w^h` notation | Nominal wage-index closure -> real wage collection -> substitute efficient-wage gap | no branch, but C.57 bridge must be visible | covered | Add C.57 cross-reference in future TeX repair. |

## Ladder Slice: BGS C.69-C.96

| BGS row | best predecessor/source row(s) | notation harmonization | BGS delta | derivation path | stuck point / branch node | current TeX coverage | next action |
| --- | --- | --- | --- | --- | --- | --- | --- |
| C.69 | BGS C.29 level FOC; GK asset FOC | hatted shadow values use source scaling; `lambda_k` time-varying | capital FOC linearized with time-varying divertibility | Log-differentiate `nu_k=lambda_k mu/(1+mu)` and use steady-state identity | no standalone branch | covered | Keep as C.71/C.72 anchor. |
| C.70 | BGS C.30 level FOC | `lambda_b` constant; bond shadow tied to capital shadow net of `lambda_k` | bond FOC linearized as relative shadow value condition | Log-differentiate capital and bond FOCs and subtract | no standalone branch | covered | Keep as C.73 anchor. |
| C.71 | BGS C.31-C.32, C.27, C.33 | `L^q_t` absolute deviation; hatted shadow-value scaling local to source | BGS liquidity and bond extension of GK leverage/capital-demand row | Product-rule linearization of safe asset wedge, bond term, liquidity term, net-worth term | `STUCK-LIQ-LEVEL-LOG`; shadow scaling notation risk | covered | Add compact Round 6 reminder tying C.71 to C.81/C.96. |
| C.72 | BGS C.35; GK capital shadow value | `Omega` intermediary SDF; return `r^k_{t+1}` uses C.62 convention | capital excess return valued by bank SDF | Product-rule linearization of `nu_k=beta E Omega(R^k-R^d)` | depends on `STUCK-SDF-TIMING` and C.62 return timing | covered | Keep tied to C.75/C.62. |
| C.73 | BGS C.36; GK bond shadow value | bond return `r^b_{t+1}` and price `q^b` | long-bond excess return valued by bank SDF | Product-rule linearization of `nu_b=beta E Omega(R^b-R^d)` | depends on C.75 and `STUCK-BOND-COEFF` | covered | Keep tied to C.79. |
| C.74 | BGS C.37 | net-worth shadow normalized by steady-state `beta Omega R^d` | safe net-worth value row | Product-rule linearization of `nu_n=beta E Omega R^d` | depends on deposit timing in C.75 | covered | Keep tied to C.75. |
| C.75 | BGS C.34 and printed C.75 | `Omega_t=M_t H_t`; deposit return may be dated `t` or `t-1`; sign depends on log SDF convention | intermediary SDF row for bank value | Product-rule linearization splits household SDF movement from continuing-bank net-worth value | `STUCK-SDF-TIMING`: printed-positive vs standard log-discounting sign/timing | covered with branch | Do not resolve without source/code witness; keep branch rows. |
| C.76 | BGS C.24-C.26 | surviving-bank row plus new-bank row; balanced-growth/survival factor `gamma theta` | aggregate bank net-worth transition | Substitute lagged balance sheet into surviving-bank retained earnings; add C.77 new-bank term | depends on C.75 timing and C.77 asset-base branch | covered | Keep as financial transition anchor. |
| C.77 | BGS C.25 | bank-held asset bases `K_b,Q^bB_b`; comparator may use total stocks | BGS new-bank startup row | Linearize new-bank startup transfer from lagged bank-held assets | `STUCK-L68-ASSET-BASE` | covered with branch | Preserve L68-A/L68-B branches. |
| C.78 | BGS C.46/C.48 | long-bond stock/value notation; tax feedback `kappa_tau` | fiscal row closes public debt | Linearize government budget with inherited bond payoff and tax rule | no branch except coefficient/timing convention | covered | Keep as accounting row. |
| C.79 | BGS C.47 | level coefficient `kappa_b`; extracted linear row `kappa_tau` | long-bond return/price row | Linearize coupon-price formula around steady state | `STUCK-BOND-COEFF`: coefficient naming conflict | covered with warning | Compare rendered source/code before model-file use. |
| C.80 | BGS C.39-C.40; GI/Boehl OBC | actual rate `r^n`, shadow/notional `r^s` | ZLB lower-bound operator | Max row plus OBC selector/spell logic | max row alone not sufficient | covered | Keep as OBC bridge. |
| C.81 | BGS C.41 | `tilde L=L^q/(PY)` observable/process; `L^q` level in bank equations | liquidity policy process | AR(1) process for GDP-scaled liquidity; translate to level only through measurement bridge | `STUCK-LIQ-LEVEL-LOG` | covered | Add compact link to C.71/C.96. |
| C.82 | BGS C.50 | total capital residual minus bank/household holdings | central-bank capital-purchase quantity identity | Linearize asset clearing and solve residual | no branch; guard against total/bank-held confusion | covered | Keep as purchase identity. |
| C.83 | BGS C.51 | total bond residual minus bank/household holdings | central-bank bond-purchase quantity identity | Linearize asset clearing and solve residual | no branch; guard against total/bank-held confusion | covered | Keep as purchase identity. |
| C.84 | BGS C.42/C.82 | `tilde K_cb` GDP-scaled observable | capital-purchase observable | Multiply residual purchase share by `QK/(4Y)` | measurement only | covered | Keep measurement boundary. |
| C.85 | BGS C.43/C.83 | `tilde B_cb` GDP-scaled observable | bond-purchase observable | Multiply residual purchase share by `Q^bB/(4Y)` | measurement only | covered | Keep measurement boundary. |
| C.86 | SW risk-premium process and BGS C.52-C.54 | `v_u` in BGS wedge units | inherited/renamed risk-premium shock | AR(1) process | `STUCK-BGS-DEPOSIT-RISKPREMIUM-SCALING` | partial | Keep tied to Round 5 scaling note. |
| C.87 | SW TFP shock | BGS `z_t` technology | inherited TFP shock | AR(1) process | no branch | partial | Keep sidecar unless shock chapter expanded. |
| C.88 | SW spending process | spending shock includes productivity feedback | inherited spending shock | AR(1) plus `rho_gz z_t` feedback | no branch | partial | Keep sidecar unless shock chapter expanded. |
| C.89 | SW/BGS policy shock | `v_r` notional-rule shock | inherited/renamed monetary shock | AR(1) process | no branch | partial | Keep tied to C.39/C.80. |
| C.90 | SW investment shock | `v_i` investment shock | inherited investment shock | AR(1) process | tied to EQ8 normalization | partial | Keep tied to C.59. |
| C.91 | SW price markup shock | ARMA notation | inherited price-markup shock | ARMA(1,1) process | no branch | partial | Keep sidecar. |
| C.92 | SW wage markup shock | ARMA notation | inherited wage-markup shock | ARMA(1,1) process | no branch | partial | Keep sidecar. |
| C.93 | BGS capital-divertibility shock | `v_lk` / `lambda_k` | BGS financial-friction shock | AR(1) process | no branch, but feeds C.69-C.71 | partial | Link to bank FOC block. |
| C.94 | BGS capital QE process | GDP-scaled `tilde K_cb` | unconventional policy tool | AR(2) process | no branch | covered | Link to C.84. |
| C.95 | BGS bond QE process | GDP-scaled `tilde B_cb` | unconventional policy tool | AR(2) process | no branch | covered | Link to C.85. |
| C.96 | BGS liquidity process | duplicate/final shock list for `tilde L` | unconventional liquidity tool | AR(1) process | same tilde-vs-level liquidity boundary as C.81 | covered | Link to C.81/C.71. |
| external boundary | BGS extract lines 3318-3326 | GitHub/YAML full equations | full flex block, premia, leverage, balance sheet, notional rate, observables, steady state outside Appendix C extract | Round 9 inspected byte-identical stored local/official YAML witnesses and classified the full-system families: flex block/output gap, helper premia/leverage/growth/QE rows, OBC constraint surface, observables, and parafunc normalizations | `BOUNDARY-APPENDIX-C-TO-YAML` narrowed by static witness audit; not executable readiness | covered for static witness-family map | Future candidate-delta contract must explicitly preserve/copy/transform these post-C.96 witness families before runtime interpretation. |

## Current Gate B Verdict

The ladder now has first-pass coverage for C.22-C.96 plus the external
GitHub/YAML boundary. This is not full derivation acceptance: rows marked
partial or branch-sensitive still require per-node derivation or source/code
witness audit before model-file work.
The current largest stuck points are:

```text
C.41 liquidity logs versus zero-steady-state level deviation
C.47/C.79 long-bond coefficient naming/timing
C.25/C.77 bank-held versus total-stock new-bank asset base
C.34/C.75 intermediary SDF timing/sign convention
C.59/EQ8 capital-law investment-shock normalization
C.61/C.63/C.65 effective versus installed capital notation
C.62 BGS capital-return derivation from SW q/GK return objects
C.81/C.96 liquidity process versus C.71 bank-equation liquidity level
Appendix C full-equation boundary to GitHub/YAML narrowed by Round 9 static witness-family audit
```
