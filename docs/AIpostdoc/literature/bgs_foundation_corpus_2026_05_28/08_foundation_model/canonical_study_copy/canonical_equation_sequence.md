# Canonical Equation Sequence: GK2013 Two-Asset LSAP Benchmark

Date: 2026-06-03

Micro-step:

```text
MS00D2_BGS_CANONICAL_GK2013_STUDY_COPY
```

Primary foundation:

```text
PF-BGS-001 / SRC-BGS-001 / GK2013_IJCB_QE123
```

## Authority Boundary

This is a study-copy sequence, not final prose. The point is to preserve the order, notation, and
logic of Gertler and Karadi (2013) before Chapter 1 rewrites it into readable exposition. It uses
the accepted local substrate in `source_equation_inventory.md`,
`ms04_source_equation_inventory_delta_2026_05_31.md`, `source_grounded_notation_contract.md`,
`derivation_obligation_ledger.md`, and `08_foundation_model/model_reconstruction.md`.

## Sequence Principle

GK2013 controls the sequence. BGS, SW2007, and method papers enter only as extension or alignment
witnesses after the canonical bank/QE mechanism is copied and understood.

## Canonical Equation Sequence Rows

| sequence_id | source_id | source_location | source_equation_label_or_number | canonical_order | copied_equation_or_structure | kept_notation_verdict | deviation_reason_if_any | downstream_role |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `CSC-GK2013-001` | `SRC-BGS-001` | GK2013 text extract lines 385-430 | eqs. (1)-(4) | 1 | Household utility, budget, labor FOC, and safe Euler/SDF. | `BORROWED_CANONICAL_NOTATION` | none | Opens Chapter 1 with ordinary household pricing kernel before banking frictions. |
| `CSC-GK2013-002` | `SRC-BGS-001` | lines 468-485 | eqs. (5)-(6) | 2 | Private-security return `R^k` and long-government-bond return `R^b`. | `BORROWED_CANONICAL_NOTATION` | none | Defines the two risky returns whose spreads QE will affect. |
| `CSC-GK2013-003` | `SRC-BGS-001` | lines 500-517 | eqs. (7)-(8) | 3 | Individual bank balance sheet and net-worth law. | `BORROWED_CANONICAL_NOTATION` | Use `s_t,b_t,n_t,d_t` for individual bank stocks; reserve uppercase for aggregates. | Introduces bank balance sheet and financial-accelerator timing. |
| `CSC-GK2013-004` | `SRC-BGS-001` | lines 519-573 | eqs. (9)-(10) | 4 | Banker value recursion and incentive constraint. | `BORROWED_CANONICAL_NOTATION` | none | Explains why deposit funding is limited by divertible assets and franchise value. |
| `CSC-GK2013-005` | `SRC-BGS-001` | lines 578-620 | eqs. (11)-(13) | 5 | Bank-augmented SDF and two excess-return FOCs. | `BORROWED_WITH_EXPLICIT_BRIDGE` | TeX should use `\widetilde{\Lambda}_{t,t+1}` for source extraction's garbled augmented-Lambda glyph. | Derives spreads from the multiplier on the incentive constraint. |
| `CSC-GK2013-006` | `SRC-BGS-001` | lines 620-705 | eqs. (14)-(16) plus surrounding text | 6 | Slack/binding cases, adjusted leverage restriction, `\phi_t`, and `\Omega_t`. | `BORROWED_CANONICAL_NOTATION` | Keep the source's case distinction; do not collapse it into a single equality without saying the constraint binds. | Shows how the incentive constraint becomes a portfolio-capacity condition. |
| `CSC-GK2013-007` | `SRC-BGS-001` | lines 711-744 | eqs. (17)-(18) | 7 | Aggregate bank constraint and aggregate net-worth law. | `BORROWED_CANONICAL_NOTATION` | Use uppercase `S^p_t,B^p_t,N_t` for aggregates; note source equation (18) formatting is visually awkward in text extraction. | Turns individual bank constraint into economy-wide balance-sheet capacity. |
| `CSC-GK2013-008` | `SRC-BGS-001` | lines 754-847 | eqs. (19)-(21) | 8 | Central-bank balance sheet, asset market clearing, and purchase-effect inequality. | `BORROWED_CANONICAL_NOTATION` | none | Core QE mechanism: central-bank purchases affect private-security demand when banks bind. |
| `CSC-GK2013-009` | `SRC-BGS-001` | lines 841-888 | text after eq. (21), eq. (22) | 9 | Slack/binding neutrality contrast and relative spread relation. | `BORROWED_CANONICAL_NOTATION` | Treat text claims as mechanism claims, not extra equations to pad counts. | Explains why private-security and bond purchases have different potency. |
| `CSC-GK2013-010` | `SRC-BGS-001` | lines 930-1006 | eqs. (23)-(25) | 10 | Household direct holdings with transaction costs and modified bank constraint. | `BORROWED_CANONICAL_NOTATION` | The source text has a compact budget expression; Chapter 1 may split it for readability with source citation. | Adds household arbitrage limits and prevents the QE channel from being overstated. |
| `CSC-GK2013-011` | `SRC-BGS-001` | lines 1048-1057, plus section 2.4 concluding text | section 2.4 concluding text | 11 | `\kappa` limits: zero transaction costs neutralize purchases; infinite costs make household holdings inelastic. | `BORROWED_CANONICAL_NOTATION` | Source text is prose plus limiting cases, not a numbered equation. | Gives the economic conditions under which LSAPs are potent. |
| `CSC-GK2013-012` | `SRC-BGS-001` | lines 1201-1229 | eqs. (29)-(32) | 12 | Production, labor demand, capital payoff, and capital accumulation/quality shock. | `BORROWED_CANONICAL_NOTATION` | The local extraction snippet begins near eq. (31); rely on accepted inventory for eqs. (29)-(30). | Connects bank asset returns to real production and capital. |
| `CSC-GK2013-013` | `SRC-BGS-001` | lines 1229-1352 | eqs. (32)-(34) and text after eq. (32) | 13 | Capital-quality shock interpretation, private-security payoff, capital producer objective, and Tobin-Q FOC. | `BORROWED_CANONICAL_NOTATION` | Chapter 1 should expand why the private-security payoff in eq. (5) is the capital claim payoff. | Explains why `Q_t` and `R^k` are the bridge between finance and investment. |
| `CSC-GK2013-014` | `SRC-BGS-001` | lines 1381-1419 | eqs. (35)-(37) | 14 | Retail CES, Calvo reset FOC, and price-index law. | `BORROWED_CANONICAL_NOTATION` | Use this as minimal NK closure; do not turn it into SW2007 unless explicitly in extension map. | Supplies nominal rigidity for monetary transmission. |
| `CSC-GK2013-015` | `SRC-BGS-001` | lines 1427-1451 | eqs. (38)-(40) | 15 | Government budget, Taylor rule, and Fisher relation. | `BORROWED_WITH_EXPLICIT_BRIDGE` | Record likely source inconsistency in LSAP share notation separately; policy-rule shock glyph may be extraction-garbled. | Defines conventional policy baseline and safe-rate/nominal-rate link. |
| `CSC-GK2013-016` | `SRC-BGS-001` | lines 1460-1513 | eqs. (41)-(45) | 16 | LSAP share rules, resource constraint, security supply, fixed bond supply, and labor-market clearing. | `BORROWED_WITH_EXPLICIT_BRIDGE` | Source/extract appears to print `\varphi^s_t` for both `S^g_t` and `B^g_t`; downstream should use distinct private-security and bond purchase shares. | Closes the baseline DSGE and marks the policy intervention variables. |
| `CSC-BGS-EXT-001` | `SRC-BGS-004` | BGS Appendix C lines 2235-2240; C.22-C.96 | BGS Appendix C model blocks | 17 | BGS extends the GK/SW foundation with liquidity, ZLB/OBC, observables, and shocks. | `BORROWED_WITH_EXPLICIT_BRIDGE` | BGS notation may be log-linear/YAML-specific and should not replace GK2013 notation in Chapter 1. | Extension boundary after the canonical GK2013 study-copy. |
| `CSC-CODE-001` | `CODE-BGS-001` to `CODE-BGS-004` | `foundation_to_code_alignment.md`; BGS YAML/static code witnesses | no direct GK2013 `.mod` | 18 | Static BGS/YAML alignment and no-run/no-direct-GK-code certificate. | `BORROWED_WITH_EXPLICIT_BRIDGE` | No direct GK2013 executable code is locally present; BGS code is extension evidence only. | Prevents executable overclaiming and guides later code alignment. |

## Chapter 1 Copy Path

Chapter 1 should follow rows `CSC-GK2013-001` through `CSC-GK2013-016` in order, slowing down at:

1. the separation between household SDF and bank-adjusted SDF;
2. the banker value/incentive constraint/franchise value loop;
3. the `lambda_t/(1+lambda_t)` spread terms;
4. the adjusted leverage restriction and aggregation;
5. the purchase-effect inequality;
6. the household-arbitrage limits;
7. the minimal DSGE closure.

The BGS extension and static code alignment should be a closing bridge, not the organizing
principle of the foundation.

## Anti-Fake-Work Check

| check | verdict | evidence |
| --- | --- | --- |
| source registry substituted for study-copy | `BLOCKED` | The sequence follows source equations and source locations, not registry rows. |
| invented notation/order | `BLOCKED` | `BORROWED_CANONICAL_NOTATION` is default. |
| BGS target replaces primary benchmark | `BLOCKED` | BGS appears only as `CSC-BGS-EXT-001`. |
| direct executable code overclaimed | `BLOCKED` | `CSC-CODE-001` records no direct GK2013 code. |
| study-copy treated as final prose | `BLOCKED` | This file is sidecar learner substrate only. |
