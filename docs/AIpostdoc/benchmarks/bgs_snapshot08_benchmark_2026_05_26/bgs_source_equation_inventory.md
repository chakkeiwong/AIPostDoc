# BGS Snapshot 08 Benchmark Source Equation Inventory

Date: 2026-05-27

Benchmark lane: BGS failed-case benchmark

Equation substrate inherited from:

```text
docs/AIpostdoc/foundations/bgs_foundation_v2_2026_05_25/source_equation_inventory.md
docs/AIpostdoc/foundations/bgs_foundation_v2_2026_05_25/source_equation_inventory_review.md
```

Authority status: audit substrate only. This inventory does not authorize notation-contract
acceptance, derivation completion, model reconstruction, foundation prose, Snapshot 08 prose, BGS
correctness claims, local execution claims, or AI-PostDoc product-capability acceptance.

Benchmark primary foundation:

```text
BGS-PF-001 = Guerrieri-Iacoviello OccBin New Keynesian ZLB/OBC spine
```

## Benchmark Equation Inventory

| benchmark_source_equation_id | inherited_source_equation_id | benchmark_source_ids | benchmark_primary_foundation_id | exact_source_location | source_expression_or_claim | project_notation_expression | row_role | notation_ids | derivation_obligation_id | code_alignment_id_or_certificate | extension_gap_id_if_any |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| BGS-SEQ-001 | SEQ-001 | BGS-SRC-001 | BGS-PF-001 | GI Section 5.1, Eq. (15) | Discount factor follows an AR(1) log process. | `log beta_t = (1-rho_beta) log beta + rho_beta log beta_{t-1} + sigma_beta eps_t` | primary-core | NOT-001, NOT-002, NOT-003 | DER-001 | no direct code block in inspected `model_dnk`; preference shock appears as `a_c = RHO_AC*a_c(-1)+eps_c` in BGS-CB-001/BGS-CODE-001 | EG-001 |
| BGS-SEQ-002 | SEQ-002 | BGS-SRC-001/BGS-SRC-002 | BGS-PF-001 | GI Section 5.1 intertemporal condition; `dnk.mod` equation 2 | Consumption Euler / bond Euler. | `u_{c,t} = beta E_t[u_{c,t+1} R_t / Pi_{t+1}]`; code form `exp(uc)=BETA*exp(r-dp(+1)+uc(+1))` | primary-core | NOT-001, NOT-004, NOT-005, NOT-006 | DER-002 | BGS-CB-001 |  |
| BGS-SEQ-003 | SEQ-003 | BGS-SRC-002 | BGS-PF-001 | `Equations.tex` tag (8); `dnk.mod` equation 8 | New Keynesian Phillips curve with lagged inflation indexation and markup gap. | `log Pi_t - iota_p log Pi_{t-1} = beta(E_t log Pi_{t+1} - iota_p log Pi_t) - epsilon_p log(X_{p,t}/X_p) + u_{p,t}` | primary-core | NOT-007, NOT-008, NOT-009, NOT-010 | DER-003 | BGS-CB-002 |  |
| BGS-SEQ-004 | SEQ-004 | BGS-SRC-001/BGS-SRC-002 | BGS-PF-001 | GI Eq. (18); `Equations.tex` tag (10); `dnk.mod` equation 10 | Notional Taylor rule / desired policy rate. | `log Z_t = log R + phi_pi(log Pi_t-log Pi) + phi_y(log Y_t-log Y)`; code: `rnot = TAYLOR_R*rnot(-1)+...` | primary-core | NOT-005, NOT-007, NOT-011, NOT-012, NOT-013 | DER-004 | BGS-CB-003 |  |
| BGS-SEQ-005 | SEQ-005 | BGS-SRC-001/BGS-SRC-002 | BGS-PF-001 | GI Eq. (19) slack regime discussion; `dnk.mod` `r = rnot` | Actual and notional interest rates coincide when the lower bound is slack. | `R_t = Z_t` or code-log `r_t = rnot_t` | primary-core | NOT-005, NOT-012 | DER-005 | BGS-CB-004 |  |
| BGS-SEQ-006 | SEQ-006 | BGS-SRC-001/BGS-SRC-002 | BGS-PF-001 | GI Eq. (19) and regime paragraph; `dnk_zlb.mod` `r = 0` | Actual gross policy rate cannot fall below one; binding-regime net/log rate fixed at zero in code. | `R_t = max(Z_t,1)`; binding code representation `r_t = 0` | primary-core | NOT-005, NOT-012, NOT-014 | DER-006 | BGS-CB-005 |  |
| BGS-SEQ-007 | SEQ-007 | BGS-SRC-001/BGS-SRC-002 | BGS-PF-001 | GI Section 2 M1/M2 and Section 5 regime mapping; `runsim_dnk.m` constraint strings | OBC solution uses reference and alternative regimes with switch conditions. | `M1: r_t=rnot_t`; `M2: r_t=0`; switch if `r < -(1/BETA-1)` and relax if `rnot > -(1/BETA-1)` | primary-core | NOT-005, NOT-012, NOT-014, NOT-015 | DER-007 | BGS-CB-006 |  |
| BGS-SEQ-008 | SEQ-008 | BGS-SRC-002 | BGS-PF-001 | `Equations.tex` tag (1); `dnk.mod` equation 1 | Goods/resource constraint with consumption, capital, income, tax, debt, and bond return terms. | `c_t+k_t = w_t n_t + ... - tau_t Y - b_t Y + R_{t-1} b_{t-1}Y` | primary-core | NOT-016, NOT-017, NOT-018, NOT-019 | DER-008 | BGS-CB-007 | EG-002 |
| BGS-SEQ-009 | SEQ-009 | BGS-SRC-002 | BGS-PF-001 | `Equations.tex` tags (5)-(7); `dnk.mod` equations 5-7 | Production and factor-price conditions. | `Y_t=A_t n_t^{1-alpha}(z_t k_{t-1})^alpha`; factor-price FOCs | primary-core | NOT-011, NOT-018, NOT-020, NOT-021 | DER-009 | BGS-CB-008 | EG-003 |
| BGS-SEQ-010 | SEQ-010 | BGS-SRC-003 | BGS-PF-001 | Sims-Wu Section 3, Eq. (3.1) | Conventional monetary policy Taylor-type rule. | `log R^{TR}_t=(1-rho_r)log R^{TR}+rho_r log R^{TR}_{t-1}+(1-rho_r)[phi_pi(log Pi_t-log Pi)+phi_y(log Y_t-log Y_{t-1})]+s_r eps_{r,t}` | extension | NOT-005, NOT-007, NOT-011, NOT-013, NOT-022 | DER-010 | no benchmark code-block witness; cited-source-only Sims-Wu paper row; benchmark-lane no-code/no-run/cited-not-run caveat; does not certify local execution or executable alignment | EG-004 |
| BGS-SEQ-011 | SEQ-011 | BGS-SRC-003 | BGS-PF-001 | Sims-Wu Section 3, Eq. (3.3) | Conventional ZLB constraint on reserves/deposit rates. | `R^{re}_t=R^d_t=max(1,R^{TR}_t)` | extension | NOT-005, NOT-012, NOT-014, NOT-023 | DER-011 | no benchmark code-block witness; cited-source-only Sims-Wu paper row; benchmark-lane no-code/no-run/cited-not-run caveat; does not certify local execution or executable alignment | EG-005 |
| BGS-SEQ-012 | SEQ-012 | BGS-SRC-003 | BGS-PF-001 | Sims-Wu Section 3, Eq. (3.4) | Central bank balance sheet. | `Q_t F_{cb,t}+Q_{B,t}B_{cb,t}=RE_t` | extension | NOT-024, NOT-025, NOT-026, NOT-027 | DER-012 | no benchmark code-block witness; cited-source-only Sims-Wu paper row; benchmark-lane no-code/no-run/cited-not-run caveat; does not certify local execution or executable alignment | EG-006 |
| BGS-SEQ-013 | SEQ-013 | BGS-SRC-003 | BGS-PF-001 | Sims-Wu Section 3, Eqs. (3.5)-(3.6) | Exogenous QE AR(1) rules for central bank private and government bond holdings. | `f_{cb,t}=(1-rho_f)f_cb+rho_f f_{cb,t-1}+s_f eps_{f,t}`; analogous `b_cb` rule | extension | NOT-025, NOT-026, NOT-028 | DER-013 | no benchmark code-block witness; cited-source-only Sims-Wu paper row; benchmark-lane no-code/no-run/cited-not-run caveat; does not certify local execution or executable alignment | EG-007 |
| BGS-SEQ-014 | SEQ-014 | BGS-SRC-003 | BGS-PF-001 | Sims-Wu Section 5, Eq. (5.1) | Endogenous QE Taylor-type private-bond holding rule operative at the ZLB. | `f_{cb,t}=(1-rho_f)f_cb+rho_f f_{cb,t-1}+(1-rho_f)Psi_f[phi_pi(pi gap)+phi_y(output growth)]+s_f eps_f,t` | extension | NOT-007, NOT-011, NOT-025, NOT-028, NOT-029 | DER-014 | no benchmark code-block witness; cited-source-only Sims-Wu paper row; benchmark-lane no-code/no-run/cited-not-run caveat; does not certify local execution or executable alignment | EG-008 |
| BGS-SEQ-015 | SEQ-015 | BGS-SRC-004 | BGS-PF-001 | SW Eq. (1) | Aggregate resource constraint. | `y_t=c_y c_t+i_y i_t+z_y z_t+eps^g_t` | extension | NOT-011, NOT-016, NOT-030 | DER-015 | no benchmark code-block witness; cited-source-only Smets-Wouters paper row; benchmark-lane no-code/no-run/cited-not-run caveat; does not certify local execution or executable alignment | EG-009 |
| BGS-SEQ-016 | SEQ-016 | BGS-SRC-004 | BGS-PF-001 | SW Eq. (2) | Habit consumption Euler equation. | `c_t=c_1 c_{t-1}+(1-c_1)E_t c_{t+1}+c_2(l_t-E_t l_{t+1})-c_3(r_t-E_t pi_{t+1}+eps^b_t)` | extension | NOT-001, NOT-004, NOT-005, NOT-007, NOT-031 | DER-016 | no benchmark code-block witness; cited-source-only Smets-Wouters paper row; benchmark-lane no-code/no-run/cited-not-run caveat; does not certify local execution or executable alignment | EG-010 |
| BGS-SEQ-017 | SEQ-017 | BGS-SRC-004 | BGS-PF-001 | SW Eq. (3) | Investment Euler equation. | `i_t=i_1 i_{t-1}+(1-i_1)E_t i_{t+1}+i_2 q_t+eps^i_t` | extension | NOT-017, NOT-032, NOT-033 | DER-017 | no benchmark code-block witness; cited-source-only Smets-Wouters paper row; benchmark-lane no-code/no-run/cited-not-run caveat; does not certify local execution or executable alignment | EG-011 |
| BGS-SEQ-018 | SEQ-018 | BGS-SRC-004 | BGS-PF-001 | SW Eqs. (10), (13), (14) | Price Phillips curve, wage equation, and generalized Taylor rule. | SW price/wage/interest-rate block in log-linear notation. | extension | NOT-005, NOT-007, NOT-011, NOT-034, NOT-035 | DER-018 | no benchmark code-block witness; cited-source-only Smets-Wouters paper row; benchmark-lane no-code/no-run/cited-not-run caveat; does not certify local execution or executable alignment | EG-012 |
| BGS-SEQ-019 | SEQ-019 | BGS-SRC-005 | BGS-PF-001 | BGS main text Eq. (1) and Appendix C.5 C.52 witness | BGS household utility and consumption Euler inherit SW-style habit structure. | BGS `C_i,t-h C_{t-1}` utility and linearized `c_t` Euler with `h/gamma`. | project-mapping | NOT-001, NOT-004, NOT-031, NOT-036 | DER-019 | BGS-CODE-003 partially maps to YAML consumption Euler | EG-013 |
| BGS-SEQ-020 | SEQ-020 | BGS-SRC-005 | BGS-PF-001 | BGS Appendix C.4 Eqs. (C.39)-(C.40); YAML `rn` and constraint `r=rn` | BGS notional policy rule and ZLB/max constraint. | BGS richer Taylor rule with inflation, output gap, output-gap growth, spread; `Rn_t=max(Rbar,R^s_t)` in paper; YAML `rn` plus constrained `r`. | project-mapping | NOT-005, NOT-007, NOT-011, NOT-012, NOT-014, NOT-037 | DER-020 | BGS-CB-009, BGS-CB-010 | EG-014 |
| BGS-SEQ-021 | SEQ-021 | BGS-SRC-005 | BGS-PF-001 | BGS Appendix C.4 Eq. (C.41) | Central bank liquidity AR(1). | `Ltilde_t=rho_cbl Ltilde_{t-1}+epsilon_CBL,t` | project-mapping | NOT-038, NOT-039 | DER-021 | BGS-CB-011 | EG-015 |
| BGS-SEQ-022 | SEQ-022 | BGS-SRC-005 | BGS-PF-001 | BGS Appendix C.4 Eqs. (C.42)-(C.43); YAML `eps_qe_b_GDP`, `eps_qe_k_GDP` | Exogenous QE AR(2) purchase processes. | `Ktilde_cb,t=rho_k1 Ktilde_{cb,t-1}+rho_k2 Ktilde_{cb,t-2}+eps_QEK,t`; analogous bonds | project-mapping | NOT-025, NOT-026, NOT-028 | DER-022 | BGS-CB-012 | EG-016 |
| BGS-SEQ-023 | SEQ-023 | BGS-SRC-005/BGS-SRC-003 | BGS-PF-001 | BGS Appendix I Eqs. (I.1)-(I.2), citing Sims-Wu | Endogenous BGS QE rules active at the ZLB. | BGS QE rules depend on `(r_t-r^n_t)-rho(r_{t-1}-r^n_{t-1})` plus autoregressive terms. | project-mapping | NOT-005, NOT-012, NOT-025, NOT-026, NOT-028, NOT-029 | DER-023 | BGS-CB-012 | EG-017 |
| BGS-SEQ-024 | SEQ-024 | BGS-SRC-005 | BGS-PF-001 | BGS main text Eq. (3), Appendix C banking witnesses C.22-C.31 | Bank balance sheet and intermediary incentive primitives. | `Q_t K^b_t+Q^b_t B^b_t=N_t+D_t+L^q_t`; incentive-constraint/value-function block. | project-mapping | NOT-024, NOT-026, NOT-040, NOT-041, NOT-042 | DER-024 | BGS-CODE-003 banking block | EG-018 |

