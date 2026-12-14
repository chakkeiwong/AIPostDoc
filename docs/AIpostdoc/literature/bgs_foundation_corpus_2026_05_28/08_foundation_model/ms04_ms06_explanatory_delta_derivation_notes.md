# MS04-MS06 Explanatory Delta Derivation Notes

Date: 2026-05-31
Corpus: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/`
Delta status: `MS04_MS06_EXPLANATORY_DELTA_CANDIDATE_PENDING_REVIEW`

## Authority Boundary

This artifact expands the source-grounded substrate after the accepted MS06B/MS06C steering
artifacts. It is not thesis prose, foundation prose, model reconstruction, literature-review prose,
Snapshot material, executable validation, benchmark completion, or product-capability evidence.

The purpose is reader-understanding substrate: make the GK2013 bank-QE mechanism teachable before
any downstream prose or model reconstruction.

## Delta Summary

| measure | value |
| --- | ---: |
| prior substrate units | 68 |
| new explanatory delta units | 38 |
| candidate total substrate units | 106 |
| new units from primary GK2013 mechanism/closure | 38 |
| new SW/BGS/method count-building units | 0 |

## Plain-Language Mechanism Target

GK2013 matters for BGS because it explains QE through constrained intermediaries. Banks hold
private securities and long-term government bonds, but their ability to fund those holdings is
limited by an incentive constraint. When the constraint binds, spreads appear and central-bank
asset purchases can affect prices because the central bank is not subject to the same balance-sheet
constraint. Private-security purchases are stronger than government-bond purchases when the
government-bond arbitrage friction is weaker, captured by `Delta`. The macro closure then connects
lower spreads to investment, output, and the policy environment that BGS later enriches with SW
frictions, ZLB/OBC methods, and balance-sheet observables.

## Delta Unit Ledger

| unit_id | source_id | source location | display equation or derivation unit | future explanation role | not-padding verdict |
| --- | --- | --- | --- | --- | --- |
| `DU-069` | `GK2013_IJCB_QE123` | eq. (9), extract lines 519-532 | `V_t = E_t sum_{i>=1} (1-sigma) sigma^{i-1} Lambda_{t,t+i} n_{t+i}` | Banker value is expected terminal wealth, not a generic objective label. | `NOT_PADDING_EXPANDS_SUMMARY_OBLIGATION` |
| `DU-070` | `GK2013_IJCB_QE123` | eq. (9), extract lines 519-532 | `(1-sigma) sigma^{i-1}` separates exit payout probability from continuation survival. | Explains why retained earnings have franchise value while bankers may exit. | `NOT_PADDING_DERIVES_TIMING_ROLE` |
| `DU-071` | `GK2013_IJCB_QE123` | text lines 519-523 and eq. (9) | Retaining earnings is optimal under financial frictions because later net worth relaxes the portfolio constraint. | Connects banker objective to net-worth accumulation. | `NOT_PADDING_CONNECTS_OBJECTIVE_TO_MECHANISM` |
| `DU-072` | `GK2013_IJCB_QE123` | eqs. (9)-(10), extract lines 565-573 | Depositors lend only if `V_t` is at least the divertible asset value. | Bridges banker value to incentive compatibility. | `NOT_PADDING_EXPLAINS_CONSTRAINT_ORIGIN` |
| `DU-073` | `GK2013_IJCB_QE123` | eq. (11), extract lines 578-590 | `tilde Lambda_{t,t+1} = Lambda_{t,t+1} Omega_{t+1}` | Defines the bank-adjusted SDF used in spread FOCs. | `NOT_PADDING_DERIVES_TRANSFORMATION` |
| `DU-074` | `GK2013_IJCB_QE123` | eq. (16), extract lines 690-705 | `Omega_{t+1} = 1 - sigma + sigma partial V_{t+1}/partial n_{t+1}` | Explains why continuation banks value net worth above household value. | `NOT_PADDING_EXPANDS_SUMMARY_OBLIGATION` |
| `DU-075` | `GK2013_IJCB_QE123` | eq. (16), extract lines 690-705 | `partial V_t/partial n_t = E_t tilde Lambda_{t,t+1}[(R^k_{t+1}-R_{t+1}) phi_t + R_{t+1}]` | Shows marginal net worth depends on spreads and leverage. | `NOT_PADDING_EXPLAINS_SHADOW_VALUE` |
| `DU-076` | `GK2013_IJCB_QE123` | text after eq. (16), extract lines 690-705 | If excess returns are positive, `partial V_t/partial n_t > 1`. | Explains why constrained banks treat net worth as scarce. | `NOT_PADDING_SOURCE_GROUNDED_MECHANISM_CLAIM` |
| `DU-077` | `GK2013_IJCB_QE123` | eq. (12), extract lines 578-620 | `E_t tilde Lambda_{t,t+1}(R^k_{t+1}-R_{t+1}) = [lambda_t/(1+lambda_t)] theta` | Private-security spread comes from the incentive multiplier. | `NOT_PADDING_EXPLAINS_SPREAD_ORIGIN` |
| `DU-078` | `GK2013_IJCB_QE123` | eq. (13), extract lines 578-620 | `E_t tilde Lambda_{t,t+1}(R^b_{t+1}-R_{t+1}) = Delta [lambda_t/(1+lambda_t)] theta` | Government-bond spread is scaled by weaker divertibility. | `NOT_PADDING_EXPLAINS_BOND_SPREAD` |
| `DU-079` | `GK2013_IJCB_QE123` | eqs. (12)-(13), eq. (22) | Combining the two FOCs gives `E_t tilde Lambda(R^b-R) = Delta E_t tilde Lambda(R^k-R)`. | Teaches why bond yields move less than private-security yields. | `NOT_PADDING_DERIVES_RELATIVE_QE_EFFECT` |
| `DU-080` | `GK2013_IJCB_QE123` | text lines 620-627 | With `lambda_t = 0`, discounted excess returns are zero and the frictionless arbitrage condition returns. | Establishes the slack-constraint benchmark. | `NOT_PADDING_EXPLAINS_SLACK_CASE` |
| `DU-081` | `GK2013_IJCB_QE123` | text lines 627-641 | With `lambda_t > 0`, excess returns are positive and investment is lower because capital is costly. | Connects binding constraint to real activity. | `NOT_PADDING_EXPLAINS_REAL_EFFECT` |
| `DU-082` | `GK2013_IJCB_QE123` | eq. (14), extract lines 641-668 | `Q_t s_t + Delta q_t b_t = phi_t n_t` when the constraint binds. | Individual adjusted portfolio restriction. | `NOT_PADDING_EXPANDS_LEVERAGE_CONSTRAINT` |
| `DU-083` | `GK2013_IJCB_QE123` | eq. (15), extract lines 660-681 | `phi_t = E_t tilde Lambda R / [theta - E_t tilde Lambda(R^k-R)]` | Shows leverage limit depends on agency friction and excess returns. | `NOT_PADDING_DERIVES_LEVERAGE_LIMIT` |
| `DU-084` | `GK2013_IJCB_QE123` | eq. (17), extract lines 711-724 | `Q_t S^p_t + Delta q_t B^p_t <= phi_t N_t` | Aggregates bank-level restriction into sector-wide balance-sheet capacity. | `NOT_PADDING_DERIVES_AGGREGATION` |
| `DU-085` | `GK2013_IJCB_QE123` | eq. (18), extract lines 729-744 | `N_t = sigma[(R^k_t-R_t)Q_{t-1}S^p_{t-1}/N_{t-1} + (R^b_t-R_t)q_{t-1}B^p_{t-1}/N_{t-1} + R_t]N_{t-1}+X_t` | Net-worth law transmits asset-return shocks into future intermediation. | `NOT_PADDING_EXPLAINS_FINANCIAL_ACCELERATOR` |
| `DU-086` | `GK2013_IJCB_QE123` | text lines 729-744 | Leverage ratios magnify the percentage effect of asset-return variation on bank net worth. | Explains why crises tighten balance-sheet capacity sharply. | `NOT_PADDING_SOURCE_GROUNDED_MECHANISM_CLAIM` |
| `DU-087` | `GK2013_IJCB_QE123` | eq. (19), extract lines 754-791 | `Q_t S^g_t + q_t B^g_t = D^g_t` | Central-bank balance sheet for LSAPs. | `NOT_PADDING_RECONSTRUCTS_POLICY_BLOCK` |
| `DU-088` | `GK2013_IJCB_QE123` | eq. (20), extract lines 824-842 | `S_t = S^p_t + S^g_t`, `B_t = B^p_t + B^g_t` | Asset-market clearing with central-bank holdings. | `NOT_PADDING_RECONSTRUCTS_MARKET_CLEARING` |
| `DU-089` | `GK2013_IJCB_QE123` | eq. (21), extract lines 824-847 | `Q_t S_t <= phi_t N_t + Q_t S^g_t + Delta(q_t B^g_t - q_t B_t)` | Purchase-effect inequality from market clearing plus bank constraint. | `NOT_PADDING_DERIVES_QE_MECHANISM` |
| `DU-090` | `GK2013_IJCB_QE123` | text lines 841-873 | If bank constraints are slack, central-bank purchases are neutral asset swaps except for costs. | Separates neutrality from constrained-QE mechanism. | `NOT_PADDING_EXPLAINS_SLACK_QE_CASE` |
| `DU-091` | `GK2013_IJCB_QE123` | text lines 847-873 | If bank constraints bind, purchases raise net demand for private securities, raise `Q_t`, and lower the excess return on capital. | Answers how an asset purchase affects real financing conditions. | `NOT_PADDING_EXPLAINS_BINDING_QE_CASE` |
| `DU-092` | `GK2013_IJCB_QE123` | text lines 871-888 and eq. (22) | Government-bond purchases free less bank capital than private-security purchases by factor `Delta`. | Explains asset-type potency difference. | `NOT_PADDING_EXPLAINS_DELTA_QE_EFFECT` |
| `DU-093` | `GK2013_IJCB_QE123` | household-holdings budget before eq. (23), extract lines 930-996 | Household security holdings enter the budget with convex transaction costs around `S^h` and `B^h`. | Introduces incomplete household arbitrage. | `NOT_PADDING_EXPANDS_HOUSEHOLD_HOLDINGS` |
| `DU-094` | `GK2013_IJCB_QE123` | eq. (23), extract lines 996-1001 | `S^h_t = S^h + E_t Lambda_{t,t+1}(R^k_{t+1}-R_{t+1})/kappa` | Household private-security demand responds to excess return. | `NOT_PADDING_DERIVES_HOUSEHOLD_PRIVATE_DEMAND` |
| `DU-095` | `GK2013_IJCB_QE123` | eq. (23), extract lines 996-1001 | `B^h_t = B^h + E_t Lambda_{t,t+1}(R^b_{t+1}-R_{t+1})/kappa` | Household bond demand responds to bond excess return. | `NOT_PADDING_DERIVES_HOUSEHOLD_BOND_DEMAND` |
| `DU-096` | `GK2013_IJCB_QE123` | eq. (24), extract lines 996-1006 | `S_t = S^p_t + S^h_t + S^g_t`, `B_t = B^p_t + B^h_t + B^g_t` | Total asset-market clearing when households participate. | `NOT_PADDING_RECONSTRUCTS_GENERAL_MARKETS` |
| `DU-097` | `GK2013_IJCB_QE123` | eq. (25), extract lines 1001-1006 | `Q_t(S_t-S^h_t) <= phi_t N_t + Q_tS^g_t + Delta q_t[B^g_t-(B_t-B^h_t)]` | Bank constraint is on non-household-held securities. | `NOT_PADDING_EXPANDS_SUMMARY_OBLIGATION` |
| `DU-098` | `GK2013_IJCB_QE123` | text lines 1006-1048 | As `kappa -> 0`, household arbitrage offsets purchases; as `kappa -> infinity`, household holdings are inelastic and bank constraints dominate. | Explains limits of the bank-only QE channel. | `NOT_PADDING_EXPLAINS_HOUSEHOLD_ARBITRAGE_LIMIT` |
| `DU-099` | `GK2013_IJCB_QE123` | eq. (32), extract lines 1220-1260 | `K_{t+1}=xi_{t+1}[I_t+(1-delta)K_t]` | Capital accumulation connects finance to productive capacity. | `NOT_PADDING_RECONSTRUCTS_CAPITAL_TIMING` |
| `DU-100` | `GK2013_IJCB_QE123` | eq. (33), extract lines 1289-1313 | Capital producers choose investment to maximize discounted `Q I - [1+f(I/I_{-1})]I`. | Investment adjustment-cost objective before Q FOC. | `NOT_PADDING_EXPANDS_CAPITAL_PRODUCER_OBJECTIVE` |
| `DU-101` | `GK2013_IJCB_QE123` | eq. (34), extract lines 1313-1352 | `Q_t` equals marginal investment cost plus dynamic adjustment terms. | Derives Tobin-Q investment channel. | `NOT_PADDING_EXPANDS_Q_FOC` |
| `DU-102` | `GK2013_IJCB_QE123` | text after eq. (32), extract lines 1220-1289 | Private security payoff equals future profit plus leftover capital value, matching `R^k`. | Links capital producer block back to bank private-security return. | `NOT_PADDING_CONNECTS_REAL_AND_FINANCIAL_BLOCKS` |
| `DU-103` | `GK2013_IJCB_QE123` | eqs. (35)-(37), extract lines 1381-1419 | CES retail demand, Calvo reset-price FOC, and price-index law introduce nominal rigidity. | Explains why the benchmark is DSGE/NK, not only banking partial equilibrium. | `NOT_PADDING_EXPANDS_PRICE_CLOSURE` |
| `DU-104` | `GK2013_IJCB_QE123` | eqs. (38)-(40), extract lines 1427-1451 | Government budget, Taylor rule, and Fisher relation close fiscal and conventional monetary policy. | Defines the normal policy baseline before LSAPs. | `NOT_PADDING_EXPANDS_POLICY_CLOSURE` |
| `DU-105` | `GK2013_IJCB_QE123` | eqs. (41)-(42), extract lines 1460-1486 | `S^g_t=phi^s_tS_t`, `B^g_t=phi^b_tB_t`, and `Y_t=C_t+[1+f(I_t/I_{t-1})]I_t+G+Phi_t`. | LSAP rules and resource cost enter the aggregate allocation. | `NOT_PADDING_EXPANDS_LSAP_RESOURCE_CLOSURE` |
| `DU-106` | `GK2013_IJCB_QE123` | eqs. (43)-(45), extract lines 1489-1513 | `S_t=I_t+(1-delta)K_t`, `B_t=B`, and labor-market clearing pins real-side equilibrium. | Final market-clearing closure for the benchmark. | `NOT_PADDING_EXPANDS_MARKET_CLEARING_CLOSURE` |

## Anti-Padding Verdict

```text
mechanical_row_count_expansion: not_observed
audit_substrate_expanded_without_explanatory_payoff: not_observed
method_rows_substituted_for_primary_mechanism: not_observed
extension_rows_substituted_for_primary_foundation: not_observed
```

The delta adds no SW, BGS, OBC, EnKF, pydsge, posterior, MCMC, HMC, or likelihood rows. All 38 new
units come from GK2013 primary mechanism or minimal closure and are tied to the accepted
reader-understanding questions.
