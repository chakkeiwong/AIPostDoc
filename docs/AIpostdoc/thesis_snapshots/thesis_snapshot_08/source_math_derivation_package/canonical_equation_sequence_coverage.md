# Snapshot 08 Source-Math Derivation Package: Canonical Equation Coverage

Date: 2026-06-05

Primary source:

```text
Gertler and Karadi (2013), "QE 1 vs. 2 vs. 3..."
local source_id: SRC-BGS-001 / GK2013_IJCB_QE123
study-copy source: docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/canonical_study_copy/canonical_equation_sequence.md
```

Authority boundary:

```text
source_math_derivation_package_gate
chapter_reader_facing_repair_input_only
no_snapshot_finality
no_full_thesis_progress_claim
no_executable_or_empirical_validation
```

## Coverage Rows

| row_id | source equations / transition | source location basis | current chapter location | derivation coverage status | required question family |
| --- | --- | --- | --- | --- | --- |
| SMCP-001 | household utility, budget, labor FOC, safe Euler, SDF | GK2013 eqs. (1)-(4); study-copy CSC-GK2013-001 | Chapter 1, GK2013 section 2.1 | patched_in_prior_round | household Lagrangian, habit marginal utility, labor FOC, deposit Euler |
| SMCP-002 | private-security and long-bond returns | GK2013 eqs. (5)-(6); CSC-GK2013-002 | Chapter 1, section 2.2 opening | answered_in_chapter | payoff timing, real/nominal return units |
| SMCP-003 | bank balance sheet and individual net worth | GK2013 eqs. (7)-(8); CSC-GK2013-003 | Chapter 1, section 2.2.1 | answered_in_chapter | balance-sheet identity, retained-earnings timing |
| SMCP-004 | banker value and incentive constraint | GK2013 eqs. (9)-(10); CSC-GK2013-004 | Chapter 1, section 2.2.1 | patched_in_this_round | exit probability, franchise value, diversion constraint |
| SMCP-005 | augmented SDF and spread FOCs | GK2013 eqs. (11)-(13); CSC-GK2013-005 | Chapter 1, section 2.2.2 | patched_in_this_round | linear value decomposition, multiplier FOCs, denominator `1+lambda` |
| SMCP-006 | adjusted leverage and marginal value of net worth | GK2013 eqs. (14)-(16); CSC-GK2013-006 | Chapter 1, section 2.2.2 | patched_in_this_round | adjusted-asset algebra, Omega survival/exit derivation |
| SMCP-007 | aggregate bank capacity and aggregate net worth | GK2013 eqs. (17)-(18); CSC-GK2013-007 | Chapter 1, section 2.2.3 | patched_in_this_round | summing individual constraints, survival/entry net-worth law |
| SMCP-008 | central-bank balance sheet and simple asset clearing | GK2013 eqs. (19)-(21); CSC-GK2013-008 | Chapter 1, section 2.3 | answered_in_chapter | substitution to purchase-effect inequality |
| SMCP-009 | relative spread relation | GK2013 eq. (22); CSC-GK2013-009 | Chapter 1, section 2.3 | answered_in_chapter | combining spread FOCs |
| SMCP-010 | direct household holdings and modified bank constraint | GK2013 eqs. (23)-(25); CSC-GK2013-010 | Chapter 1, section 2.4 | answered_in_chapter | transaction-cost FOCs, netting household and central-bank holdings |
| SMCP-011 | household-arbitrage limiting cases | GK2013 section 2.4 prose; CSC-GK2013-011 | Chapter 1, section 2.4 | answered_in_chapter | kappa limits and neutrality |
| SMCP-012 | long-bond price, wedge decomposition, yield to maturity | GK2013 eqs. (26)-(28) | Chapter 1, section 2.5 | patched_in_this_round | coupon-pricing recursion, constant-yield definition |
| SMCP-013 | production, factor prices, capital payoff | GK2013 eqs. (29)-(32); CSC-GK2013-012 | Chapter 1, section 3.1.1 | patched_in_prior_round | Cobb-Douglas marginal products and payoff mapping |
| SMCP-014 | capital producer objective and Tobin-Q FOC | GK2013 eqs. (33)-(34); CSC-GK2013-013 | Chapter 1, section 3.1.2 | answered_in_chapter | investment adjustment-cost FOC |
| SMCP-015 | CES aggregation, Calvo reset-price FOC, price index | GK2013 eqs. (35)-(37); CSC-GK2013-014 | Chapter 1, section 3.1.3 | patched_in_this_round | CES demand, markup, Calvo survival weights, price-index law |
| SMCP-016 | government budget, Taylor rule, Fisher relation | GK2013 eqs. (38)-(40); CSC-GK2013-015 | Chapter 1, section 3.2 | answered_in_chapter | fiscal accounting, nominal-to-real safe-rate mapping |
| SMCP-017 | LSAP shares, resource constraint, market clearing | GK2013 eqs. (41)-(45); CSC-GK2013-016 | Chapter 1, section 3.3 | answered_in_chapter | policy shares, goods/resource accounting, labor-market closure |
| SMCP-018 | steady state, calibration, ten-year finite-maturity approximation | GK2013 quantitative section | not displayed in Chapter 1 | not_displayed_in_chapter | not required for current GK2013 mechanism chapter unless simulation claims are added |
| SMCP-019 | BGS lower-bound/liquidity/estimation extension equations | BGS Appendix C / project extension source | Chapter 2 handoff only | not_yet_answerable_in_chapter | blocks any BGS derivation-completeness claim |

## Package Verdict

```text
PASS_AS_SOURCE_MATH_PACKAGE_FOR_NEXT_CHAPTER_REPAIR
BLOCK_SELF_CONTAINED_FOR_ALL_DERIVATIONS
```

Reason: the GK2013 Chapter 1 mechanism has equation-led derivation coverage after this round, but
BGS extension equations and any future simulation/log-linearization claims are not yet made
self-contained in the chapter.
