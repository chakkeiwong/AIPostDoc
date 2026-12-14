# MS04 Source Equation Inventory Delta

Date: 2026-05-31
Micro-step: `MS04 explanatory delta`
Corpus: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/`

## Authority Boundary

```text
Certification scope: MS04 delta local prerequisite only.
Blocked downstream targets: literature-review prose, foundation prose, model reconstruction,
thesis synthesis, Snapshot authorization, benchmark-completion claims, product-capability claims.
Required next frontier: MS05/MS06 explanatory delta and explanatory_derivation_delta_review.
```

This delta extends `source_equation_inventory.md` for the accepted reader-understanding plan. It
does not replace the reviewed 68-row inventory and does not authorize prose or model
reconstruction.

## Delta Metadata

| field | value |
| --- | --- |
| prior MS04 rows | 68 |
| new delta rows | 38 |
| candidate total rows | 106 |
| source basis | `04_text_extracts/gertler_karadi_2013_qe_1_2_3_pdftotext.txt`; `08_foundation_model/ms04_ms06_explanatory_delta_derivation_notes.md` |
| extension boundary | all new rows are primary GK2013 mechanism or closure rows |
| review target | `explanatory_derivation_delta_review` |

## Delta Source Equation Rows

| source_equation_id | source_id | primary_foundation_id | exact_source_location | source_expression_or_claim | project_notation_expression | required_for_foundation | notation_ids | derivation_obligation_id | code_alignment_id_or_certificate | extension_gap_id_if_any |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `SEQ-GK2013-D069` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eq. (9), text extract lines 519-532 | Banker value is expected discounted terminal net worth. | `V_t = E_t sum_{i>=1}(1-sigma)sigma^{i-1} Lambda_{t,t+i} n_{t+i}`. | yes | `NOT-BGS-D104`; `NOT-BGS-015`; `NOT-BGS-026`; `NOT-BGS-029` | `DER-DU-069` | `NO_DIRECT_GK2013_CODE_LOCAL_BGS_STATIC_ALIGNMENT_ONLY` | none |
| `SEQ-GK2013-D070` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eq. (9), text extract lines 519-532 | Exit and survival weights determine payout timing. | `(1-sigma)sigma^{i-1}`. | yes | `NOT-BGS-029`; `NOT-BGS-D104` | `DER-DU-070` | `NO_DIRECT_GK2013_CODE_LOCAL_BGS_STATIC_ALIGNMENT_ONLY` | none |
| `SEQ-GK2013-D071` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 text lines 519-523 | Under frictions, bankers optimally retain earnings until exit. | Retention raises future net worth and relaxes constraints. | yes | `NOT-BGS-026`; `NOT-BGS-028` | `DER-DU-071` | `NO_DIRECT_GK2013_CODE_LOCAL_BGS_STATIC_ALIGNMENT_ONLY` | none |
| `SEQ-GK2013-D072` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eqs. (9)-(10), text lines 565-573 | Depositor participation requires banker value no smaller than divertible assets. | `V_t >= theta Q_ts_t + Delta theta q_tb_t`. | yes | `NOT-BGS-028`; `NOT-BGS-030`; `NOT-BGS-031`; `NOT-BGS-018`; `NOT-BGS-024`; `NOT-BGS-023`; `NOT-BGS-025` | `DER-DU-072` | `ALIGN-003` | none |
| `SEQ-GK2013-D073` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eq. (11), text lines 578-590 | Bank augmented stochastic discount factor. | `tilde Lambda_{t,t+1}=Lambda_{t,t+1}Omega_{t+1}`. | yes | `NOT-BGS-032`; `NOT-BGS-015`; `NOT-BGS-033` | `DER-DU-073` | `ALIGN-009` | none |
| `SEQ-GK2013-D074` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eq. (16), text lines 690-705 | Marginal net-worth value mixes exit value and continuation value. | `Omega_{t+1}=1-sigma+sigma partial V_{t+1}/partial n_{t+1}`. | yes | `NOT-BGS-033`; `NOT-BGS-029`; `NOT-BGS-028`; `NOT-BGS-026` | `DER-DU-074` | `ALIGN-009` | none |
| `SEQ-GK2013-D075` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eq. (16), text lines 690-705 | Marginal value of net worth depends on spreads and leverage. | `partial V_t/partial n_t = E_t tilde Lambda[(R^k-R)phi_t+R]`. | yes | `NOT-BGS-028`; `NOT-BGS-026`; `NOT-BGS-032`; `NOT-BGS-016`; `NOT-BGS-012`; `NOT-BGS-036` | `DER-DU-075` | `ALIGN-009`; `ALIGN-003` | none |
| `SEQ-GK2013-D076` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 text after eq. (16), lines 690-705 | Positive excess returns imply marginal net worth exceeds one. | `partial V_t/partial n_t > 1` when excess returns are positive. | yes | `NOT-BGS-028`; `NOT-BGS-026`; `NOT-BGS-035` | `DER-DU-076` | `ALIGN-009` | none |
| `SEQ-GK2013-D077` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eq. (12), lines 578-620 | Private-security excess-return FOC. | `E_t tilde Lambda(R^k-R)=[lambda/(1+lambda)]theta`. | yes | `NOT-BGS-032`; `NOT-BGS-016`; `NOT-BGS-012`; `NOT-BGS-034`; `NOT-BGS-030` | `DER-DU-077` | `ALIGN-004` | none |
| `SEQ-GK2013-D078` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eq. (13), lines 578-620 | Government-bond excess-return FOC. | `E_t tilde Lambda(R^b-R)=Delta[lambda/(1+lambda)]theta`. | yes | `NOT-BGS-032`; `NOT-BGS-021`; `NOT-BGS-012`; `NOT-BGS-031`; `NOT-BGS-034`; `NOT-BGS-030` | `DER-DU-078` | `ALIGN-005` | none |
| `SEQ-GK2013-D079` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eqs. (12)-(13), (22), lines 871-884 | Relative excess-return relation. | `E_t tilde Lambda(R^b-R)=Delta E_t tilde Lambda(R^k-R)`. | yes | `NOT-BGS-032`; `NOT-BGS-021`; `NOT-BGS-016`; `NOT-BGS-012`; `NOT-BGS-031` | `DER-DU-079` | `ALIGN-005` | none |
| `SEQ-GK2013-D080` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 text lines 620-627 | Slack incentive constraint implies zero discounted excess returns. | `lambda_t=0 => E_t tilde Lambda(R^a-R)=0`. | yes | `NOT-BGS-034`; `NOT-BGS-032`; `NOT-BGS-035` | `DER-DU-080` | `NO_DIRECT_GK2013_CODE_LOCAL_BGS_STATIC_ALIGNMENT_ONLY` | none |
| `SEQ-GK2013-D081` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 text lines 627-641 | Binding incentive constraint generates positive excess returns and higher cost of capital. | `lambda_t>0` raises spreads and depresses investment/activity. | yes | `NOT-BGS-034`; `NOT-BGS-035`; `NOT-BGS-057` | `DER-DU-081` | `ALIGN-004`; `ALIGN-016` | none |
| `SEQ-GK2013-D082` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eq. (14), lines 641-668 | Binding adjusted bank portfolio restriction. | `Q_ts_t+Delta q_tb_t=phi_t n_t`. | yes | `NOT-BGS-018`; `NOT-BGS-024`; `NOT-BGS-031`; `NOT-BGS-023`; `NOT-BGS-025`; `NOT-BGS-036`; `NOT-BGS-026` | `DER-DU-082` | `ALIGN-003` | none |
| `SEQ-GK2013-D083` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eq. (15), lines 660-681 | Maximum adjusted leverage ratio. | `phi_t=E_t tilde Lambda R/[theta-E_t tilde Lambda(R^k-R)]`. | yes | `NOT-BGS-036`; `NOT-BGS-032`; `NOT-BGS-012`; `NOT-BGS-030`; `NOT-BGS-016` | `DER-DU-083` | `ALIGN-003` | none |
| `SEQ-GK2013-D084` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eq. (17), lines 711-724 | Aggregate bank portfolio restriction. | `Q_tS^p_t+Delta q_tB^p_t<=phi_tN_t`. | yes | `NOT-BGS-018`; `NOT-BGS-038`; `NOT-BGS-031`; `NOT-BGS-023`; `NOT-BGS-040`; `NOT-BGS-036`; `NOT-BGS-041` | `DER-DU-084` | `ALIGN-003`; `ALIGN-012` | none |
| `SEQ-GK2013-D085` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eq. (18), lines 729-744 | Aggregate net-worth motion. | Net worth evolves with levered excess returns, safe returns, and entrant transfers. | yes | `NOT-BGS-041`; `NOT-BGS-029`; `NOT-BGS-016`; `NOT-BGS-021`; `NOT-BGS-012`; `NOT-BGS-010` | `DER-DU-085` | `ALIGN-010` | none |
| `SEQ-GK2013-D086` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 text lines 729-744 | Leverage amplifies asset-return effects on net worth. | Higher asset/net-worth ratios magnify `N_t` responses. | yes | `NOT-BGS-041`; `NOT-BGS-036`; `NOT-BGS-035` | `DER-DU-086` | `ALIGN-010` | none |
| `SEQ-GK2013-D087` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eq. (19), lines 754-791 | Central-bank LSAP balance sheet. | `Q_tS^g_t+q_tB^g_t=D^g_t`. | yes | `NOT-BGS-018`; `NOT-BGS-042`; `NOT-BGS-023`; `NOT-BGS-043`; `NOT-BGS-044` | `DER-DU-087` | `ALIGN-012` | none |
| `SEQ-GK2013-D088` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eq. (20), lines 824-842 | Asset supplies equal private plus central-bank holdings. | `S_t=S^p_t+S^g_t`; `B_t=B^p_t+B^g_t`. | yes | `NOT-BGS-037`; `NOT-BGS-038`; `NOT-BGS-042`; `NOT-BGS-039`; `NOT-BGS-040`; `NOT-BGS-043` | `DER-DU-088` | `ALIGN-012` | none |
| `SEQ-GK2013-D089` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eq. (21), lines 824-847 | Purchase-effect inequality. | `Q_tS_t<=phi_tN_t+Q_tS^g_t+Delta(q_tB^g_t-q_tB_t)`. | yes | `NOT-BGS-018`; `NOT-BGS-037`; `NOT-BGS-036`; `NOT-BGS-041`; `NOT-BGS-042`; `NOT-BGS-031`; `NOT-BGS-023`; `NOT-BGS-043`; `NOT-BGS-039` | `DER-DU-089` | `ALIGN-012` | none |
| `SEQ-GK2013-D090` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 text lines 841-873 | If bank constraints are slack, asset purchases are neutral except costs. | Slack case: central bank displaces private intermediation one-for-one. | yes | `NOT-BGS-045`; `NOT-BGS-046`; `NOT-BGS-086` | `DER-DU-090` | `NO_DIRECT_GK2013_CODE_LOCAL_BGS_STATIC_ALIGNMENT_ONLY` | none |
| `SEQ-GK2013-D091` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 text lines 847-873 | If bank constraints bind, purchases raise asset demand, raise `Q_t`, and lower capital excess returns. | Binding case: QE affects real financing conditions. | yes | `NOT-BGS-045`; `NOT-BGS-018`; `NOT-BGS-035`; `NOT-BGS-086` | `DER-DU-091` | `ALIGN-012`; `ALIGN-004` | none |
| `SEQ-GK2013-D092` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 text lines 871-888 and eq. (22) | Bond purchases free less bank capital than private-security purchases by `Delta`. | `Delta` controls asset-type potency. | yes | `NOT-BGS-031`; `NOT-BGS-086`; `NOT-BGS-035` | `DER-DU-092` | `ALIGN-005`; `ALIGN-012` | none |
| `SEQ-GK2013-D093` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 household-holdings budget before eq. (23), lines 930-996 | Household asset holdings have convex transaction costs. | Budget includes `Q_t[S^h_t+kappa(S^h_t-S^h)^2/2]` and bond analog. | yes | `NOT-BGS-048`; `NOT-BGS-049`; `NOT-BGS-050`; `NOT-BGS-018`; `NOT-BGS-023` | `DER-DU-093` | `ALIGN-011`; `ALIGN-013` | none |
| `SEQ-GK2013-D094` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eq. (23), lines 996-1001 | Household private-security demand. | `S^h_t=S^h+E_t Lambda(R^k-R)/kappa`. | yes | `NOT-BGS-048`; `NOT-BGS-015`; `NOT-BGS-016`; `NOT-BGS-012`; `NOT-BGS-050` | `DER-DU-094` | `ALIGN-013` | none |
| `SEQ-GK2013-D095` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eq. (23), lines 996-1001 | Household bond demand. | `B^h_t=B^h+E_t Lambda(R^b-R)/kappa`. | yes | `NOT-BGS-049`; `NOT-BGS-015`; `NOT-BGS-021`; `NOT-BGS-012`; `NOT-BGS-050` | `DER-DU-095` | `ALIGN-013` | none |
| `SEQ-GK2013-D096` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eq. (24), lines 996-1006 | Total markets with household holdings. | `S=S^p+S^h+S^g`; `B=B^p+B^h+B^g`. | yes | `NOT-BGS-037`; `NOT-BGS-038`; `NOT-BGS-048`; `NOT-BGS-042`; `NOT-BGS-039`; `NOT-BGS-040`; `NOT-BGS-049`; `NOT-BGS-043` | `DER-DU-096` | `ALIGN-012` | none |
| `SEQ-GK2013-D097` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eq. (25), lines 1001-1006 | Bank constraint net of household holdings. | `Q_t(S_t-S^h_t)<=phi_tN_t+Q_tS^g_t+Delta q_t[B^g_t-(B_t-B^h_t)]`. | yes | `NOT-BGS-018`; `NOT-BGS-037`; `NOT-BGS-048`; `NOT-BGS-036`; `NOT-BGS-041`; `NOT-BGS-042`; `NOT-BGS-031`; `NOT-BGS-023`; `NOT-BGS-043`; `NOT-BGS-039`; `NOT-BGS-049` | `DER-DU-097` | `ALIGN-012` | none |
| `SEQ-GK2013-D098` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 text lines 1006-1048 | Household arbitrage elasticity controls purchase potency. | `kappa -> 0` neutralizes purchases; `kappa -> infinity` makes household holdings inelastic. | yes | `NOT-BGS-050`; `NOT-BGS-086`; `NOT-BGS-035` | `DER-DU-098` | `ALIGN-013` | none |
| `SEQ-GK2013-D099` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eq. (32), lines 1220-1260 | Capital accumulation with quality shock. | `K_{t+1}=xi_{t+1}[I_t+(1-delta)K_t]`. | yes | `NOT-BGS-054`; `NOT-BGS-019`; `NOT-BGS-057`; `NOT-BGS-020` | `DER-DU-099` | `ALIGN-015` | none |
| `SEQ-GK2013-D100` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eq. (33), lines 1289-1313 | Capital-producer adjustment-cost objective. | Choose `I_t` to maximize discounted `QI-[1+f(I/I_-)]I`. | yes | `NOT-BGS-058`; `NOT-BGS-057`; `NOT-BGS-018`; `NOT-BGS-015` | `DER-DU-100` | `ALIGN-016` | none |
| `SEQ-GK2013-D101` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eq. (34), lines 1313-1352 | Tobin-Q investment FOC. | `Q_t` equals marginal investment cost plus dynamic adjustment terms. | yes | `NOT-BGS-018`; `NOT-BGS-057`; `NOT-BGS-015` | `DER-DU-101` | `ALIGN-016` | none |
| `SEQ-GK2013-D102` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 text after eq. (32), lines 1220-1289 | Private security payoff equals future profits plus leftover capital value. | `R^k` payoff connects capital return to bank asset return. | yes | `NOT-BGS-016`; `NOT-BGS-017`; `NOT-BGS-018`; `NOT-BGS-019`; `NOT-BGS-020` | `DER-DU-102` | `ALIGN-004` | none |
| `SEQ-GK2013-D103` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eqs. (35)-(37), lines 1381-1419 | Retail CES, Calvo reset FOC, and price-index law. | Nominal rigidity closes NK side of benchmark. | yes | `NOT-BGS-059`; `NOT-BGS-060`; `NOT-BGS-061`; `NOT-BGS-022`; `NOT-BGS-056` | `DER-DU-103` | `ALIGN-017` | none |
| `SEQ-GK2013-D104` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eqs. (38)-(40), lines 1427-1451 | Government budget, Taylor rule, Fisher relation. | Fiscal and conventional monetary policy baseline. | yes | `NOT-BGS-062`; `NOT-BGS-011`; `NOT-BGS-064`; `NOT-BGS-065`; `NOT-BGS-066`; `NOT-BGS-012`; `NOT-BGS-022` | `DER-DU-104` | `ALIGN-018`; `ALIGN-019`; `ALIGN-007` | none |
| `SEQ-GK2013-D105` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eqs. (41)-(42), lines 1460-1486 | LSAP rule and resource constraint. | `S^g=phi^sS`, `B^g=phi^bB`, and goods/resource allocation. | yes | `NOT-BGS-042`; `NOT-BGS-043`; `NOT-BGS-067`; `NOT-BGS-068`; `NOT-BGS-037`; `NOT-BGS-039`; `NOT-BGS-052`; `NOT-BGS-002`; `NOT-BGS-057`; `NOT-BGS-062`; `NOT-BGS-069` | `DER-DU-105` | `ALIGN-012`; `ALIGN-020` | none |
| `SEQ-GK2013-D106` | `SRC-BGS-001` | `PF-BGS-001` | GK2013 eqs. (43)-(45), lines 1489-1513 | Private-security supply, fixed bond supply, labor-market clearing. | `S=I+(1-delta)K`, `B=Bbar`, labor demand equals labor supply. | yes | `NOT-BGS-037`; `NOT-BGS-057`; `NOT-BGS-020`; `NOT-BGS-054`; `NOT-BGS-039`; `NOT-BGS-103`; `NOT-BGS-052`; `NOT-BGS-003`; `NOT-BGS-014`; `NOT-BGS-056` | `DER-DU-106` | `ALIGN-012`; `ALIGN-014` | none |

## Delta Verdict

```text
MS04_EXPLANATORY_DELTA_READY_FOR_REVIEW
```
