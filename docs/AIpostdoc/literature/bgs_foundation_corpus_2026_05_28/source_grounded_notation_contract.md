# BGS Source-Grounded Notation Contract

Date: 2026-05-30
Micro-step: `MS05 source-grounded notation contract`
Corpus: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/`

## Authority Boundary

```text
Certification scope: local prerequisite only.
Blocked downstream targets: literature-review prose, foundation prose, model reconstruction,
thesis synthesis, Snapshot authorization, executable validation, benchmark-completion claims,
product-capability claims.
Required next frontier: continue within MS01-MS06 substrate block.
```

This notation contract resolves notation tokens used by `source_equation_inventory.md` to accepted
source rows, source-equation rows, and code/no-run alignment IDs. It is not a glossary for prose,
not a literature review, not a model reconstruction, and not a full foundation package. It supports
MS06 derivation obligations by preventing ambiguous notation from entering displayed equations.

## Metadata

| Field | Value |
| --- | --- |
| Project | AI-PostDoc BGS foundation substrate |
| Foundation package path | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/` |
| Date | 2026-05-30 |
| Primary foundation id | `PF-BGS-001` |
| Review artifact | `09_reviews/ms05_source_grounded_notation_contract_gate.md` |
| Review target | `bgs_step0_ms05_source_grounded_notation_contract_review` |
| Prior local prerequisites | `MS01_ACCEPTED_LOCAL_PREREQUISITE_ONLY`; `MS02_ACCEPTED_LOCAL_PREREQUISITE_ONLY`; `MS03_ACCEPTED_LOCAL_PREREQUISITE_ONLY`; `MS04_ACCEPTED_LOCAL_PREREQUISITE_ONLY` |
| Source-equation basis | `source_equation_inventory.md` |
| Unique notation tokens covered | 103 |
| Serious foundation target status | `not_full_100_200_unit_foundation_package` |

## Role Vocabulary

| role | meaning |
| --- | --- |
| `primary_gk2013_economic_state_or_control` | Core GK2013 economic notation used in the benchmark model. |
| `primary_gk2013_parameter_or_operator` | GK2013 parameters, preference objects, or return/discounting operators. |
| `primary_gk2013_policy_or_market_object` | GK2013 policy, market-clearing, or central-bank balance-sheet object. |
| `sw_extension_macro_notation` | SW2007 macro-backbone notation used only as BGS extension support. |
| `bgs_project_extension_notation` | BGS target-model notation, observables, shocks, ZLB/QE/liquidity additions, or YAML witness notation. |
| `method_layer_notation` | OBC, EnKF, MCMC, or computation notation; not economic foundation notation. |
| `semantic_flag` | A qualitative source condition such as binding/slack; may support claims but cannot become a displayed equation alone. |

## Notation Rows

