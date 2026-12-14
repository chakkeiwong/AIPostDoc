# Phase 10a Round 8: Integrated Branch-Conditioned Equation Atlas

Date: 2026-05-17T00:37:43+05:00
Status: diagnostic source atlas. This is not a corrected model.

## Purpose

This atlas answers the previous audit failure directly: the final report needs an equation-by-
equation model object, not just labels such as "C.75 issue" or "C.57 issue." The atlas is built from
the broadest available diagnostic branch, rendered witnesses, source YAML, and prior derivation
packets.

## Branch Inventory

| Branch | Has `.mod` | Has equation JSON | Status |
| --- | --- | --- | --- |
| `bgs-branch-iter01-a` | False | False | branch_survived_for_static_evidence; diagnostic `.mod` not generated |
| `bgs-branch-iter01-b` | False | False | branch_blocked; diagnostic `.mod` not generated |
| `bgs-branch-iter01-c` | False | False | branch_pruned; diagnostic `.mod` not generated |
| `bgs-branch-iter02-a` | True | False | diagnostic_branch_survived_source_checks |
| `bgs-branch-iter02-b` | True | False | diagnostic_branch_survived_source_checks |
| `bgs-branch-iter03-a` | True | False | `diagnostic_branch_survived_source_checks`; not a corrected model. |
| `bgs-branch-iter03-b` | True | False | `diagnostic_branch_survived_as_yaml_shortcut_world`; not a corrected model. |
| `bgs-branch-iter03-c` | True | False | `diagnostic_branch_survived_as_review_debt_only`; not a corrected model. |
| `bgs-branch-iter05-a` | True | False | surrounding-closure diagnostic branch, not a corrected model. |
| `bgs-branch-iter06-a` | True | True | diagnostic_real_side_frontier_survived_minimal_shock_processes. This is diagnostic only. |
| `bgs-branch-iter06-b` | True | True | diagnostic_actual_side_frontier_survived_with_boundary_drivers. This is diagnostic only. |
| `bgs-branch-iter06-c` | True | True | diagnostic_output_gap_frontier_survived_with_flexible_boundary_drivers. This is diagnostic only. |
| `bgs-branch-iter07-a` | True | True | diagnostic_actual_household_labor_frontier_survived. Diagnostic only. |
| `bgs-branch-iter07-b` | True | True | diagnostic_yaml_parity_branch_survived_source_timing_smoke. Diagnostic only. |
| `bgs-branch-iter09-obc-max` | True | False | branch_report_without_status_line |
| `bgs-branch-iter09-obc-placeholder` | True | False | branch_report_without_status_line |
| `bgs-branch-iter09-obc-product` | True | False | branch_report_without_status_line |

## Rendered Witness Inventory

| Witness | Page | Objects | Path |
| --- | ---: | --- | --- |
| `bank_page49_balance_networth_entry` | 49 | C.22 bank balance sheet, C.24 old-bank net worth, C.25 new-bank net worth | `docs/AIpostdoc/run_records/phase10a_postdoc_round_06/equation_crops/bank_page49_balance_networth_entry.png` |
| `bank_page50_incentive_focs` | 50 | C.26 aggregate net worth, C.27 incentive constraint, C.28 value function, C.29-C.31 FOCs | `docs/AIpostdoc/run_records/phase10a_postdoc_round_06/equation_crops/bank_page50_incentive_focs.png` |
| `household_page54_c52_c56` | 54 | C.52 Euler equation, C.53 deposit rate, C.54 Fisher equation, C.55-C.56 portfolio FOCs | `docs/AIpostdoc/run_records/phase10a_postdoc_round_06/equation_crops/household_page54_c52_c56.png` |
| `real_side_page55_c57_c68` | 55 | C.57 MRS/habit, C.58 investment, C.59 capital accumulation, C.60-C.68 real-side equations | `docs/AIpostdoc/run_records/phase10a_postdoc_round_06/equation_crops/real_side_page55_c57_c68.png` |
| `bank_page56_c69_c71` | 56 | C.69-C.70 banking FOCs, C.71 linearized incentive-constraint FOC | `docs/AIpostdoc/run_records/phase10a_postdoc_round_06/equation_crops/bank_page56_c69_c71.png` |
| `bank_page57_c72_c81` | 57 | C.72-C.74 shadow values, C.75 SDF, C.76 old-bank law, C.77 new-bank law, C.80 lower bound | `docs/AIpostdoc/run_records/phase10a_postdoc_round_06/equation_crops/bank_page57_c72_c81.png` |

