# SW2007 `.mod` To BGS Macro Alignment

Date: 2026-06-07

Purpose:

```text
align the SW2007 executable macro backbone to BGS target rows without promoting the BGS YAML to a baseline
```

## Alignment Matrix

| align_id | macro block | SW source / `.mod` anchor | BGS YAML anchor | inherited core | BGS-specific delta | candidate-model implication |
| --- | --- | --- | --- | --- | --- | --- |
| `SWBGS-MACRO-001` | steady-state composite parameters | `.mod` lines 204-226 | calibration lines 159-165 and below | growth-adjusted discount factor, ratios, steady nominal rate, consumption/investment shares | BGS calibrates extra asset stocks, spreads, long-bond price, QE shares, bank parameters | candidate model needs a calibration interface, not just equation copying |
| `SWBGS-MACRO-002` | marginal cost / markup | SW eq. (9), `.mod` lines 254-255 | lines 14-15 | marginal cost depends on wage, technology, and capital/labor intensity | BGS uses `keff` and technology `z`, with sign/token differences | derive equivalence before using BGS row as a residual test |
| `SWBGS-MACRO-003` | utilization | SW eq. (7), `.mod` lines 256-257 | lines 16-17 and 82-83 | utilization rises with the rental return/marginal product | BGS token is `cap`, not SW `zcap`; bank return may feed this block | direct macro inheritance after notation mapping |
| `SWBGS-MACRO-004` | capital services and marginal product | SW eqs. (6), (11), `.mod` lines 258-261 | lines 18-21 and 84-87 | effective capital uses lagged installed capital plus utilization; marginal product/rental relation closes production side | BGS uses `mpk`, `keff`, and later bank return `rk` | interface must distinguish `mpk` from risky bank asset return |
| `SWBGS-MACRO-005` | investment Euler | SW eq. (3), `.mod` lines 262-263 | lines 22-23 and 88-89 | investment adjustment dynamics with Tobin's q and investment shock | BGS uses `phiss`, `eps_i`, and q linked to bank/asset pricing | direct macro inheritance, with q interface required |
| `SWBGS-MACRO-006` | value of capital / real return | SW eq. (4), `.mod` lines 264-268 | lines 24-25 and 90-91 | q is tied to expected capital return and real rate wedge | BGS writes a return equation with `RK`, `MC`, `MPK`, lagged q, and bank/deposit rates elsewhere | not a direct copy; requires SW-GK return timing contract |
| `SWBGS-MACRO-007` | consumption Euler | SW eq. (2), `.mod` lines 269-273 | lines 26-32 and 92-98 | habit Euler with labor growth and real-rate wedge | BGS splits Ricardian and hand-to-mouth households, then aggregates labor and consumption | BGS household split is a controlled delta, not SW baseline |
| `SWBGS-MACRO-008` | household direct holdings | none in SW macro `.mod` | lines 33-35 | no SW counterpart | BGS adds direct household asset holdings and portfolio adjustment costs | derive from GK/BGS/textbook bridge before candidate search |
| `SWBGS-MACRO-009` | aggregate resource constraint | SW eq. (1), `.mod` lines 274-275 | lines 36-37 and 99-100 | output absorption by consumption, investment, spending, utilization cost | BGS later adds bank/fiscal/QE balance-sheet objects outside the resource row | source-aligned macro row, but extension boundary remains |
| `SWBGS-MACRO-010` | production | SW eq. (5), `.mod` lines 276-277 | lines 38-39 and 101-102 | fixed-cost adjusted Cobb-Douglas production | BGS uses `Phi_p`, `keff`, and technology `z` | direct macro inheritance after notation mapping |
| `SWBGS-MACRO-011` | NK Phillips curve | SW eq. (10), `.mod` lines 278-280 | lines 40-41 | Calvo/Kimball price Phillips curve | BGS compresses coefficient into `kappa` and uses `eps_p` | coefficient definitions must come from SW/Gali/textbook source, not YAML |
| `SWBGS-MACRO-012` | wage Phillips curve | SW eq. (13), `.mod` lines 281-289 | lines 42-43 | wage stickiness, indexation, wage markup/MRS term | BGS uses `wh-w` and H2M/Ricardian wage/MRS definitions | macro inheritance plus BGS household split delta |
| `SWBGS-MACRO-013` | capital accumulation | SW eq. (8), `.mod` lines 312-313; flex lines 250-251 | lines 44-45 and 103-104 | installed capital evolves from lagged capital, investment, and investment shock | BGS includes a `(1+betabar*gamma)` factor that the Pfeifer header says is missing from the SW code implementation | active source/code discrepancy; do not blindly copy SW `.mod` |
| `SWBGS-MACRO-014` | flexible economy / natural output | `.mod` lines 228-251 | lines 79-107 | flexible counterpart computes `yf` and output gap | BGS flex block includes H2M/Ricardian split and risk-premium terms | direct block family, but split-household delta remains |
| `SWBGS-MACRO-015` | output gap | SW Taylor rule and flex block; `.mod` lines 290-293 | line 107 and policy line 139 | policy responds to actual output minus flexible output | BGS notional rate also responds to spreads | direct gap concept, policy extension required |
| `SWBGS-MACRO-016` | shock processes | `.mod` lines 296-313 | lines 122-133 | TFP, spending, price/wage markup, monetary, investment, risk-premium processes | BGS adds QE, liquidity, leverage/incentive shock, and policy purchase processes | macro shock family inherited; QE/liquidity shocks are BGS deltas |
| `SWBGS-MACRO-017` | monetary policy | SW eq. (14), `.mod` lines 290-295 | lines 138-144 | Taylor rule with smoothing, inflation, output-gap level and change | BGS adds spread response, notional/constrained rate split, and ZLB/OBC constraint | method-layer OBC and economic policy block must stay separate |
| `SWBGS-MACRO-018` | observables | SW eq. (15), `.mod` lines 315-329 and `varobs` line 402 | lines 146-157 | seven macro observables match SW-style data mapping | BGS adds QE balance-sheet observables and GZ spread | SW gives macro observation spine only |
| `SWBGS-MACRO-019` | bank block boundary | none in SW | lines 50-68 | no bank intermediary in SW | BGS/GK bank balance sheet, incentive constraint, net worth, and shadow values | next package must derive GK/BGS bank/QE graft |
| `SWBGS-MACRO-020` | fiscal / long-bond / asset-market boundary | SW has simple spending process and government in appendix | lines 70-77 and 131-136 | limited SW fiscal role only | BGS adds long bond pricing, government budget, capital/bond market clearing, QE quantities | use GK/BGS source-led derivation, not SW |

## Main Alignment Lessons

1. The SW2007 `.mod` is the right executable macro-backbone witness for the nonfinancial,
   nominal-rigidity, flexible-output-gap, shock, and seven-observable macro spine.
2. SW2007 is not the right standalone BGS foundation because it has no financial intermediary,
   bank incentive constraint, QE asset purchases, central-bank liquidity injection, long-bond market,
   ZLB/OBC machinery, or BGS expanded observables.
3. The BGS YAML macro block is close enough to be a useful target witness, but it also reveals
   deltas that must be derived before candidate generation: household split, return/rate taxonomy,
   capital accumulation coefficient choice, policy spread response, QE processes, and observables.
4. The SW header's equation (8) warning matters immediately because the BGS YAML capital law uses the
   factor the SW `.mod` warns is absent from the code implementation.

## Boundary Rule

```text
SW2007_MOD_MACRO_BACKBONE_CAN_BE_STUDY_COPIED
GK_BANK_QE_GRAFT_REQUIRED_BEFORE_BGS_CANDIDATE
BGS_YAML_TARGET_ALIGNMENT_DOES_NOT_AUTHORIZE_RUNTIME
CAPITAL_LAW_AND_RISK_PREMIUM_WARNINGS_CARRIED_FORWARD
```