| notation_id | symbol | project_definition | source_id | source_equation_ids_or_locations | role | source_symbol_if_different | transformation_or_renaming | units_or_timing | code_alignment_id_or_certificate | first_allowed_use |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `NOT-BGS-001` | `BGS-SW-GK` | BGS paper composition claim: BGS combines an SW macro block with a GK financial accelerator and QE mechanism. | `SRC-BGS-004` | `SEQ-BGS-001`; `SEQ-BGS-002` | `bgs_project_extension_notation` | source prose, not a symbol | Project-level composition tag. | static model-family relation | `ALIGN-001` | extension map or substrate notes only |
| `NOT-BGS-002` | `C` | Household consumption. | `SRC-BGS-001` | `SEQ-GK2013-001`; `SEQ-GK2013-002`; `SEQ-GK2013-040` | `primary_gk2013_economic_state_or_control` | `C_t` | Time subscript suppressed in compact inventory rows. | period `t` control | `ALIGN-020` | MS06 derivations |
| `NOT-BGS-003` | `L` | Household labor. | `SRC-BGS-001` | `SEQ-GK2013-001`; `SEQ-GK2013-003`; `SEQ-GK2013-029`; `SEQ-GK2013-030`; `SEQ-GK2013-043` | `primary_gk2013_economic_state_or_control` | `L_t` | none | period `t` labor input | `ALIGN-014` | MS06 derivations |
| `NOT-BGS-004` | `beta` | Household discount factor. | `SRC-BGS-001` | `SEQ-GK2013-001`; `SEQ-GK2013-004` | `primary_gk2013_parameter_or_operator` | `\beta` | none | structural parameter | `NO_DIRECT_GK2013_CODE_LOCAL_BGS_STATIC_ALIGNMENT_ONLY` | MS06 derivations |
| `NOT-BGS-005` | `h` | External habit parameter in household utility. | `SRC-BGS-001` | `SEQ-GK2013-001`; `SEQ-SW2007-002` | `primary_gk2013_parameter_or_operator` | `h` | SW/BGS extension also uses habit notation. | structural parameter | `ALIGN-008` | MS06 derivations |
| `NOT-BGS-006` | `chi` | Labor-disutility scale. | `SRC-BGS-001` | `SEQ-GK2013-001`; `SEQ-GK2013-003` | `primary_gk2013_parameter_or_operator` | `\chi` | none | structural parameter | `NO_DIRECT_GK2013_CODE_LOCAL_BGS_STATIC_ALIGNMENT_ONLY` | MS06 derivations |
| `NOT-BGS-007` | `varphi` | Inverse Frisch/labor-disutility curvature parameter. | `SRC-BGS-001` | `SEQ-GK2013-001`; `SEQ-GK2013-003` | `primary_gk2013_parameter_or_operator` | `\varphi` | none | structural parameter | `NO_DIRECT_GK2013_CODE_LOCAL_BGS_STATIC_ALIGNMENT_ONLY` | MS06 derivations |
| `NOT-BGS-008` | `W` | Real wage. | `SRC-BGS-001` | `SEQ-GK2013-002`; `SEQ-GK2013-003`; `SEQ-GK2013-030` | `primary_gk2013_economic_state_or_control` | `W_t` | none | period `t` price/wage object | `ALIGN-014` | MS06 derivations |
| `NOT-BGS-009` | `Pi` | Household profits/dividends or inflation, disambiguated by source row. | `SRC-BGS-001`; `SRC-BGS-002` | `SEQ-GK2013-002`; `SEQ-SW2007-006` | `primary_gk2013_economic_state_or_control`; `sw_extension_macro_notation` | `\Pi_t` or profits symbol by context | Ambiguous token: MS06 must cite the source row before using it. | period `t` flow or inflation variable by context | `ALIGN-017` | MS06 derivations with row-local disambiguation |
| `NOT-BGS-010` | `X` | Transfer to entering bankers / net-worth injection in GK block. | `SRC-BGS-001` | `SEQ-GK2013-002`; `SEQ-GK2013-019` | `primary_gk2013_economic_state_or_control` | `X_t` | none | period `t` transfer flow | `ALIGN-010` | MS06 derivations |
| `NOT-BGS-011` | `T` | Taxes/transfers in household or government budget. | `SRC-BGS-001` | `SEQ-GK2013-002`; `SEQ-GK2013-036` | `primary_gk2013_policy_or_market_object` | `T_t` | none | period `t` fiscal transfer/tax | `ALIGN-018` | MS06 derivations |
| `NOT-BGS-012` | `R` | Safe gross return / real interest rate depending on source row. | `SRC-BGS-001` | `SEQ-GK2013-002`; `SEQ-GK2013-004`; `SEQ-GK2013-008`; `SEQ-GK2013-038` | `primary_gk2013_parameter_or_operator` | `R_t`, `R_{t+1}` | MS06 must preserve timing. | one-period safe return | `ALIGN-007` | MS06 derivations |
| `NOT-BGS-013` | `Dh` | Household short-term deposits/debt holdings. | `SRC-BGS-001` | `SEQ-GK2013-002` | `primary_gk2013_policy_or_market_object` | `D^h_t` | superscript collapsed in inventory token. | stock at period `t` | `NO_DIRECT_GK2013_CODE_LOCAL_BGS_STATIC_ALIGNMENT_ONLY` | MS06 derivations |
| `NOT-BGS-014` | `uC` | Marginal utility of consumption. | `SRC-BGS-001` | `SEQ-GK2013-003`; `SEQ-GK2013-004` | `primary_gk2013_parameter_or_operator` | `u_{Ct}` | compact token for derivative of utility. | period `t` marginal utility | `NO_DIRECT_GK2013_CODE_LOCAL_BGS_STATIC_ALIGNMENT_ONLY` | MS06 derivations |
| `NOT-BGS-015` | `Lambda` | Household stochastic discount factor. | `SRC-BGS-001` | `SEQ-GK2013-004`; `SEQ-GK2013-011`; `SEQ-GK2013-026` | `primary_gk2013_parameter_or_operator` | `\Lambda_{t,t+1}` | Timing must be explicit in derivations. | intertemporal discount factor | `ALIGN-007` | MS06 derivations |
| `NOT-BGS-016` | `Rk` | Return on private securities / capital. | `SRC-BGS-001` | `SEQ-GK2013-005`; `SEQ-GK2013-008`; `SEQ-GK2013-012`; `SEQ-GK2013-026`; `SEQ-GK2013-031`; `SEQ-SW2007-004` | `primary_gk2013_economic_state_or_control` | `R^k_{t+1}` | superscript collapsed in inventory token. | gross return from `t` to `t+1` | `ALIGN-004` | MS06 derivations |
| `NOT-BGS-017` | `Z` | Gross payoff/profit per unit capital. | `SRC-BGS-001` | `SEQ-GK2013-005`; `SEQ-GK2013-031` | `primary_gk2013_economic_state_or_control` | `Z_t` | none | payoff flow | `ALIGN-004` | MS06 derivations |
| `NOT-BGS-018` | `Q` | Price of private security / Tobin's Q. | `SRC-BGS-001` | `SEQ-GK2013-005`; `SEQ-GK2013-007`; `SEQ-GK2013-015`; `SEQ-GK2013-020`; `SEQ-GK2013-034` | `primary_gk2013_policy_or_market_object` | `Q_t` | none | asset price at period `t` | `ALIGN-004`; `ALIGN-016` | MS06 derivations |
| `NOT-BGS-019` | `xi` | Capital quality shock. | `SRC-BGS-001` | `SEQ-GK2013-005`; `SEQ-GK2013-032` | `primary_gk2013_parameter_or_operator` | `\xi_t` | none | shock / multiplicative quality factor | `ALIGN-015` | MS06 derivations |
| `NOT-BGS-020` | `delta` | Capital depreciation rate. | `SRC-BGS-001` | `SEQ-GK2013-005`; `SEQ-GK2013-032` | `primary_gk2013_parameter_or_operator` | `\delta` | none | structural parameter | `ALIGN-015` | MS06 derivations |
| `NOT-BGS-021` | `Rb` | Return on long-term government bond. | `SRC-BGS-001` | `SEQ-GK2013-006`; `SEQ-GK2013-008`; `SEQ-GK2013-013`; `SEQ-GK2013-026` | `primary_gk2013_economic_state_or_control` | `R^b_{t+1}` | superscript collapsed in inventory token. | gross long-bond return | `ALIGN-006` | MS06 derivations |
| `NOT-BGS-022` | `P` | Price level in Fisher/long-bond expressions. | `SRC-BGS-001` | `SEQ-GK2013-006`; `SEQ-GK2013-035`; `SEQ-GK2013-038` | `primary_gk2013_policy_or_market_object` | `P_t` | none | period `t` price level | `ALIGN-007`; `ALIGN-017` | MS06 derivations |
| `NOT-BGS-023` | `q` | Price of long-term government bond. | `SRC-BGS-001` | `SEQ-GK2013-006`; `SEQ-GK2013-007`; `SEQ-GK2013-010`; `SEQ-GK2013-015`; `SEQ-GK2013-020` | `primary_gk2013_policy_or_market_object` | `q_t` | none | bond price at period `t` | `ALIGN-006`; `ALIGN-012` | MS06 derivations |
| `NOT-BGS-024` | `s` | Individual bank holdings of private securities. | `SRC-BGS-001` | `SEQ-GK2013-007`; `SEQ-GK2013-008`; `SEQ-GK2013-010` | `primary_gk2013_policy_or_market_object` | `s_t` | lower-case individual holding, distinct from aggregate `S`. | stock at period `t` | `ALIGN-002` | MS06 derivations |
| `NOT-BGS-025` | `b` | Individual bank holdings of long-term bonds. | `SRC-BGS-001` | `SEQ-GK2013-007`; `SEQ-GK2013-008`; `SEQ-GK2013-010` | `primary_gk2013_policy_or_market_object` | `b_t` | lower-case individual holding, distinct from aggregate `B`. | stock at period `t` | `ALIGN-002` | MS06 derivations |
| `NOT-BGS-026` | `n` | Individual banker net worth. | `SRC-BGS-001` | `SEQ-GK2013-007`; `SEQ-GK2013-008`; `SEQ-GK2013-009` | `primary_gk2013_economic_state_or_control` | `n_t` | lower-case individual net worth, distinct from aggregate `N`. | stock at period `t` | `ALIGN-010` | MS06 derivations |
| `NOT-BGS-027` | `d` | Individual bank deposits. | `SRC-BGS-001` | `SEQ-GK2013-007`; `SEQ-GK2013-008` | `primary_gk2013_policy_or_market_object` | `d_t` | none | stock at period `t` | `ALIGN-002` | MS06 derivations |
| `NOT-BGS-028` | `V` | Banker continuation value. | `SRC-BGS-001` | `SEQ-GK2013-009`; `SEQ-GK2013-010`; `SEQ-GK2013-017` | `primary_gk2013_economic_state_or_control` | `V_t` | none | value at period `t` | `ALIGN-003` | MS06 derivations |
| `NOT-BGS-029` | `sigma` | Banker survival probability. | `SRC-BGS-001` | `SEQ-GK2013-009`; `SEQ-GK2013-019` | `primary_gk2013_parameter_or_operator` | `\sigma` | none | structural probability | `ALIGN-010` | MS06 derivations |
| `NOT-BGS-030` | `theta` | Divertible share of private securities; incentive-constraint friction. | `SRC-BGS-001` | `SEQ-GK2013-010`; `SEQ-GK2013-012`; `SEQ-GK2013-013`; `SEQ-GK2013-016` | `primary_gk2013_parameter_or_operator` | `\theta` | none | agency-friction parameter | `ALIGN-003` | MS06 derivations |
| `NOT-BGS-031` | `Delta` | Relative divertibility/friction parameter for government bonds. | `SRC-BGS-001` | `SEQ-GK2013-010`; `SEQ-GK2013-013`; `SEQ-GK2013-014`; `SEQ-GK2013-015`; `SEQ-GK2013-023`; `SEQ-GK2013-024` | `primary_gk2013_parameter_or_operator` | `\Delta` | none | agency-friction parameter | `ALIGN-005` | MS06 derivations |
| `NOT-BGS-032` | `tildeLambda` | Augmented bank discount factor. | `SRC-BGS-001` | `SEQ-GK2013-011` | `primary_gk2013_parameter_or_operator` | `\tilde{\Lambda}_{t,t+1}` | TeX accent collapsed in inventory token. | bank-adjusted SDF | `ALIGN-009` | MS06 derivations |
| `NOT-BGS-033` | `Omega` | Marginal value of bank net worth / augmentation term. | `SRC-BGS-001` | `SEQ-GK2013-011`; `SEQ-GK2013-017` | `primary_gk2013_economic_state_or_control` | `\Omega_t` | none | value multiplier | `ALIGN-009` | MS06 derivations |
| `NOT-BGS-034` | `lambda` | Multiplier on the bank incentive constraint. | `SRC-BGS-001` | `SEQ-GK2013-012`; `SEQ-GK2013-013` | `primary_gk2013_economic_state_or_control` | `\lambda_t` | none | Kuhn-Tucker multiplier | `ALIGN-003` | MS06 derivations |
| `NOT-BGS-035` | `excess_returns` | Spread between risky asset returns and safe return. | `SRC-BGS-001` | `SEQ-GK2013-014`; `SEQ-GK2013-024` | `primary_gk2013_economic_state_or_control` | source-specific excess-return terms | Descriptive token; displayed use must expand to source equations. | expected return spread | `ALIGN-005` | MS06 derivations |
| `NOT-BGS-036` | `phi` | Adjusted leverage or portfolio limit. | `SRC-BGS-001` | `SEQ-GK2013-015`; `SEQ-GK2013-016`; `SEQ-GK2013-018`; `SEQ-GK2013-023` | `primary_gk2013_economic_state_or_control` | `\phi_t` | none | period `t` leverage limit | `ALIGN-003` | MS06 derivations |
| `NOT-BGS-037` | `S` | Aggregate private-security supply/holdings. | `SRC-BGS-001` | `SEQ-GK2013-021`; `SEQ-GK2013-023`; `SEQ-GK2013-027`; `SEQ-GK2013-041` | `primary_gk2013_policy_or_market_object` | `S_t` | upper-case aggregate, distinct from `s`. | aggregate stock | `ALIGN-012` | MS06 derivations |
| `NOT-BGS-038` | `Sp` | Private intermediaries' aggregate private-security holdings. | `SRC-BGS-001` | `SEQ-GK2013-018`; `SEQ-GK2013-021`; `SEQ-GK2013-027` | `primary_gk2013_policy_or_market_object` | `S^p_t` | superscript collapsed in inventory token. | aggregate stock | `ALIGN-012` | MS06 derivations |
| `NOT-BGS-039` | `B` | Aggregate long-term government-bond supply/holdings. | `SRC-BGS-001` | `SEQ-GK2013-022`; `SEQ-GK2013-023`; `SEQ-GK2013-027`; `SEQ-GK2013-042` | `primary_gk2013_policy_or_market_object` | `B_t` | upper-case aggregate, distinct from `b`. | aggregate stock | `ALIGN-012` | MS06 derivations |
| `NOT-BGS-040` | `Bp` | Private intermediaries' aggregate government-bond holdings. | `SRC-BGS-001` | `SEQ-GK2013-018`; `SEQ-GK2013-022`; `SEQ-GK2013-027` | `primary_gk2013_policy_or_market_object` | `B^p_t` | superscript collapsed in inventory token. | aggregate stock | `ALIGN-012` | MS06 derivations |
| `NOT-BGS-041` | `N` | Aggregate bank net worth. | `SRC-BGS-001` | `SEQ-GK2013-018`; `SEQ-GK2013-019`; `SEQ-GK2013-023` | `primary_gk2013_economic_state_or_control` | `N_t` | upper-case aggregate, distinct from `n`. | aggregate stock | `ALIGN-010` | MS06 derivations |
| `NOT-BGS-042` | `Sg` | Central-bank holdings of private securities. | `SRC-BGS-001` | `SEQ-GK2013-020`; `SEQ-GK2013-021`; `SEQ-GK2013-023`; `SEQ-GK2013-027`; `SEQ-GK2013-039` | `primary_gk2013_policy_or_market_object` | `S^g_t` | superscript collapsed in inventory token. | central-bank stock | `ALIGN-012` | MS06 derivations |
| `NOT-BGS-043` | `Bg` | Central-bank holdings of long-term government bonds. | `SRC-BGS-001` | `SEQ-GK2013-020`; `SEQ-GK2013-022`; `SEQ-GK2013-023`; `SEQ-GK2013-027`; `SEQ-GK2013-039` | `primary_gk2013_policy_or_market_object` | `B^g_t` | superscript collapsed in inventory token. | central-bank stock | `ALIGN-012` | MS06 derivations |
| `NOT-BGS-044` | `Dg` | Central-bank liabilities/debt financing asset purchases. | `SRC-BGS-001` | `SEQ-GK2013-020` | `primary_gk2013_policy_or_market_object` | `D^g_t` | superscript collapsed in inventory token. | central-bank liability stock | `ALIGN-012` | MS06 derivations |
| `NOT-BGS-045` | `binding` | Bank constraint is binding; LSAPs are potent through balance-sheet relief. | `SRC-BGS-001` | `SEQ-GK2013-025` | `semantic_flag` | prose condition | Cannot be counted as standalone displayed equation. | regime/condition | `NO_DIRECT_GK2013_CODE_LOCAL_BGS_STATIC_ALIGNMENT_ONLY` | MS06 claim obligations only |
| `NOT-BGS-046` | `slack` | Bank constraint is slack; LSAPs are neutral except costs in GK2013 argument. | `SRC-BGS-001` | `SEQ-GK2013-025` | `semantic_flag` | prose condition | Cannot be counted as standalone displayed equation. | regime/condition | `NO_DIRECT_GK2013_CODE_LOCAL_BGS_STATIC_ALIGNMENT_ONLY` | MS06 claim obligations only |
| `NOT-BGS-047` | `constraint` | Incentive or leverage condition; row-local source must disambiguate. | `SRC-BGS-001` | `SEQ-GK2013-010`; `SEQ-GK2013-015`; `SEQ-GK2013-018`; `SEQ-GK2013-025` | `semantic_flag` | source prose/equation | Generic token; displayed use must expand to source equation. | row-local condition | `ALIGN-003` | MS06 claim obligations only |
| `NOT-BGS-048` | `Sh` | Household direct private-security holdings. | `SRC-BGS-001` | `SEQ-GK2013-026`; `SEQ-GK2013-027`; `SEQ-GK2013-028` | `primary_gk2013_policy_or_market_object` | `S^h_t` | superscript collapsed in inventory token. | household asset stock | `ALIGN-011`; `ALIGN-013` | MS06 derivations |
| `NOT-BGS-049` | `Bh` | Household direct government-bond holdings. | `SRC-BGS-001` | `SEQ-GK2013-026`; `SEQ-GK2013-027`; `SEQ-GK2013-028` | `primary_gk2013_policy_or_market_object` | `B^h_t` | superscript collapsed in inventory token. | household asset stock | `ALIGN-011`; `ALIGN-013` | MS06 derivations |
| `NOT-BGS-050` | `kappa` | Portfolio adjustment-cost parameter for household direct holdings. | `SRC-BGS-001` | `SEQ-GK2013-026` | `primary_gk2013_parameter_or_operator` | `\kappa` | none | structural adjustment parameter | `ALIGN-013` | MS06 derivations |
| `NOT-BGS-051` | `bank_constraint` | BGS/GK bank incentive or leverage constraint as a named block. | `SRC-BGS-004` | `SEQ-GK2013-028`; `SEQ-BGS-003`; `SEQ-BGS-006` | `bgs_project_extension_notation` | BGS Appendix C bank block | Block tag; displayed use must cite component equations. | model block | `ALIGN-003-ALIGN-010` | extension map only |
| `NOT-BGS-052` | `Y` | Output. | `SRC-BGS-001`; `SRC-BGS-002` | `SEQ-GK2013-029`; `SEQ-GK2013-040`; `SEQ-SW2007-001`; `SEQ-SW2007-005` | `primary_gk2013_economic_state_or_control`; `sw_extension_macro_notation` | `Y_t` | none | period `t` output | `ALIGN-014`; `ALIGN-020` | MS06 derivations |
| `NOT-BGS-053` | `A` | Technology/productivity in GK2013 production. | `SRC-BGS-001` | `SEQ-GK2013-029` | `primary_gk2013_economic_state_or_control` | `A_t` | Must not be confused with block label A in derivation notes. | productivity state | `ALIGN-014` | MS06 derivations |
| `NOT-BGS-054` | `K` | Capital stock. | `SRC-BGS-001`; `SRC-BGS-002` | `SEQ-GK2013-029`; `SEQ-GK2013-032`; `SEQ-SW2007-005` | `primary_gk2013_economic_state_or_control`; `sw_extension_macro_notation` | `K_t` | none | capital stock | `ALIGN-015` | MS06 derivations |
| `NOT-BGS-055` | `alpha` | Capital share in production. | `SRC-BGS-001` | `SEQ-GK2013-029`; `SEQ-GK2013-030`; `SEQ-GK2013-031` | `primary_gk2013_parameter_or_operator` | `\alpha` | none | structural production parameter | `ALIGN-014` | MS06 derivations |
| `NOT-BGS-056` | `Pm` | Intermediate-goods relative price or marginal-cost object in GK closure. | `SRC-BGS-001` | `SEQ-GK2013-030`; `SEQ-GK2013-031` | `primary_gk2013_economic_state_or_control` | `P^m_t` | superscript collapsed in inventory token. | period `t` relative price | `ALIGN-014` | MS06 derivations |
| `NOT-BGS-057` | `I` | Investment. | `SRC-BGS-001`; `SRC-BGS-002` | `SEQ-GK2013-032`; `SEQ-GK2013-034`; `SEQ-GK2013-040`; `SEQ-SW2007-003` | `primary_gk2013_economic_state_or_control`; `sw_extension_macro_notation` | `I_t` | Must not be confused with appendix label I in BGS. | period `t` investment | `ALIGN-015`; `ALIGN-016` | MS06 derivations |
| `NOT-BGS-058` | `capital_producer_objective` | GK2013 capital producer objective with investment adjustment costs. | `SRC-BGS-001` | `SEQ-GK2013-033` | `primary_gk2013_economic_state_or_control` | objective expression in source | Block tag; displayed use must cite source equation. | objective function | `ALIGN-016` | MS06 derivations |
| `NOT-BGS-059` | `Calvo` | Retail price rigidity / Calvo pricing structure. | `SRC-BGS-001`; `SRC-BGS-002` | `SEQ-GK2013-035`; `SEQ-SW2007-006` | `primary_gk2013_parameter_or_operator`; `sw_extension_macro_notation` | Calvo parameter/object in source | Generic tag; displayed use must cite exact row. | pricing friction | `ALIGN-017` | MS06 derivations |
| `NOT-BGS-060` | `epsilon` | Elasticity/markup parameter in retail price setting. | `SRC-BGS-001` | `SEQ-GK2013-035` | `primary_gk2013_parameter_or_operator` | `\epsilon` | none | structural parameter | `ALIGN-017` | MS06 derivations |
| `NOT-BGS-061` | `Pstar` | Reset price in Calvo retail pricing. | `SRC-BGS-001` | `SEQ-GK2013-035` | `primary_gk2013_policy_or_market_object` | `P^*_t` | superscript collapsed in inventory token. | period `t` price | `ALIGN-017` | MS06 derivations |
| `NOT-BGS-062` | `G` | Government spending. | `SRC-BGS-001`; `SRC-BGS-002` | `SEQ-GK2013-036`; `SEQ-GK2013-040`; `SEQ-SW2007-001` | `primary_gk2013_policy_or_market_object`; `sw_extension_macro_notation` | `G_t` | none | fiscal flow | `ALIGN-018`; `ALIGN-020` | MS06 derivations |
| `NOT-BGS-063` | `costs` | Intermediation, adjustment, or fiscal cost terms; source row must disambiguate. | `SRC-BGS-001` | `SEQ-GK2013-036` | `primary_gk2013_policy_or_market_object` | source-specific cost terms | Generic token; cannot be displayed without source equation. | flow/cost object | `ALIGN-018` | MS06 derivations |
| `NOT-BGS-064` | `i` | Nominal policy rate in GK/SW notation. | `SRC-BGS-001`; `SRC-BGS-002` | `SEQ-GK2013-037`; `SEQ-GK2013-038`; `SEQ-SW2007-008` | `primary_gk2013_policy_or_market_object`; `sw_extension_macro_notation` | `i_t` | lower-case rate; distinct from investment `I`. | nominal rate | `ALIGN-019`; `ALIGN-007` | MS06 derivations |
| `NOT-BGS-065` | `pi` | Inflation in policy/Phillips-curve blocks. | `SRC-BGS-001`; `SRC-BGS-002` | `SEQ-GK2013-037`; `SEQ-SW2007-002`; `SEQ-SW2007-006` | `primary_gk2013_policy_or_market_object`; `sw_extension_macro_notation` | `\pi_t` | none | inflation rate | `ALIGN-017`; `ALIGN-019` | MS06 derivations |
| `NOT-BGS-066` | `Ystar` | Flexible-price or target output in Taylor rule. | `SRC-BGS-001` | `SEQ-GK2013-037` | `primary_gk2013_policy_or_market_object` | `Y^*_t` | superscript collapsed in inventory token. | target/natural output | `ALIGN-019` | MS06 derivations |
| `NOT-BGS-067` | `phi_s` | LSAP fraction/rule for private-security purchases. | `SRC-BGS-001` | `SEQ-GK2013-039` | `primary_gk2013_policy_or_market_object` | `\phi^s_t` | source policy share, not leverage `phi`. | policy rule variable | `ALIGN-012` | MS06 derivations |
| `NOT-BGS-068` | `phi_b` | LSAP fraction/rule for government-bond purchases. | `SRC-BGS-001` | `SEQ-GK2013-039` | `primary_gk2013_policy_or_market_object` | `\phi^b_t` | source policy share, not leverage `phi`. | policy rule variable | `ALIGN-012` | MS06 derivations |
| `NOT-BGS-069` | `Phi` | Resource-cost or adjustment-cost wedge in GK resource constraint. | `SRC-BGS-001` | `SEQ-GK2013-040` | `primary_gk2013_policy_or_market_object` | `\Phi_t` | none | resource cost | `ALIGN-020` | MS06 derivations |
| `NOT-BGS-070` | `c` | Log-linear consumption or SW/BGS consumption variable. | `SRC-BGS-002` | `SEQ-SW2007-002` | `sw_extension_macro_notation` | `c_t` | lower-case log-linear notation; distinct from level `C`. | log-linear/control | `ALIGN-008` | extension map only |
| `NOT-BGS-071` | `l` | Log-linear labor or OBC spell index depending on source row. | `SRC-BGS-002`; `SRC-BGS-006` | `SEQ-SW2007-002`; `SEQ-BS2020-001` | `sw_extension_macro_notation`; `method_layer_notation` | `l_t` or method index | Ambiguous; displayed use must cite source row. | log-linear variable or method index | `ALIGN-008`; `ALIGN-027` | extension or method notes only |
| `NOT-BGS-072` | `r` | Real or constrained policy rate in SW/BGS blocks. | `SRC-BGS-002`; `SRC-BGS-004` | `SEQ-SW2007-002`; `SEQ-BGS-007` | `sw_extension_macro_notation`; `bgs_project_extension_notation` | `r_t` | lower-case rate; row-local interpretation required. | rate | `ALIGN-024` | extension map only |
| `NOT-BGS-073` | `riskpremium` | SW/BGS risk-premium shock or wedge. | `SRC-BGS-002` | `SEQ-SW2007-002` | `sw_extension_macro_notation` | source shock term | compact token. | shock/wedge | `ALIGN-008` | extension map only |
| `NOT-BGS-074` | `investment_shock` | Investment-specific shock in SW/BGS investment equation. | `SRC-BGS-002` | `SEQ-SW2007-003` | `sw_extension_macro_notation` | source shock term | compact token. | shock | `ALIGN-016` | extension map only |
| `NOT-BGS-075` | `z` | Utilization-adjusted capital or technology variable in SW/BGS notation. | `SRC-BGS-002` | `SEQ-SW2007-005` | `sw_extension_macro_notation` | `z_t` | none | log-linear/state variable | `ALIGN-014`; `ALIGN-015` | extension map only |
| `NOT-BGS-076` | `utilization` | Capital utilization block. | `SRC-BGS-002` | `SEQ-SW2007-001`; `SEQ-SW2007-005` | `sw_extension_macro_notation` | source utilization variables | block tag. | utilization choice/state | `ALIGN-014`; `ALIGN-015` | extension map only |
| `NOT-BGS-077` | `capital` | SW/BGS capital block tag. | `SRC-BGS-002` | `SEQ-SW2007-005` | `sw_extension_macro_notation` | source capital variables | block tag; display must use specific variables. | capital block | `ALIGN-015` | extension map only |
| `NOT-BGS-078` | `markup` | Price or wage markup in SW/BGS Phillips curves. | `SRC-BGS-002` | `SEQ-SW2007-006` | `sw_extension_macro_notation` | source markup object | none | wedge/friction | `ALIGN-017` | extension map only |
| `NOT-BGS-079` | `wage_Phillips` | Wage Phillips curve block. | `SRC-BGS-002` | `SEQ-SW2007-007` | `sw_extension_macro_notation` | wage equation in source | block tag. | wage-setting relation | `ALIGN-021` | extension map only |
| `NOT-BGS-080` | `Taylor_rule` | Monetary-policy rule block. | `SRC-BGS-002`; `SRC-BGS-001` | `SEQ-SW2007-008`; `SEQ-GK2013-037` | `sw_extension_macro_notation`; `primary_gk2013_policy_or_market_object` | source policy rule | block tag; row-local exact equation required. | policy rule | `ALIGN-019` | MS06 derivations |
| `NOT-BGS-081` | `observables` | Measurement-equation/observable mapping block. | `SRC-BGS-002`; `SRC-BGS-004` | `SEQ-SW2007-009`; `SEQ-BGS-008` | `sw_extension_macro_notation`; `bgs_project_extension_notation` | source measurement equations | block tag. | observation equations | `ALIGN-022` | extension map only |
| `NOT-BGS-082` | `bank_leverage` | GK2011 lineage bank leverage block. | `SRC-BGS-003` | `SEQ-GK2011-001` | `bgs_project_extension_notation` | GK2011 leverage equations | lineage tag, not primary notation. | mechanism lineage | `ALIGN-003` | extension map only |
| `NOT-BGS-083` | `credit_policy` | GK2011 central bank credit-policy block. | `SRC-BGS-003` | `SEQ-GK2011-002` | `bgs_project_extension_notation` | GK2011 policy equations | lineage tag. | policy mechanism | `ALIGN-012` | extension map only |
| `NOT-BGS-084` | `BGS_bank_block` | BGS Appendix C bank block. | `SRC-BGS-004` | `SEQ-BGS-003` | `bgs_project_extension_notation` | BGS C.22-C.38 | block tag. | project extension block | `ALIGN-003-ALIGN-010` | extension map only |
| `NOT-BGS-085` | `ZLB` | Zero lower bound / occasionally binding constraint. | `SRC-BGS-004`; `SRC-BGS-005`; `SRC-BGS-006`; `SRC-BGS-007` | `SEQ-BGS-004`; `SEQ-BGS-007`; `SEQ-GI2015-001`; `SEQ-BS2020-001`; `SEQ-BOEHL2021-001` | `bgs_project_extension_notation`; `method_layer_notation` | ZLB/OBC constraint in source | Economic-policy and method uses must be separated. | regime/constraint | `ALIGN-024`; `ALIGN-026`; `ALIGN-027` | extension or method notes only |
| `NOT-BGS-086` | `QE` | Quantitative easing purchase variables or mechanism in BGS/GK. | `SRC-BGS-001`; `SRC-BGS-004` | `SEQ-GK2013-020` through `SEQ-GK2013-024`; `SEQ-BGS-004`; `SEQ-BGS-008` | `primary_gk2013_policy_or_market_object`; `bgs_project_extension_notation` | LSAP/QE terms in source | BGS term maps to GK LSAP asset-purchase equations. | policy intervention | `ALIGN-012` | MS06 derivations |
| `NOT-BGS-087` | `liquidity` | BGS liquidity-injection extension. | `SRC-BGS-004` | `SEQ-BGS-004` | `bgs_project_extension_notation` | BGS liquidity variables | Project extension, not GK2013 primary foundation. | policy/financial wedge | `ALIGN-023` | extension map only |
| `NOT-BGS-088` | `SW_nonfinancial_block` | BGS nonfinancial linearized block inherited from SW. | `SRC-BGS-004`; `SRC-BGS-002` | `SEQ-BGS-005`; `SEQ-SW2007-001` through `SEQ-SW2007-009` | `bgs_project_extension_notation`; `sw_extension_macro_notation` | BGS C.52-C.68 | block tag. | project extension block | `ALIGN-008`; `ALIGN-016`; `ALIGN-017`; `ALIGN-021` | extension map only |
| `NOT-BGS-089` | `BGS_financial_block` | BGS linearized financial block. | `SRC-BGS-004` | `SEQ-BGS-006` | `bgs_project_extension_notation` | BGS C.69-C.77 | block tag. | project extension block | `ALIGN-003-ALIGN-010` | extension map only |
| `NOT-BGS-090` | `r=max` | BGS constrained-rate max operator / ZLB hook. | `SRC-BGS-004` | `SEQ-BGS-007` | `bgs_project_extension_notation` | BGS C.80 | operator tag; do not use without OBC method context. | regime constraint | `ALIGN-024` | extension map only |
| `NOT-BGS-091` | `QE_observables` | BGS Fed balance-sheet and QE-to-GDP observable scaling. | `SRC-BGS-004` | `SEQ-BGS-008` | `bgs_project_extension_notation` | BGS C.82-C.85 | block tag. | measurement/scaling | `ALIGN-012`; `ALIGN-022` | extension map only |
| `NOT-BGS-092` | `BGS_shocks` | BGS shock/process block. | `SRC-BGS-004` | `SEQ-BGS-009` | `bgs_project_extension_notation` | BGS C.86-C.96 | block tag. | stochastic process block | `ALIGN-025` | extension map only |
| `NOT-BGS-093` | `M1` | First regime/system matrix in GI2015 OBC notation. | `SRC-BGS-005` | `SEQ-GI2015-001` | `method_layer_notation` | `M_1` | method object only. | OBC system | `ALIGN-026` | method notes only |
| `NOT-BGS-094` | `M2` | Second regime/system matrix in GI2015 OBC notation. | `SRC-BGS-005` | `SEQ-GI2015-001` | `method_layer_notation` | `M_2` | method object only. | OBC system | `ALIGN-026` | method notes only |
| `NOT-BGS-095` | `OBC` | Occasionally binding constraint method class. | `SRC-BGS-005`; `SRC-BGS-007` | `SEQ-GI2015-001`; `SEQ-BOEHL2021-001` | `method_layer_notation` | OBC in source | method tag only. | solution method | `ALIGN-026`; `ALIGN-027` | method notes only |
| `NOT-BGS-096` | `k` | ZLB spell duration/index in Boehl-Strobel method row. | `SRC-BGS-006` | `SEQ-BS2020-001` | `method_layer_notation` | `k` | method index, not capital `K`. | spell duration/index | `ALIGN-027` | method notes only |
| `NOT-BGS-097` | `ZLB_spell` | Closed-form ZLB spell representation. | `SRC-BGS-006` | `SEQ-BS2020-001` | `method_layer_notation` | spell representation in source | method tag. | OBC/ZLB method object | `ALIGN-027` | method notes only |
| `NOT-BGS-098` | `EnKF` | Ensemble Kalman filter likelihood/update method. | `SRC-BGS-006` | `SEQ-BS2020-002` | `method_layer_notation` | EnKF update equation | method tag; no likelihood run authorized. | filtering method | `ALIGN-028` | method notes only |
| `NOT-BGS-099` | `closed_form_OBC` | Boehl closed-form OBC computation object. | `SRC-BGS-007` | `SEQ-BOEHL2021-001` | `method_layer_notation` | closed-form OBC solution equations | method tag. | solution method | `ALIGN-027` | method notes only |
| `NOT-BGS-100` | `MCMC` | Posterior sampling path in BGS replication script. | `CODE-BGS-003` | `SEQ-CODE-001` | `method_layer_notation` | `mod.mcmc` in script | forbidden run witness. | posterior computation | `ALIGN-029`; `NO_RUN_BGS_MS02_2026_05_30` | no-run certificate only |
| `NOT-BGS-101` | `posterior` | Posterior parameter retrieval path in BGS replication script. | `CODE-BGS-003` | `SEQ-CODE-001` | `method_layer_notation` | posterior retrieval in script | forbidden run witness. | posterior object | `ALIGN-029`; `NO_RUN_BGS_MS02_2026_05_30` | no-run certificate only |
| `NOT-BGS-102` | `extract` | Shock extraction / output extraction path in BGS script. | `CODE-BGS-003` | `SEQ-CODE-001` | `method_layer_notation` | shock extraction calls | forbidden run witness. | output extraction | `ALIGN-029`; `NO_RUN_BGS_MS02_2026_05_30` | no-run certificate only |
| `NOT-BGS-103` | `labor_market` | GK2013 labor-market clearing condition. | `SRC-BGS-001` | `SEQ-GK2013-043` | `primary_gk2013_policy_or_market_object` | labor market clearing equation | block tag; displayed use must cite source row. | equilibrium condition | `ALIGN-014` | MS06 derivations |