## Displayed Equation Permission

No displayed equation may enter `bgs_human_readable_foundation_exposition.tex`,
`thesis_snapshot_08.tex`, or any reader-facing thesis/foundation prose unless its benchmark and
inherited source-equation IDs pass this inventory review and later notation/derivation/code
alignment gates.

Simplified or stripped-down equations must be recorded as transformations of a specific inherited
`source_equation_id`; the linked derivation row must explain what was dropped.

## Inherited Review Status

| inherited artifact | inherited verdict | benchmark use | limitation |
| --- | --- | --- | --- |
| `source_equation_inventory_review.md` | `ACCEPT_AS_SUBSTRATE_WITH_PROSE_BLOCKER` | MS04 starting substrate | non-authoritative for prose/readiness |
| `source_equation_inventory.md` | substrate inventory | source row source of truth | cannot certify notation/derivations/prose |

## Minimum Floors

| floor | measured_value | verdict | evidence |
| --- | --- | --- | --- |
| primary-core equations inventoried | 9 primary-core rows | PASS_WITH_REVIEW_DEBT | BGS-SEQ-001 through BGS-SEQ-009 |
| extension/project rows separated from primary | 15 rows | PASS | extension rows BGS-SEQ-010 through BGS-SEQ-018; project rows BGS-SEQ-019 through BGS-SEQ-024 |
| rows with benchmark and inherited equation IDs = 100% | 24/24 | PASS | BGS-SEQ and SEQ columns |
| rows with exact source locations = 100% | 24/24 | PASS | source-location column |
| rows with notation IDs and derivation obligations = 100% | 24/24 | PASS | NOT and DER columns |
| code-relevant primary rows with code alignment or caveat | 9/9 | PASS_WITH_CAVEAT | BGS-CB-001 through BGS-CB-008 plus BGS-SEQ-001 caveat |
| broad claims without exact source location | 0 | PASS | all rows cite equations/sections/code blocks |

## Prose Blocker

This inventory does not authorize foundation chapters or Snapshot 08. Reasons:

- notation contract is not yet accepted in the benchmark lane;
- derivation obligations are not yet accepted in the benchmark lane;
- several extension/project derivations are known to carry blockers or review debt;
- external code and source witnesses retain no-run and durability caveats;
- no displayed equation may be written until notation, derivation, and code/certificate linkage
  gates pass.

Correct status before prose:

```text
foundation_chapters_blocked_pending_notation_and_derivation_gates
snapshot08_blocked_pending_micro_step_sequence
```

## Next Safe Frontier

If MS04 review accepts, proceed to:

```text
MS05 notation contract
```

Do not proceed to Snapshot 08. Do not claim AI-PostDoc product capability.
