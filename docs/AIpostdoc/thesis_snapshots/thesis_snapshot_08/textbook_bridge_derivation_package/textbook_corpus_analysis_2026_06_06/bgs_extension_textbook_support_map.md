# BGS Extension Textbook Support Map

Date: 2026-06-06

Boundary:

```text
BGS_EXTENSION_TEXTBOOK_SUPPORT_BACKGROUND_ONLY
NO_EXECUTABLE_OR_EMPIRICAL_VALIDATION
```

The textbooks can help explain primitives and methods that BGS imports or compresses. They do
not replace BGS source equations, the BGS YAML/code witness, or a later executable validation plan.

| bgs_gap_id | BGS extension topic | useful textbook/course-note anchors | support type | still blocked |
| --- | --- | --- | --- | --- |
| `BGS-EXT-GAP-01` | composition boundary: SW + GK + BGS target additions | none needed beyond bridge boundary and source registry | `no_textbook_needed_for_boundary` | preserve BGS as extension, not primary foundation |
| `BGS-EXT-GAP-02` | habit consumption Euler and growth normalization | Ireland Euler `TB-ANCH-001` and `TB-ANCH-002`; Heer habit/Euler `TB-ANCH-006` | `primitive_background_support` | derive BGS C.52 or label source-linearized import |
| `BGS-EXT-GAP-03` | investment, Tobin's q, capital accumulation, utilization | Wickens q `TB-ANCH-010`; Heer q/adjustment costs `TB-ANCH-006` | `primitive_background_support` | SW/BGS parameter and linearization mapping to YAML |
| `BGS-EXT-GAP-04` | price and wage Calvo/Kimball block | Gali Calvo/NKPC `TB-ANCH-007` and `TB-ANCH-008`; Villaverde NKPC `TB-ANCH-014`; Romer backup `TB-ANCH-017` | `textbook_derivation_support_for_calvo_background` | SW/BGS wage/price parameter mapping and Kimball/Calvo specifics |
| `BGS-EXT-GAP-05` | BGS bank balance sheet with liquidity injection | Ireland KKT/envelope `TB-ANCH-003` and `TB-ANCH-004` only as optimization background | `weak_background_only` | BGS liquidity balance-sheet derivation from BGS source and GK comparison |
| `BGS-EXT-GAP-06` | BGS incentive constraint and liquidity relaxation | Ireland KKT `TB-ANCH-003`; Ireland envelope `TB-ANCH-004` | `shadow_price_background_support` | derive C.29-C.33 and explain negative liquidity term from BGS primitives |
| `BGS-EXT-GAP-07` | BGS bank SDF, shadow values, net-worth law | Heer dynamic programming/envelope `TB-ANCH-005`; Ireland envelope `TB-ANCH-004` | `value_function_background_support` | source-to-linearized mapping and YAML scaling |
| `BGS-EXT-GAP-08` | central-bank liquidity process and scaling | no decisive textbook source in this pass | `not_supported_by_textbook_corpus` | BGS paper and YAML remain controlling |
| `BGS-EXT-GAP-09` | QE rules and observables | Romer ZLB/QE background `TB-ANCH-018` only | `policy_background_only` | BGS Appendix I, YAML observables, and runtime validation |
| `BGS-EXT-GAP-10` | ZLB/OBC notional policy rule | Gali ZLB `TB-ANCH-009`; Villaverde solution-method context `TB-ANCH-015`; Romer ZLB background `TB-ANCH-018` | `method_and_policy_background_support` | pydsge/OBC semantics require authorized run |
| `BGS-EXT-GAP-11` | observables and shocks | Villaverde Kalman-compatible representation `TB-ANCH-015`; Handbook expectations sources as background | `method_background_support` | no likelihood/posterior validation |
| `BGS-EXT-GAP-12` | borrower-household extension | no priority textbook anchor inspected | `not_supported_in_this_pass` | thesis scope decision still required |
| `BGS-EXT-GAP-13` | likelihood, EnKF, posterior/MCMC, shock extraction | Villaverde method `TB-ANCH-015`; Herbst MH diagnostics `TB-ANCH-016` | `method_background_support_only` | requires separate executable replication plan |
| `BGS-EXT-GAP-14` | headline disinflationary QE mechanism | Gali NK/ZLB `TB-ANCH-008` and `TB-ANCH-009`; Romer ZLB/QE background `TB-ANCH-018` | `interpretive_background_only` | no sign claim without primitive derivation plus executable/empirical evidence |

Verdict:

```text
TEXTBOOKS_CAN_SUPPORT_BGS_EXTENSION_EXPLANATION
TEXTBOOKS_CANNOT_CLOSE_BGS_EXTENSION_DERIVATION_OR_VALIDATION
```
