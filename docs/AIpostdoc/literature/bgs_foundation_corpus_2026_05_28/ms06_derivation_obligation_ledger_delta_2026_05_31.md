# MS06 Derivation Obligation Ledger Delta

Date: 2026-05-31
Micro-step: `MS06 explanatory delta`
Corpus: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/`

## Authority Boundary

```text
Certification scope: MS06 delta local prerequisite only.
Blocked downstream targets: literature-review prose, foundation prose, model reconstruction,
thesis synthesis, Snapshot authorization, executable validation, benchmark-completion claims,
product-capability claims.
Required next frontier: explanatory_derivation_delta_review.
```

This delta adds derivation obligations for 38 source-grounded GK2013 explanatory units. It does not
authorize reader-facing prose. It exists to make the primary benchmark mechanism more teachable and
to support rerunning the foundation substrate block gate.

## Delta Metadata

| field | value |
| --- | --- |
| prior derivation obligations | 68 |
| new derivation obligations | 38 |
| candidate total obligations | 106 |
| MS04 delta basis | `ms04_source_equation_inventory_delta_2026_05_31.md` |
| MS05 delta basis | `ms05_source_grounded_notation_contract_delta_2026_05_31.md` |
| explanatory notes | `08_foundation_model/ms04_ms06_explanatory_delta_derivation_notes.md` |
| extension boundary | all new rows are primary GK2013 mechanism or closure |

## Delta Derivation Obligation Rows

| derivation_obligation_id | source_equation_id | foundation_equation_id | source_unit_id | derivation_type | required_steps | current_status | completed_or_pointer | blocker_if_full_foundation | notation_link_status | code_alignment_or_certificate | anti_padding_verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `DER-DU-069` | `SEQ-GK2013-D069` | `FND-EQ-DU-069` | `DU-069` | `benchmark_primitive` | State banker value recursion and terminal net-worth interpretation. | `derived_for_explanatory_delta` | `ms04_ms06_explanatory_delta_derivation_notes.md` | Needs TeX formatting before prose. | resolved by MS05 delta | no direct GK code | `NOT_PADDING_EXPANDS_SUMMARY_OBLIGATION` |
| `DER-DU-070` | `SEQ-GK2013-D070` | `FND-EQ-DU-070` | `DU-070` | `timing_decomposition` | Explain exit and survival weights in value recursion. | `derived_for_explanatory_delta` | delta notes | Needs prose integration later. | resolved by MS05 delta | no direct GK code | `NOT_PADDING_DERIVES_TIMING_ROLE` |
| `DER-DU-071` | `SEQ-GK2013-D071` | `FND-EQ-DU-071` | `DU-071` | `source_argument` | Explain why retained earnings are valuable under financial frictions. | `source_argument_obligation_recorded` | delta notes | Cite source; do not count as algebra-only derivation. | resolved by MS05 | no direct GK code | `NOT_PADDING_CONNECTS_OBJECTIVE_TO_MECHANISM` |
| `DER-DU-072` | `SEQ-GK2013-D072` | `FND-EQ-DU-072` | `DU-072` | `constraint_or_budget_identity` | Connect banker value to depositor participation/incentive constraint. | `derived_for_explanatory_delta` | delta notes | Needs TeX formatting before prose. | resolved by MS05 | `ALIGN-003` | `NOT_PADDING_EXPLAINS_CONSTRAINT_ORIGIN` |
| `DER-DU-073` | `SEQ-GK2013-D073` | `FND-EQ-DU-073` | `DU-073` | `transformation_or_normalization` | Define bank-adjusted SDF. | `derived_for_explanatory_delta` | delta notes | None for substrate. | resolved by MS05 | `ALIGN-009` | `NOT_PADDING_DERIVES_TRANSFORMATION` |
| `DER-DU-074` | `SEQ-GK2013-D074` | `FND-EQ-DU-074` | `DU-074` | `transformation_or_normalization` | Derive `Omega` as exit/continuation marginal value mixture. | `derived_for_explanatory_delta` | delta notes | Needs TeX formatting before prose. | resolved by MS05 delta | `ALIGN-009` | `NOT_PADDING_EXPANDS_SUMMARY_OBLIGATION` |
| `DER-DU-075` | `SEQ-GK2013-D075` | `FND-EQ-DU-075` | `DU-075` | `transformation_or_normalization` | Link marginal net-worth value to spreads and leverage. | `derived_for_explanatory_delta` | delta notes | Needs explanatory prose later. | resolved by MS05 delta | `ALIGN-009`; `ALIGN-003` | `NOT_PADDING_EXPLAINS_SHADOW_VALUE` |
| `DER-DU-076` | `SEQ-GK2013-D076` | `FND-EQ-DU-076` | `DU-076` | `source_argument` | Record positive-spread implication for marginal value of net worth. | `source_argument_obligation_recorded` | delta notes | Cite source; do not count as algebra-only derivation. | resolved by MS05 delta | `ALIGN-009` | `NOT_PADDING_SOURCE_GROUNDED_MECHANISM_CLAIM` |
| `DER-DU-077` | `SEQ-GK2013-D077` | `FND-EQ-DU-077` | `DU-077` | `first_order_condition` | Derive/private-security excess-return FOC under incentive multiplier. | `derived_for_explanatory_delta` | delta notes | Needs full FOC derivation before prose. | resolved by MS05 | `ALIGN-004` | `NOT_PADDING_EXPLAINS_SPREAD_ORIGIN` |
| `DER-DU-078` | `SEQ-GK2013-D078` | `FND-EQ-DU-078` | `DU-078` | `first_order_condition` | Derive government-bond excess-return FOC and `Delta` scaling. | `derived_for_explanatory_delta` | delta notes | Needs full FOC derivation before prose. | resolved by MS05 | `ALIGN-005` | `NOT_PADDING_EXPLAINS_BOND_SPREAD` |
| `DER-DU-079` | `SEQ-GK2013-D079` | `FND-EQ-DU-079` | `DU-079` | `transformation_or_normalization` | Compare FOCs to get relative excess-return relation. | `derived_for_explanatory_delta` | delta notes | None for substrate. | resolved by MS05 | `ALIGN-005` | `NOT_PADDING_DERIVES_RELATIVE_QE_EFFECT` |
| `DER-DU-080` | `SEQ-GK2013-D080` | `FND-EQ-DU-080` | `DU-080` | `source_argument` | Record slack-constraint zero-spread case. | `source_argument_obligation_recorded` | delta notes | Must cite source in prose. | resolved by MS05 delta | no direct GK code | `NOT_PADDING_EXPLAINS_SLACK_CASE` |
| `DER-DU-081` | `SEQ-GK2013-D081` | `FND-EQ-DU-081` | `DU-081` | `source_argument` | Record binding-constraint positive-spread and real-activity implication. | `source_argument_obligation_recorded` | delta notes | Must cite source in prose. | resolved by MS05 delta | `ALIGN-004`; `ALIGN-016` | `NOT_PADDING_EXPLAINS_REAL_EFFECT` |
| `DER-DU-082` | `SEQ-GK2013-D082` | `FND-EQ-DU-082` | `DU-082` | `constraint_or_budget_identity` | Derive adjusted bank portfolio restriction. | `derived_for_explanatory_delta` | delta notes | None for substrate. | resolved by MS05 | `ALIGN-003` | `NOT_PADDING_EXPANDS_LEVERAGE_CONSTRAINT` |
| `DER-DU-083` | `SEQ-GK2013-D083` | `FND-EQ-DU-083` | `DU-083` | `transformation_or_normalization` | Derive maximum adjusted leverage ratio expression. | `derived_for_explanatory_delta` | delta notes | Needs algebra detail before prose. | resolved by MS05 | `ALIGN-003` | `NOT_PADDING_DERIVES_LEVERAGE_LIMIT` |
| `DER-DU-084` | `SEQ-GK2013-D084` | `FND-EQ-DU-084` | `DU-084` | `aggregation_step` | Aggregate individual bank constraint to sectoral bank constraint. | `derived_for_explanatory_delta` | delta notes | None for substrate. | resolved by MS05 | `ALIGN-003`; `ALIGN-012` | `NOT_PADDING_DERIVES_AGGREGATION` |
| `DER-DU-085` | `SEQ-GK2013-D085` | `FND-EQ-DU-085` | `DU-085` | `equilibrium_condition` | Derive aggregate net-worth law from levered returns and entrant transfers. | `derived_for_explanatory_delta` | delta notes | Needs TeX before prose. | resolved by MS05 | `ALIGN-010` | `NOT_PADDING_EXPLAINS_FINANCIAL_ACCELERATOR` |
| `DER-DU-086` | `SEQ-GK2013-D086` | `FND-EQ-DU-086` | `DU-086` | `source_argument` | Record leverage amplification of net-worth shocks. | `source_argument_obligation_recorded` | delta notes | Must cite source in prose. | resolved by MS05 | `ALIGN-010` | `NOT_PADDING_SOURCE_GROUNDED_MECHANISM_CLAIM` |
| `DER-DU-087` | `SEQ-GK2013-D087` | `FND-EQ-DU-087` | `DU-087` | `policy_balance_sheet_identity` | State central-bank LSAP balance sheet. | `derived_for_explanatory_delta` | delta notes | None for substrate. | resolved by MS05 | `ALIGN-012` | `NOT_PADDING_RECONSTRUCTS_POLICY_BLOCK` |
| `DER-DU-088` | `SEQ-GK2013-D088` | `FND-EQ-DU-088` | `DU-088` | `market_clearing` | State private-security and bond market clearing with central bank. | `derived_for_explanatory_delta` | delta notes | None for substrate. | resolved by MS05 | `ALIGN-012` | `NOT_PADDING_RECONSTRUCTS_MARKET_CLEARING` |
| `DER-DU-089` | `SEQ-GK2013-D089` | `FND-EQ-DU-089` | `DU-089` | `mechanism_derivation` | Substitute market clearing into bank constraint to obtain QE inequality. | `derived_for_explanatory_delta` | delta notes | Needs full algebra before prose. | resolved by MS05 | `ALIGN-012` | `NOT_PADDING_DERIVES_QE_MECHANISM` |
| `DER-DU-090` | `SEQ-GK2013-D090` | `FND-EQ-DU-090` | `DU-090` | `source_argument` | Record slack bank-constraint neutrality of purchases. | `source_argument_obligation_recorded` | delta notes | Must cite source in prose. | resolved by MS05 | no direct GK code | `NOT_PADDING_EXPLAINS_SLACK_QE_CASE` |
| `DER-DU-091` | `SEQ-GK2013-D091` | `FND-EQ-DU-091` | `DU-091` | `source_argument` | Record binding bank-constraint LSAP effect on `Q` and spreads. | `source_argument_obligation_recorded` | delta notes | Must cite source in prose. | resolved by MS05 | `ALIGN-012`; `ALIGN-004` | `NOT_PADDING_EXPLAINS_BINDING_QE_CASE` |
| `DER-DU-092` | `SEQ-GK2013-D092` | `FND-EQ-DU-092` | `DU-092` | `mechanism_implication` | Explain why government-bond purchases are weaker by factor `Delta`. | `derived_for_explanatory_delta` | delta notes | Needs prose later. | resolved by MS05 | `ALIGN-005`; `ALIGN-012` | `NOT_PADDING_EXPLAINS_DELTA_QE_EFFECT` |
| `DER-DU-093` | `SEQ-GK2013-D093` | `FND-EQ-DU-093` | `DU-093` | `constraint_or_budget_identity` | Record household security-holding transaction-cost budget terms. | `derived_for_explanatory_delta` | delta notes | Needs TeX before prose. | resolved by MS05 delta | `ALIGN-011`; `ALIGN-013` | `NOT_PADDING_EXPANDS_HOUSEHOLD_HOLDINGS` |
| `DER-DU-094` | `SEQ-GK2013-D094` | `FND-EQ-DU-094` | `DU-094` | `first_order_condition` | Derive household private-security demand from excess return and transaction cost. | `derived_for_explanatory_delta` | delta notes | None for substrate. | resolved by MS05 | `ALIGN-013` | `NOT_PADDING_DERIVES_HOUSEHOLD_PRIVATE_DEMAND` |
| `DER-DU-095` | `SEQ-GK2013-D095` | `FND-EQ-DU-095` | `DU-095` | `first_order_condition` | Derive household bond demand from excess return and transaction cost. | `derived_for_explanatory_delta` | delta notes | None for substrate. | resolved by MS05 | `ALIGN-013` | `NOT_PADDING_DERIVES_HOUSEHOLD_BOND_DEMAND` |
| `DER-DU-096` | `SEQ-GK2013-D096` | `FND-EQ-DU-096` | `DU-096` | `market_clearing` | State total asset markets with household and central-bank holdings. | `derived_for_explanatory_delta` | delta notes | None for substrate. | resolved by MS05 | `ALIGN-012` | `NOT_PADDING_RECONSTRUCTS_GENERAL_MARKETS` |
| `DER-DU-097` | `SEQ-GK2013-D097` | `FND-EQ-DU-097` | `DU-097` | `mechanism_derivation` | Rewrite bank constraint net of household holdings. | `derived_for_explanatory_delta` | delta notes | Needs algebra detail before prose. | resolved by MS05 | `ALIGN-012` | `NOT_PADDING_EXPANDS_SUMMARY_OBLIGATION` |
| `DER-DU-098` | `SEQ-GK2013-D098` | `FND-EQ-DU-098` | `DU-098` | `source_argument` | Record how household arbitrage elasticity limits LSAP potency. | `source_argument_obligation_recorded` | delta notes | Must cite source in prose. | resolved by MS05 delta | `ALIGN-013` | `NOT_PADDING_EXPLAINS_HOUSEHOLD_ARBITRAGE_LIMIT` |
| `DER-DU-099` | `SEQ-GK2013-D099` | `FND-EQ-DU-099` | `DU-099` | `equilibrium_condition` | State capital accumulation with quality shock. | `derived_for_explanatory_delta` | delta notes | None for substrate. | resolved by MS05 | `ALIGN-015` | `NOT_PADDING_RECONSTRUCTS_CAPITAL_TIMING` |
| `DER-DU-100` | `SEQ-GK2013-D100` | `FND-EQ-DU-100` | `DU-100` | `benchmark_primitive` | State capital-producer adjustment-cost objective. | `derived_for_explanatory_delta` | delta notes | Needs TeX before prose. | resolved by MS05 delta | `ALIGN-016` | `NOT_PADDING_EXPANDS_CAPITAL_PRODUCER_OBJECTIVE` |
| `DER-DU-101` | `SEQ-GK2013-D101` | `FND-EQ-DU-101` | `DU-101` | `first_order_condition` | Derive Tobin-Q investment FOC. | `derived_for_explanatory_delta` | delta notes | Needs algebra detail before prose. | resolved by MS05 | `ALIGN-016` | `NOT_PADDING_EXPANDS_Q_FOC` |
| `DER-DU-102` | `SEQ-GK2013-D102` | `FND-EQ-DU-102` | `DU-102` | `mechanism_implication` | Link private-security return to capital payoff and bank asset return. | `derived_for_explanatory_delta` | delta notes | None for substrate. | resolved by MS05 | `ALIGN-004` | `NOT_PADDING_CONNECTS_REAL_AND_FINANCIAL_BLOCKS` |
| `DER-DU-103` | `SEQ-GK2013-D103` | `FND-EQ-DU-103` | `DU-103` | `benchmark_primitive` | Record CES retail aggregation, Calvo reset FOC, and price-index law. | `derived_for_explanatory_delta` | delta notes | Needs full pricing derivation before prose. | resolved by MS05 delta | `ALIGN-017` | `NOT_PADDING_EXPANDS_PRICE_CLOSURE` |
| `DER-DU-104` | `SEQ-GK2013-D104` | `FND-EQ-DU-104` | `DU-104` | `policy_rule` | Record government budget, Taylor rule, and Fisher relation. | `derived_for_explanatory_delta` | delta notes | Needs prose integration later. | resolved by MS05 | `ALIGN-018`; `ALIGN-019`; `ALIGN-007` | `NOT_PADDING_EXPANDS_POLICY_CLOSURE` |
| `DER-DU-105` | `SEQ-GK2013-D105` | `FND-EQ-DU-105` | `DU-105` | `policy_rule_and_resource_constraint` | Record LSAP policy fractions and aggregate resource constraint. | `derived_for_explanatory_delta` | delta notes | Needs prose integration later. | resolved by MS05 delta | `ALIGN-012`; `ALIGN-020` | `NOT_PADDING_EXPANDS_LSAP_RESOURCE_CLOSURE` |
| `DER-DU-106` | `SEQ-GK2013-D106` | `FND-EQ-DU-106` | `DU-106` | `market_clearing` | Record private-security supply, bond supply, and labor-market clearing. | `derived_for_explanatory_delta` | delta notes | None for substrate. | resolved by MS05 | `ALIGN-012`; `ALIGN-014` | `NOT_PADDING_EXPANDS_MARKET_CLEARING_CLOSURE` |

## Minimum Floors After Delta

| floor | measured_value | pass_fail | evidence |
| --- | ---: | --- | --- |
| total source-grounded units | 106 | PASS_MINIMUM_100 | prior 68 + 38 delta units |
| new units from primary GK2013 mechanism/closure | 38/38 | PASS | no SW/BGS/method count-building rows |
| new units with source location | 38/38 | PASS | MS04 delta |
| new units with notation linkage | 38/38 | PASS | MS05 delta plus existing MS05 |
| new units with code alignment or no-code reason | 38/38 | PASS | `ALIGN-*` or no direct GK code |
| new units with anti-padding verdict | 38/38 | PASS | table above |

## Delta Verdict

```text
MS06_EXPLANATORY_DELTA_READY_FOR_REVIEW
```
