# BGS Foundation v2 Source Equation Inventory

Date: 2026-05-25

Foundation package path: `docs/AIpostdoc/foundations/bgs_foundation_v2_2026_05_25/`

Primary foundation id: PF-001

Objective-output contract: inventory exact source equations and technical claims before any
foundation prose. This file is substrate only and does not authorize `foundation_chapters.tex`.

Authority status: non-authoritative by function. This file cannot certify, imply, unlock, or
indirectly support foundation/thesis/package/coverage/readiness progress by itself.

## Equation Inventory

| source_equation_id | source_id | primary_foundation_id | exact_source_location | source_expression_or_claim | project_notation_expression | required_for_foundation | notation_ids | derivation_obligation_id | code_alignment_id_or_certificate | extension_gap_id_if_any |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| SEQ-001 | SRC-001 | PF-001 | GI Section 5.1, Eq. (15) | Discount factor follows an AR(1) log process. | `log beta_t = (1-rho_beta) log beta + rho_beta log beta_{t-1} + sigma_beta eps_t` | yes | NOT-001, NOT-002, NOT-003 | DER-001 | no direct code block in inspected `model_dnk`; preference shock appears as `a_c = RHO_AC*a_c(-1)+eps_c` in CB-001/CODE-001 | EG-001 |
| SEQ-002 | SRC-001/SRC-002 | PF-001 | GI Section 5.1 intertemporal condition; `dnk.mod` equation 2 | Consumption Euler / bond Euler. | `u_{c,t} = beta E_t[u_{c,t+1} R_t / Pi_{t+1}]`; code form `exp(uc)=BETA*exp(r-dp(+1)+uc(+1))` | yes | NOT-001, NOT-004, NOT-005, NOT-006 | DER-002 | CB-001 |  |
| SEQ-003 | SRC-002 | PF-001 | `Equations.tex` tag (8); `dnk.mod` equation 8 | New Keynesian Phillips curve with lagged inflation indexation and markup gap. | `log Pi_t - iota_p log Pi_{t-1} = beta(E_t log Pi_{t+1} - iota_p log Pi_t) - epsilon_p log(X_{p,t}/X_p) + u_{p,t}` | yes | NOT-007, NOT-008, NOT-009, NOT-010 | DER-003 | CB-002 |  |
| SEQ-004 | SRC-001/SRC-002 | PF-001 | GI Eq. (18); `Equations.tex` tag (10); `dnk.mod` equation 10 | Notional Taylor rule / desired policy rate. | `log Z_t = log R + phi_pi(log Pi_t-log Pi) + phi_y(log Y_t-log Y)`; code: `rnot = TAYLOR_R*rnot(-1)+...` | yes | NOT-005, NOT-007, NOT-011, NOT-012, NOT-013 | DER-004 | CB-003 |  |
| SEQ-005 | SRC-001/SRC-002 | PF-001 | GI Eq. (19) slack regime discussion; `dnk.mod` `r = rnot` | Actual and notional interest rates coincide when the lower bound is slack. | `R_t = Z_t` or code-log `r_t = rnot_t` | yes | NOT-005, NOT-012 | DER-005 | CB-004 |  |
| SEQ-006 | SRC-001/SRC-002 | PF-001 | GI Eq. (19) and regime paragraph; `dnk_zlb.mod` `r = 0` | Actual gross policy rate cannot fall below one; binding-regime net/log rate fixed at zero in code. | `R_t = max(Z_t,1)`; binding code representation `r_t = 0` | yes | NOT-005, NOT-012, NOT-014 | DER-006 | CB-005 |  |
| SEQ-007 | SRC-001/SRC-002 | PF-001 | GI Section 2 M1/M2 and Section 5 regime mapping; `runsim_dnk.m` constraint strings | OBC solution uses reference and alternative regimes with switch conditions. | `M1: r_t=rnot_t`; `M2: r_t=0`; switch if `r < -(1/BETA-1)` and relax if `rnot > -(1/BETA-1)` | yes | NOT-005, NOT-012, NOT-014, NOT-015 | DER-007 | CB-006 |  |
| SEQ-008 | SRC-002 | PF-001 | `Equations.tex` tag (1); `dnk.mod` equation 1 | Goods/resource constraint with consumption, capital, income, tax, debt, and bond return terms. | `c_t+k_t = w_t n_t + ... - tau_t Y - b_t Y + R_{t-1} b_{t-1}Y` | yes | NOT-016, NOT-017, NOT-018, NOT-019 | DER-008 | CB-007 | EG-002 |
| SEQ-009 | SRC-002 | PF-001 | `Equations.tex` tags (5)-(7); `dnk.mod` equations 5-7 | Production and factor-price conditions. | `Y_t=A_t n_t^{1-alpha}(z_t k_{t-1})^alpha`; factor-price FOCs | yes | NOT-011, NOT-018, NOT-020, NOT-021 | DER-009 | CB-008 | EG-003 |
| SEQ-010 | SRC-003 | PF-001 | Sims-Wu Section 3, Eq. (3.1) | Conventional monetary policy Taylor-type rule. | `log R^{TR}_t=(1-rho_r)log R^{TR}+rho_r log R^{TR}_{t-1}+(1-rho_r)[phi_pi(log Pi_t-log Pi)+phi_y(log Y_t-log Y_{t-1})]+s_r eps_{r,t}` | yes, extension | NOT-005, NOT-007, NOT-011, NOT-013, NOT-022 | DER-010 | no inspected Sims-Wu code | EG-004 |
| SEQ-011 | SRC-003 | PF-001 | Sims-Wu Section 3, Eq. (3.3) | Conventional ZLB constraint on reserves/deposit rates. | `R^{re}_t=R^d_t=max(1,R^{TR}_t)` | yes, extension | NOT-005, NOT-012, NOT-014, NOT-023 | DER-011 | no inspected Sims-Wu code | EG-005 |
| SEQ-012 | SRC-003 | PF-001 | Sims-Wu Section 3, Eq. (3.4) | Central bank balance sheet. | `Q_t F_{cb,t}+Q_{B,t}B_{cb,t}=RE_t` | yes, extension | NOT-024, NOT-025, NOT-026, NOT-027 | DER-012 | no inspected Sims-Wu code | EG-006 |
| SEQ-013 | SRC-003 | PF-001 | Sims-Wu Section 3, Eqs. (3.5)-(3.6) | Exogenous QE AR(1) rules for central bank private and government bond holdings. | `f_{cb,t}=(1-rho_f)f_cb+rho_f f_{cb,t-1}+s_f eps_{f,t}`; analogous `b_cb` rule | yes, extension | NOT-025, NOT-026, NOT-028 | DER-013 | no inspected Sims-Wu code | EG-007 |
| SEQ-014 | SRC-003 | PF-001 | Sims-Wu Section 5, Eq. (5.1) | Endogenous QE Taylor-type private-bond holding rule operative at the ZLB. | `f_{cb,t}=(1-rho_f)f_cb+rho_f f_{cb,t-1}+(1-rho_f)Psi_f[phi_pi(pi gap)+phi_y(output growth)]+s_f eps_{f,t}` | yes, extension | NOT-007, NOT-011, NOT-025, NOT-028, NOT-029 | DER-014 | no inspected Sims-Wu code | EG-008 |
| SEQ-015 | SRC-004 | PF-001 | SW Eq. (1) | Aggregate resource constraint. | `y_t=c_y c_t+i_y i_t+z_y z_t+eps^g_t` | yes, extension | NOT-011, NOT-016, NOT-030 | DER-015 | no inspected SW code | EG-009 |
| SEQ-016 | SRC-004 | PF-001 | SW Eq. (2) | Habit consumption Euler equation. | `c_t=c_1 c_{t-1}+(1-c_1)E_t c_{t+1}+c_2(l_t-E_t l_{t+1})-c_3(r_t-E_t pi_{t+1}+eps^b_t)` | yes, extension | NOT-001, NOT-004, NOT-005, NOT-007, NOT-031 | DER-016 | no inspected SW code | EG-010 |
| SEQ-017 | SRC-004 | PF-001 | SW Eq. (3) | Investment Euler equation. | `i_t=i_1 i_{t-1}+(1-i_1)E_t i_{t+1}+i_2 q_t+eps^i_t` | yes, extension | NOT-017, NOT-032, NOT-033 | DER-017 | no inspected SW code | EG-011 |
| SEQ-018 | SRC-004 | PF-001 | SW Eqs. (10), (13), (14) | Price Phillips curve, wage equation, and generalized Taylor rule. | SW price/wage/interest-rate block in log-linear notation. | yes, extension | NOT-005, NOT-007, NOT-011, NOT-034, NOT-035 | DER-018 | no inspected SW code | EG-012 |
| SEQ-019 | SRC-005 | PF-001 | BGS main text Eq. (1) and Appendix C.5 C.52 witness | BGS household utility and consumption Euler inherit SW-style habit structure. | BGS `C_i,t-h C_{t-1}` utility and linearized `c_t` Euler with `h/gamma`. | yes, project mapping | NOT-001, NOT-004, NOT-031, NOT-036 | DER-019 | CODE-003 partially maps to YAML consumption Euler | EG-013 |
| SEQ-020 | SRC-005 | PF-001 | BGS Appendix C.4 Eqs. (C.39)-(C.40); YAML `rn` and constraint `r=rn` | BGS notional policy rule and ZLB/max constraint. | BGS richer Taylor rule with inflation, output gap, output-gap growth, spread; `Rn_t=max(Rbar,R^s_t)` in paper; YAML `rn` plus constrained `r`. | yes, project mapping | NOT-005, NOT-007, NOT-011, NOT-012, NOT-014, NOT-037 | DER-020 | CB-009, CB-010 | EG-014 |
| SEQ-021 | SRC-005 | PF-001 | BGS Appendix C.4 Eq. (C.41) | Central bank liquidity AR(1). | `Ltilde_t=rho_cbl Ltilde_{t-1}+epsilon_CBL,t` | yes, project mapping | NOT-038, NOT-039 | DER-021 | CB-011 | EG-015 |
| SEQ-022 | SRC-005 | PF-001 | BGS Appendix C.4 Eqs. (C.42)-(C.43); YAML `eps_qe_b_GDP`, `eps_qe_k_GDP` | Exogenous QE AR(2) purchase processes. | `Ktilde_cb,t=rho_k1 Ktilde_{cb,t-1}+rho_k2 Ktilde_{cb,t-2}+eps_QEK,t`; analogous bonds | yes, project mapping | NOT-025, NOT-026, NOT-028 | DER-022 | CB-012 | EG-016 |
| SEQ-023 | SRC-005/SRC-003 | PF-001 | BGS Appendix I Eqs. (I.1)-(I.2), citing Sims-Wu | Endogenous BGS QE rules active at the ZLB. | BGS QE rules depend on `(r_t-r^n_t)-rho(r_{t-1}-r^n_{t-1})` plus autoregressive terms. | yes, project mapping | NOT-005, NOT-012, NOT-025, NOT-026, NOT-028, NOT-029 | DER-023 | CB-012 | EG-017 |
| SEQ-024 | SRC-005 | PF-001 | BGS main text Eq. (3), Appendix C banking witnesses C.22-C.31 | Bank balance sheet and intermediary incentive primitives. | `Q_t K^b_t+Q^b_t B^b_t=N_t+D_t+L^q_t`; incentive-constraint/value-function block. | yes, project mapping | NOT-024, NOT-026, NOT-040, NOT-041, NOT-042 | DER-024 | CODE-003 banking block | EG-018 |

## Displayed Equation Permission

No displayed equation may enter `foundation_chapters.tex` or thesis foundation prose unless its
`source_equation_id` already exists here and passes `source_equation_inventory_review.md`.

Simplified or stripped-down equations must be recorded as transformations of a specific
`source_equation_id`; the linked derivation row must explain what was dropped.

## Minimum Floors

| floor | measured_value | pass_fail | evidence |
| --- | --- | --- | --- |
| core source equations inventoried >= 90% of primary foundation core equations needed for project | 9 primary-core rows plus 15 extension/project rows | PASS_WITH_REVIEW_DEBT | Primary OBC/NK spine rows SEQ-001 through SEQ-009 are enough for pre-prose gate. |
| displayed-equation candidates with `source_equation_id` = 100% | N/A, no displayed prose equations yet | PASS | Stage 2 forbids prose. |
| broad claims without exact source location = 0 | 0 | PASS | Every row names equations/sections/code blocks. |

## Review Verdict Placeholder

This file cannot authorize foundation prose until `source_equation_inventory_review.md` returns
`ACCEPT`.