## Ambiguity Controls

| ambiguous token | required disambiguation before displayed use |
| --- | --- |
| `A` | Must mean GK productivity `A_t` under `SEQ-GK2013-029`; cannot refer to derivation-note Block A. |
| `B`/`b` | Must distinguish aggregate government bonds `B_t` from individual bank bond holdings `b_t`; neither token may be used as appendix/block/foundation shorthand or as a generic balance-sheet label without a row-local source equation. |
| `C` | Must mean consumption `C_t`; cannot refer to Appendix C or derivation-note Block C. |
| `G` | Must mean government spending/fiscal flow under source rows, not a generic government sector label. |
| `I`/`i` | Must distinguish investment `I_t` from nominal rate `i_t` and from BGS Appendix I. |
| `K`/`k` | Must distinguish capital `K_t` from method spell index `k`. |
| `L`/`l` | Must distinguish labor `L_t` from log-linear labor/method spell notation `l`. |
| `Pi`/`pi` | Must distinguish profits/dividends or price-level notation from inflation. |
| `phi`/`phi_s`/`phi_b` | Must distinguish leverage limit from LSAP policy shares. |
| `ZLB`/`OBC` | Must distinguish BGS economic constraint from method-layer solution notation. |

## Minimum Floors

| floor | measured_value | pass_fail | evidence |
| --- | ---: | --- | --- |
| unique notation tokens from MS04 inventory mapped to rows | 103/103 | PASS_FOR_MS05_LOCAL | `NOT-BGS-001` through `NOT-BGS-103`. |
| notation rows with accepted `source_id` or accepted `code_source_id` | 103/103 | PASS | Sources resolve through MS01 or MS02. |
| notation rows with `source_equation_id` or exact source/code location | 103/103 | PASS | Each row references `SEQ-*` rows or `SEQ-CODE-001`. |
| notation rows with role classification | 103/103 | PASS | Role vocabulary applied row-by-row. |
| ambiguous tokens with explicit control row | 10/10 listed ambiguous families | PASS | `Ambiguity Controls` table. |
| method/procedure notation treated as economic foundation | 0 | PASS | Method rows are `method_layer_notation` and limited to method/no-run notes. |
| serious DSGE 100-200 unit target | 68/100 minimum | BLOCKED_FOR_FULL_FOUNDATION | MS05 maps current 68-unit substrate only; it does not expand source-grounded derivation units. |