## Preferred Branch Equation Rows

Preferred branch: `bgs-branch-iter07-b`. The branch is used because it is the broadest local
source-backed diagnostic candidate. It remains diagnostic only.

| Eq | Tag | Status | Lead/Lag | Source Equation |
| --- | --- | --- | --- | --- |
| `eq_001` | `driver_utilization_boundary` | `diagnostic_source_equation` | `{"evidence_source": "source_heuristic", "value": {}}` | `cap = e_cap` |
| `eq_002` | `C52_consumption_euler_ricardian` | `local_evidence_aligned_pending_full_primitive_derivation` | `{"evidence_source": "source_heuristic", "value": {"Pi": [1], "c_r": [-1, 1], "l_r": [1]}}` | `c_r = (h/gamma)/(1+h/gamma)*c_r(-1) + (1/(1+h/gamma))*c_r(+1) + ((sig_c-1)*c_2/(sig_c*(1+h/gamma)))*(l_r-l_r(+1)) - (1-h/gamma)/(sig_c*(1+h/gamma))*(r-Pi(+1)+u)` |
| `eq_003` | `C52_h2m_consumption_rule` | `local_evidence_aligned_pending_full_primitive_derivation` | `{"evidence_source": "source_heuristic", "value": {}}` | `c_h2m = w + l_h2m` |
| `eq_004` | `C57_wage_mrs_ricardian` | `normalization_fork_h_over_gamma_in_branch_paper_C57_h_gamma_pending_source_resolution` | `{"evidence_source": "source_heuristic", "value": {"c_r": [-1]}}` | `wh = 1/(1-h/gamma)*(c_r-h/gamma*c_r(-1)) + sig_l*l_r` |
| `eq_005` | `C57_wage_mrs_h2m` | `normalization_fork_h_over_gamma_in_branch_paper_C57_h_gamma_pending_source_resolution` | `{"evidence_source": "source_heuristic", "value": {"c_h2m": [-1]}}` | `wh = 1/(1-h/gamma)*(c_h2m-h/gamma*c_h2m(-1)) + sig_l*l_h2m` |
| `eq_006` | `HH_labor_aggregation` | `diagnostic_source_equation` | `{"evidence_source": "source_heuristic", "value": {}}` | `l = lamda*l_h2m + (1-lamda)*l_r` |
| `eq_007` | `HH_consumption_aggregation` | `diagnostic_source_equation` | `{"evidence_source": "source_heuristic", "value": {}}` | `c = lamda*c_h2m + (1-lamda)*c_r` |
| `eq_008` | `C60_marginal_cost_actual_side` | `diagnostic_real_side_or_flexible_side_equation_pending_primitive_derivation` | `{"evidence_source": "source_heuristic", "value": {}}` | `mc = w - z + alpha*(l-keff)` |
| `eq_009` | `C58_investment_euler_actual_side` | `diagnostic_real_side_or_flexible_side_equation_pending_primitive_derivation` | `{"evidence_source": "source_heuristic", "value": {"i": [-1, 1]}}` | `i = (1/(1+betabar*gamma))*(i(-1) + betabar*gamma*i(+1) + (1/(gamma^2*phiss))*q) + eps_i` |
| `eq_010` | `C60_marginal_product_actual_side` | `diagnostic_real_side_or_flexible_side_equation_pending_primitive_derivation` | `{"evidence_source": "source_heuristic", "value": {}}` | `mpk = w + l - keff` |
| `eq_011` | `C61_effective_capital_actual_side` | `diagnostic_real_side_or_flexible_side_equation_pending_primitive_derivation` | `{"evidence_source": "source_heuristic", "value": {"k": [-1]}}` | `keff = k(-1) + cap` |
| `eq_012` | `C62_real_return_on_capital_actual_side` | `diagnostic_real_side_or_flexible_side_equation_pending_primitive_derivation` | `{"evidence_source": "source_heuristic", "value": {"q": [-1]}}` | `RK*rk = MC*MPK*(mc+y-keff) + (1-delta)*q - RK*q(-1)` |
| `eq_013` | `C64_capital_accumulation_actual_side` | `diagnostic_real_side_or_flexible_side_equation_pending_primitive_derivation` | `{"evidence_source": "source_heuristic", "value": {"k": [-1]}}` | `k = (1-k_1)*k(-1) + k_1*i + (1+betabar*gamma)*k_1*gamma^2*phiss*eps_i` |
| `eq_014` | `C67_nk_phillips_curve_actual_side` | `diagnostic_real_side_or_flexible_side_equation_pending_primitive_derivation` | `{"evidence_source": "source_heuristic", "value": {"Pi": [-1, 1]}}` | `Pi = (1/(1+betabar*gamma*i_p))*(betabar*gamma*Pi(+1) + i_p*Pi(-1) + kappa*mc) + eps_p` |
| `eq_015` | `C68_wage_phillips_curve_actual_side` | `diagnostic_real_side_or_flexible_side_equation_pending_primitive_derivation` | `{"evidence_source": "source_heuristic", "value": {"Pi": [-1, 1], "w": [-1, 1]}}` | `w = (1/(1+betabar*gamma))*w(-1) + (betabar*gamma/(1+betabar*gamma))*w(+1) + (i_w/(1+betabar*gamma))*Pi(-1) - (1+betabar*gamma*i_w)/(1+betabar*gamma)*Pi + (betabar*gamma)/(1+betabar*gamma)*Pi(+1) + kappa_w*(wh-w) + eps_w` |
| `eq_016` | `C66_resource_constraint_actual_side` | `diagnostic_real_side_or_flexible_side_equation_pending_primitive_derivation` | `{"evidence_source": "source_heuristic", "value": {}}` | `y = C_Y*c + I_Y*i + g + rkky*cap` |
| `eq_017` | `C65_production_actual_side` | `diagnostic_real_side_or_flexible_side_equation_pending_primitive_derivation` | `{"evidence_source": "source_heuristic", "value": {}}` | `y = Phi_p*(alpha*keff + (1-alpha)*l + z)` |
| `eq_018` | `C87_technology_process` | `diagnostic_source_equation` | `{"evidence_source": "source_heuristic", "value": {"z": [-1]}}` | `z = rho_z*z(-1) + e_z` |
| `eq_019` | `C89_price_markup_shock` | `diagnostic_source_equation` | `{"evidence_source": "source_heuristic", "value": {"e_p": [-1], "eps_p": [-1]}}` | `eps_p = rho_p*eps_p(-1) + e_p - mu_p*e_p(-1)` |
| `eq_020` | `C90_wage_markup_shock` | `diagnostic_source_equation` | `{"evidence_source": "source_heuristic", "value": {"e_w": [-1], "eps_w": [-1]}}` | `eps_w = rho_w*eps_w(-1) + e_w - mu_w*e_w(-1)` |
| `eq_021` | `C91_investment_efficiency_shock` | `diagnostic_source_equation` | `{"evidence_source": "source_heuristic", "value": {"eps_i": [-1]}}` | `eps_i = rho_i*eps_i(-1) + e_i` |
| `eq_022` | `C91b_monetary_policy_shock` | `diagnostic_source_equation` | `{"evidence_source": "source_heuristic", "value": {"eps_r": [-1]}}` | `eps_r = rho_r*eps_r(-1) + e_r` |
| `eq_023` | `driver_flexible_utilization_boundary` | `diagnostic_source_equation` | `{"evidence_source": "source_heuristic", "value": {}}` | `capf = e_capf` |
| `eq_024` | `F1_flexible_effective_capital` | `diagnostic_real_side_or_flexible_side_equation_pending_primitive_derivation` | `{"evidence_source": "source_heuristic", "value": {"kf": [-1]}}` | `keff_f = kf(-1) + capf` |
| `eq_025` | `F2_flexible_mpk_utilization` | `diagnostic_real_side_or_flexible_side_equation_pending_primitive_derivation` | `{"evidence_source": "source_heuristic", "value": {}}` | `mpkf = psi/(1-psi)*capf` |
| `eq_026` | `F3_flexible_mpk_production` | `diagnostic_real_side_or_flexible_side_equation_pending_primitive_derivation` | `{"evidence_source": "source_heuristic", "value": {}}` | `mpkf = wf + lf - keff_f` |
| `eq_027` | `F4_flexible_investment_euler` | `diagnostic_real_side_or_flexible_side_equation_pending_primitive_derivation` | `{"evidence_source": "source_heuristic", "value": {"i_f": [-1, 1]}}` | `i_f = (1/(1+betabar*gamma))*(i_f(-1) + betabar*gamma*i_f(+1) + (1/(gamma^2*phiss))*qf) + eps_i` |
| `eq_028` | `F5_flexible_capital_return` | `diagnostic_real_side_or_flexible_side_equation_pending_primitive_derivation` | `{"evidence_source": "source_heuristic", "value": {"qf": [-1]}}` | `RK*rkf = MC*MPK*(yf-keff_f) + (1-delta)*qf - RK*qf(-1)` |
| `eq_029` | `F6_flexible_capital_accumulation` | `diagnostic_real_side_or_flexible_side_equation_pending_primitive_derivation` | `{"evidence_source": "source_heuristic", "value": {"kf": [-1]}}` | `kf = (1-k_1)*kf(-1) + k_1*i_f + (1+betabar*gamma)*k_1*gamma^2*phiss*eps_i` |
| `eq_030` | `F7_flexible_return_link` | `diagnostic_real_side_or_flexible_side_equation_pending_primitive_derivation` | `{"evidence_source": "source_heuristic", "value": {"rkf": [1]}}` | `rrf + u = rkf(+1)` |
| `eq_031` | `F8_flexible_consumption_euler_ricardian` | `diagnostic_real_side_or_flexible_side_equation_pending_primitive_derivation` | `{"evidence_source": "source_heuristic", "value": {"cf_r": [-1, 1], "lf_r": [1]}}` | `cf_r = (h/gamma)/(1+h/gamma)*cf_r(-1) + (1/(1+h/gamma))*cf_r(+1) + ((sig_c-1)*c_2/(sig_c*(1+h/gamma)))*(lf_r-lf_r(+1)) - (1-h/gamma)/(sig_c*(1+h/gamma))*(rrf+u)` |
| `eq_032` | `F9_flexible_h2m_consumption_rule` | `diagnostic_real_side_or_flexible_side_equation_pending_primitive_derivation` | `{"evidence_source": "source_heuristic", "value": {}}` | `cf_h2m = wf + lf_h2m` |
| `eq_033` | `F10_flexible_wage_mrs_ricardian` | `normalization_fork_h_over_gamma_in_branch_paper_C57_h_gamma_pending_source_resolution` | `{"evidence_source": "source_heuristic", "value": {"cf_r": [-1]}}` | `wf = 1/(1-h/gamma)*(cf_r-h/gamma*cf_r(-1)) + sig_l*lf_r` |
| `eq_034` | `F11_flexible_wage_mrs_h2m` | `normalization_fork_h_over_gamma_in_branch_paper_C57_h_gamma_pending_source_resolution` | `{"evidence_source": "source_heuristic", "value": {"cf_h2m": [-1]}}` | `wf = 1/(1-h/gamma)*(cf_h2m-h/gamma*cf_h2m(-1)) + sig_l*lf_h2m` |
| `eq_035` | `F12_flexible_labor_aggregation` | `diagnostic_real_side_or_flexible_side_equation_pending_primitive_derivation` | `{"evidence_source": "source_heuristic", "value": {}}` | `lf = lamda*lf_h2m + (1-lamda)*lf_r` |
| `eq_036` | `F13_flexible_consumption_aggregation` | `diagnostic_real_side_or_flexible_side_equation_pending_primitive_derivation` | `{"evidence_source": "source_heuristic", "value": {}}` | `cf = lamda*cf_h2m + (1-lamda)*cf_r` |
| `eq_037` | `F14_flexible_resource_constraint` | `diagnostic_real_side_or_flexible_side_equation_pending_primitive_derivation` | `{"evidence_source": "source_heuristic", "value": {}}` | `yf = C_Y*cf + I_Y*i_f + g + rkky*capf` |
| `eq_038` | `F15_flexible_production` | `diagnostic_real_side_or_flexible_side_equation_pending_primitive_derivation` | `{"evidence_source": "source_heuristic", "value": {}}` | `yf = Phi_p*(alpha*keff_f + (1-alpha)*lf + z)` |
| `eq_039` | `F8_output_gap_definition` | `diagnostic_real_side_or_flexible_side_equation_pending_primitive_derivation` | `{"evidence_source": "source_heuristic", "value": {}}` | `y_gap = y - yf` |
| `eq_040` | `Definition_excess_return_capital` | `diagnostic_source_equation` | `{"evidence_source": "source_heuristic", "value": {"rk": [1]}}` | `excess_return_k = rk(+1) - rd` |
| `eq_041` | `Definition_excess_return_bond` | `diagnostic_source_equation` | `{"evidence_source": "source_heuristic", "value": {"rb": [1]}}` | `excess_return_b = rb(+1) - rd` |
| `eq_042` | `Definition_excess_return_capital_bond` | `diagnostic_source_equation` | `{"evidence_source": "source_heuristic", "value": {"rb": [1], "rk": [1]}}` | `excessreturnkb = rk(+1) - rb(+1)` |
| `eq_043` | `Definition_leverage` | `diagnostic_source_equation` | `{"evidence_source": "source_heuristic", "value": {}}` | `LEV*N_Y*(lev+n) = KB_Y*(q+kb) + QB*BB_Y*(qb+bb)` |
| `eq_044` | `Growth_output` | `diagnostic_source_equation` | `{"evidence_source": "source_heuristic", "value": {"y": [-1]}}` | `dy = y - y(-1)` |
| `eq_045` | `Growth_consumption` | `diagnostic_source_equation` | `{"evidence_source": "source_heuristic", "value": {"c": [-1]}}` | `dc = c - c(-1)` |
| `eq_046` | `Growth_investment` | `diagnostic_source_equation` | `{"evidence_source": "source_heuristic", "value": {"i": [-1]}}` | `di = i - i(-1)` |
| `eq_047` | `Growth_wage` | `diagnostic_source_equation` | `{"evidence_source": "source_heuristic", "value": {"w": [-1]}}` | `dw = w - w(-1)` |
| `eq_048` | `C88_government_spending_ar1` | `diagnostic_source_equation` | `{"evidence_source": "source_heuristic", "value": {"g": [-1]}}` | `g = rho_g*g(-1) + e_g + rho_gz*e_z` |
| `eq_049` | `C92_risk_premium_ar1` | `diagnostic_source_equation` | `{"evidence_source": "source_heuristic", "value": {"u": [-1]}}` | `u = rho_u*u(-1) + e_u` |
| `eq_050` | `HH_capital_share` | `local_portfolio_cost_route_supported_pending_full_household_block` | `{"evidence_source": "source_heuristic", "value": {"rk": [1]}}` | `pac*KH*kh = (RK/R)*(rk(+1)-rd)` |
| `eq_051` | `HH_bond_share` | `local_portfolio_cost_route_supported_pending_full_household_block` | `{"evidence_source": "source_heuristic", "value": {"rb": [1]}}` | `pac*BH*bh = (RB/R)*(rb(+1)-rd)` |
| `eq_052` | `C69_incentive_multiplier_foc` | `diagnostic_source_equation` | `{"evidence_source": "source_heuristic", "value": {}}` | `mu = LAMB_K/(LAMB_K-NU_K)*(nu_k-lamb_k)` |
| `eq_053` | `C70_bond_shadow_value_relative_to_capital` | `diagnostic_source_equation` | `{"evidence_source": "source_heuristic", "value": {}}` | `nu_b = nu_k - lamb_k` |
| `eq_054` | `C71_bank_asset_supply_or_incentive_foc` | `locally_coefficient_derived_static_foc_pending_global_admission` | `{"evidence_source": "source_heuristic", "value": {}}` | `(LAMB_K-NU_K)*KB_Y*(q+kb) - KB_Y*nu_k*NU_K + KB_Y*LAMB_K*lamb_k = QB*BB_Y*((NU_B-lamb_b)*(qb+bb) + nu_b*NU_B) + NU_N*N_Y*(nu_n+n) + (lamb_cbl+NU_CBL)*cbl` |
| `eq_055` | `C72_shadow_value_capital_assets` | `diagnostic_source_equation` | `{"evidence_source": "source_heuristic", "value": {"omeg": [1], "rk": [1]}}` | `nu_k*NU_K = betabar*OM*((RK-R)*omeg(+1) + rk(+1)*RK - rd*R)` |
| `eq_056` | `C73_shadow_value_government_bonds` | `diagnostic_source_equation` | `{"evidence_source": "source_heuristic", "value": {"omeg": [1], "rb": [1]}}` | `nu_b*NU_B = betabar*OM*((RB-R)*omeg(+1) + rb(+1)*RB - rd*R)` |
| `eq_057` | `C74_shadow_value_net_worth` | `diagnostic_source_equation` | `{"evidence_source": "source_heuristic", "value": {"omeg": [1]}}` | `nu_n = omeg(+1) + rd` |
| `eq_058` | `C75_banker_sdf_yaml_sign_world` | `diagnostic_source_equation` | `{"evidence_source": "source_heuristic", "value": {"rd": [-1]}}` | `omeg*OM = -rd(-1)*OM + theta*NU_N*((1+MU)*nu_n + MU*mu)` |
| `eq_059` | `C76_old_banker_networth_law` | `locally_coefficient_derived_with_lagged_balance_sheet_timing_pending_global_admission` | `{"evidence_source": "source_heuristic", "value": {"bb": [-1], "cbl": [-1], "kb": [-1], "n": [-1], "q": [-1], "qb": [-1], "rd": [-1]}}` | `n*N_Y = theta/gamma*(RK*KB_Y*rk +(RK-R)*KB_Y*(q(-1) + kb(-1)) + RB*QB*BB_Y*rb + (RB-R)*QB*BB_Y*(qb(-1) + bb(-1)) + (R-RCBL)/Y*cbl(-1) - R*D_Y*rd(-1)+ n(-1)*R*N_Y) + nn*N_N` |
| `eq_060` | `C77_new_banker_entry_paper_bank_held_world` | `surviving_branch_paper_bank_held_vs_yaml_aggregate_shortcut` | `{"evidence_source": "source_heuristic", "value": {"bb": [-1], "kb": [-1], "q": [-1], "qb": [-1]}}` | `nn*N_N = omega/gamma*(KB_Y*(q(-1)+kb(-1)) + QB*BB_Y*(qb(-1)+bb(-1)))` |
| `eq_061` | `C78_government_budget_constraint` | `diagnostic_source_equation` | `{"evidence_source": "source_heuristic", "value": {"b": [-1], "qb": [-1]}}` | `RB*QB*B_Y/gamma*(rb+qb(-1)+b(-1)) + G_Y*g - kap_tau*b(-1)*B_Y/gamma = QB*B_Y*(qb+b)` |
| `eq_062` | `C79_long_bond_return_yaml_primitive_world` | `diagnostic_source_equation` | `{"evidence_source": "source_heuristic", "value": {"qb": [-1]}}` | `RB*(rb+qb(-1)) = mat*qb` |
| `eq_063` | `C82_capital_market_clearing` | `diagnostic_source_equation` | `{"evidence_source": "source_heuristic", "value": {}}` | `k = KH/K*kh + KB/K*kb + eps_qe_k` |
| `eq_064` | `C83_bond_market_clearing` | `diagnostic_source_equation` | `{"evidence_source": "source_heuristic", "value": {}}` | `b = BH/B*bh + BB/B*bb + eps_qe_b` |
| `eq_065` | `C84_qe_capital_gdp_transform` | `diagnostic_source_equation` | `{"evidence_source": "source_heuristic", "value": {}}` | `eps_qe_k_GDP = K_Y/4*eps_qe_k` |
| `eq_066` | `C85_qe_bond_gdp_transform` | `diagnostic_source_equation` | `{"evidence_source": "source_heuristic", "value": {}}` | `eps_qe_b_GDP = QB*B_Y/4*eps_qe_b` |
| `eq_067` | `C93_divertibility_shock` | `diagnostic_source_equation` | `{"evidence_source": "source_heuristic", "value": {"lamb_k": [-1]}}` | `lamb_k = rho_lk*lamb_k(-1) + 10*e_lk` |
| `eq_068` | `C96_cbl_ar1` | `diagnostic_source_equation` | `{"evidence_source": "source_heuristic", "value": {"cbl": [-1]}}` | `cbl = rho_cbl*cbl(-1) + e_cbl` |
| `eq_069` | `Definition_aggregate_qe` | `diagnostic_source_equation` | `{"evidence_source": "source_heuristic", "value": {}}` | `qe_all = eps_qe_b_GDP + eps_qe_k_GDP + cbl` |
| `eq_070` | `C94_qe_capital_ar2_exogenous_world` | `diagnostic_source_equation` | `{"evidence_source": "source_heuristic", "value": {"eps_qe_k_GDP": [-2, -1]}}` | `eps_qe_k_GDP = rho_qe_k1*eps_qe_k_GDP(-1) + rho_qe_k2*eps_qe_k_GDP(-2) + e_qe_k` |
| `eq_071` | `C95_qe_bond_ar2_exogenous_world` | `diagnostic_source_equation` | `{"evidence_source": "source_heuristic", "value": {"eps_qe_b_GDP": [-2, -1]}}` | `eps_qe_b_GDP = rho_qe_b1*eps_qe_b_GDP(-1) + rho_qe_b2*eps_qe_b_GDP(-2) + e_qe_b` |
| `eq_072` | `Fisher_real_rate` | `diagnostic_policy_or_obc_surface_not_runtime_validated` | `{"evidence_source": "source_heuristic", "value": {"Pi": [1]}}` | `rr = r - Pi(+1)` |
| `eq_073` | `Deposit_return` | `diagnostic_policy_or_obc_surface_not_runtime_validated` | `{"evidence_source": "source_heuristic", "value": {}}` | `rd = rr + u` |
| `eq_074` | `Taylor_shadow_rate` | `diagnostic_policy_or_obc_surface_not_runtime_validated` | `{"evidence_source": "source_heuristic", "value": {"rk": [1], "rn": [-1], "y_gap": [-1]}}` | `rn = rho*rn(-1) + (1-rho)*(phi_pi*Pi + phi_y*y_gap + phi_dy*(y_gap-y_gap(-1)) + phi_sprd*(rd-rk(+1))) + eps_r` |
| `eq_075` | `OBC_source_constraint_placeholder` | `diagnostic_policy_or_obc_surface_not_runtime_validated` | `{"evidence_source": "source_heuristic", "value": {}}` | `r = rn` |

## Interpretation

Round 8 proves that a branch-conditioned model atlas can be generated automatically from existing
case-study artifacts. The atlas is sufficient for a blocked thesis dossier and for designing future
MCP tooling. It is not sufficient for a corrected BGS model because it is branch-conditioned,
source-heuristic, and lacks final primitive/data/runtime gates.