## Displayed Equation Permission

No displayed equation may enter `foundation_chapters.tex`, thesis foundation prose, literature
review prose, model reconstruction, or Snapshot prose unless each nontrivial symbol resolves to a
`notation_id` here, to an accepted source-equation row in MS04, to a derivation obligation in
MS06, and to the accepted `foundation_substrate_block_gate`.

Reader-facing prose must not display raw notation IDs in the main text. These IDs are audit
substrate identifiers for sidecars, appendices, comments, and review records.

## MS05 Verdict

```text
MS05_SOURCE_GROUNDED_NOTATION_CONTRACT_LOCAL_PREREQUISITE_READY_FOR_REVIEW
```

This local verdict does not authorize `MS06` until Claude review accepts this micro-step. Even if
review accepts, the certification scope remains:

```text
Certification scope: local prerequisite only.
Blocked downstream targets: literature-review prose, foundation prose, model reconstruction,
thesis synthesis, Snapshot authorization, executable validation, benchmark-completion claims,
product-capability claims.
Required next frontier: continue within MS01-MS06 substrate block.
```

## MS06D Accepted Explanatory Delta Overlay

Date: 2026-05-31

This base MS05 notation contract contains 103 accepted notation rows. The accepted MS06D
explanatory delta adds 8 notation rows needed by the 38 GK2013 explanatory units:

```text
ms05_source_grounded_notation_contract_delta_2026_05_31.md
```

Accepted delta review:

```text
09_reviews/explanatory_derivation_delta_review.md
09_reviews/explanatory_derivation_delta_round_01_accept.md
```

For the MS06G substrate-gate rerun, the accepted notation substrate is:

| component | rows | status |
| --- | ---: | --- |
| base MS05 notation contract | 103 | `MS05_ACCEPTED_LOCAL_PREREQUISITE_ONLY` |
| accepted MS06D notation delta | 8 | `EXPLANATORY_DERIVATION_DELTA_ACCEPTED_AS_SUBSTRATE_ONLY` |
| candidate MS06G notation substrate | 111 | `READY_FOR_FOUNDATION_SUBSTRATE_BLOCK_GATE_RERUN` |

The delta notation rows are `NOT-BGS-D104` through `NOT-BGS-D111`. These are audit substrate IDs,
not reader-facing prose content.
