// Diagnostic candidate branch for BGS forensic pilot.
// Status: surrounding_closure_slice_diagnostic, not a corrected model and not a full BGS implementation.
// Branch: bgs-branch-iter07-b.
// Purpose: test whether the dominant C.69-C.77 banking block can be connected
// to witnessed household portfolio, asset-market/QE, fiscal/bond, policy, and
// shock equations when actual-side and flexible-side household/resource/
// production/wage equations replace most remaining real-side boundary drivers.
// Some labor-type variables remain explicit diagnostic boundary drivers.

var mu nu_b q kb qb bb cbl nu_k lamb_k nu_n n omeg rd rk rb nn
    kh bh k b eps_qe_k eps_qe_b eps_qe_k_GDP eps_qe_b_GDP
    rr r rn Pi y_gap g u i keff mc mpk cap eps_p eps_i eps_w z y w l
    c c_r c_h2m l_r l_h2m wh
    yf qf rkf i_f kf keff_f capf mpkf wf lf rrf cf cf_r cf_h2m lf_r lf_h2m
    dy dc di dw excess_return_k excess_return_b excessreturnkb lev qe_all eps_r;

varexo e_lk e_cbl e_qe_b e_qe_k e_i e_p e_u e_g e_z e_r
    e_cap e_capf e_w;

parameters LAMB_K NU_K NU_B NU_N NU_CBL MU OM betabar theta gamma RK R RB QB
    BB_Y KB_Y RCBL Y D_Y N_Y N_N omega lamb_cbl lamb_b pac KH BH K B KB BB
    G_Y B_Y kap_tau mat rho_lk rho_cbl rho_qe_b1 rho_qe_b2 rho_qe_k1 rho_qe_k2
    K_Y rho phi_pi phi_y phi_dy phi_sprd rho_u rho_g rho_gz rho_i rho_p rho_z rho_r
    rho_w mu_p mu_w phiss MC MPK delta psi kappa i_p k_1 alpha Phi_p
    C_Y I_Y rkky h sig_c c_2 sig_l lamda i_w kappa_w LEV;

model;
  // Explicitly exogenous real-side/policy drivers for this diagnostic slice.
  [name='driver_utilization_boundary']
  cap = e_cap;

  [name='C52_consumption_euler_ricardian']
  c_r = (h/gamma)/(1+h/gamma)*c_r(-1) + (1/(1+h/gamma))*c_r(+1)
    + ((sig_c-1)*c_2/(sig_c*(1+h/gamma)))*(l_r-l_r(+1))
    - (1-h/gamma)/(sig_c*(1+h/gamma))*(r-Pi(+1)+u);

  [name='C52_h2m_consumption_rule']
  c_h2m = w + l_h2m;

  [name='C57_wage_mrs_ricardian']
  wh = 1/(1-h/gamma)*(c_r-h/gamma*c_r(-1)) + sig_l*l_r;

  [name='C57_wage_mrs_h2m']
  wh = 1/(1-h/gamma)*(c_h2m-h/gamma*c_h2m(-1)) + sig_l*l_h2m;

  [name='HH_labor_aggregation']
  l = lamda*l_h2m + (1-lamda)*l_r;

  [name='HH_consumption_aggregation']
  c = lamda*c_h2m + (1-lamda)*c_r;

  [name='C60_marginal_cost_actual_side']
  mc = w - z + alpha*(l-keff);

  [name='C58_investment_euler_actual_side']
  i = (1/(1+betabar*gamma))*(i(-1) + betabar*gamma*i(+1) + (1/(gamma^2*phiss))*q) + eps_i;

  [name='C60_marginal_product_actual_side']
  mpk = w + l - keff;

  [name='C61_effective_capital_actual_side']
  keff = k(-1) + cap;

  [name='C62_real_return_on_capital_actual_side']
  RK*rk = MC*MPK*(mc+y-keff) + (1-delta)*q - RK*q(-1);

  [name='C64_capital_accumulation_actual_side']
  k = (1-k_1)*k(-1) + k_1*i + (1+betabar*gamma)*k_1*gamma^2*phiss*eps_i;

  [name='C67_nk_phillips_curve_actual_side']
  Pi = (1/(1+betabar*gamma*i_p))*(betabar*gamma*Pi(+1) + i_p*Pi(-1) + kappa*mc) + eps_p;

  [name='C68_wage_phillips_curve_actual_side']
  w = (1/(1+betabar*gamma))*w(-1) + (betabar*gamma/(1+betabar*gamma))*w(+1)
    + (i_w/(1+betabar*gamma))*Pi(-1) - (1+betabar*gamma*i_w)/(1+betabar*gamma)*Pi
    + (betabar*gamma)/(1+betabar*gamma)*Pi(+1) + kappa_w*(wh-w) + eps_w;

  [name='C66_resource_constraint_actual_side']
  y = C_Y*c + I_Y*i + g + rkky*cap;

  [name='C65_production_actual_side']
  y = Phi_p*(alpha*keff + (1-alpha)*l + z);

  [name='C87_technology_process']
  z = rho_z*z(-1) + e_z;

  [name='C89_price_markup_shock']
  eps_p = rho_p*eps_p(-1) + e_p - mu_p*e_p(-1);

  [name='C90_wage_markup_shock']
  eps_w = rho_w*eps_w(-1) + e_w - mu_w*e_w(-1);

  [name='C91_investment_efficiency_shock']
  eps_i = rho_i*eps_i(-1) + e_i;

  [name='C91b_monetary_policy_shock']
  eps_r = rho_r*eps_r(-1) + e_r;

  [name='driver_flexible_utilization_boundary']
  capf = e_capf;

  [name='F1_flexible_effective_capital']
  keff_f = kf(-1) + capf;

  [name='F2_flexible_mpk_utilization']
  mpkf = psi/(1-psi)*capf;

  [name='F3_flexible_mpk_production']
  mpkf = wf + lf - keff_f;

  [name='F4_flexible_investment_euler']
  i_f = (1/(1+betabar*gamma))*(i_f(-1) + betabar*gamma*i_f(+1) + (1/(gamma^2*phiss))*qf) + eps_i;

  [name='F5_flexible_capital_return']
  RK*rkf = MC*MPK*(yf-keff_f) + (1-delta)*qf - RK*qf(-1);

  [name='F6_flexible_capital_accumulation']
  kf = (1-k_1)*kf(-1) + k_1*i_f + (1+betabar*gamma)*k_1*gamma^2*phiss*eps_i;

  [name='F7_flexible_return_link']
  rrf + u = rkf(+1);

  [name='F8_flexible_consumption_euler_ricardian']
  cf_r = (h/gamma)/(1+h/gamma)*cf_r(-1) + (1/(1+h/gamma))*cf_r(+1)
    + ((sig_c-1)*c_2/(sig_c*(1+h/gamma)))*(lf_r-lf_r(+1))
    - (1-h/gamma)/(sig_c*(1+h/gamma))*(rrf+u);

  [name='F9_flexible_h2m_consumption_rule']
  cf_h2m = wf + lf_h2m;

  [name='F10_flexible_wage_mrs_ricardian']
  wf = 1/(1-h/gamma)*(cf_r-h/gamma*cf_r(-1)) + sig_l*lf_r;

  [name='F11_flexible_wage_mrs_h2m']
  wf = 1/(1-h/gamma)*(cf_h2m-h/gamma*cf_h2m(-1)) + sig_l*lf_h2m;

  [name='F12_flexible_labor_aggregation']
  lf = lamda*lf_h2m + (1-lamda)*lf_r;

  [name='F13_flexible_consumption_aggregation']
  cf = lamda*cf_h2m + (1-lamda)*cf_r;

  [name='F14_flexible_resource_constraint']
  yf = C_Y*cf + I_Y*i_f + g + rkky*capf;

  [name='F15_flexible_production']
  yf = Phi_p*(alpha*keff_f + (1-alpha)*lf + z);

  [name='F8_output_gap_definition']
  y_gap = y - yf;

  [name='Definition_excess_return_capital']
  excess_return_k = rk(+1) - rd;

  [name='Definition_excess_return_bond']
  excess_return_b = rb(+1) - rd;

  [name='Definition_excess_return_capital_bond']
  excessreturnkb = rk(+1) - rb(+1);

  [name='Definition_leverage']
  LEV*N_Y*(lev+n) = KB_Y*(q+kb) + QB*BB_Y*(qb+bb);

  [name='Growth_output']
  dy = y - y(-1);

  [name='Growth_consumption']
  dc = c - c(-1);

  [name='Growth_investment']
  di = i - i(-1);

  [name='Growth_wage']
  dw = w - w(-1);

  [name='C88_government_spending_ar1']
  g = rho_g*g(-1) + e_g + rho_gz*e_z;

  [name='C92_risk_premium_ar1']
  u = rho_u*u(-1) + e_u;

  // Household portfolio shares, YAML lines 34-35 / paper C.55-C.56.
  [name='HH_capital_share']
  pac*KH*kh = (RK/R)*(rk(+1)-rd);

  [name='HH_bond_share']
  pac*BH*bh = (RB/R)*(rb(+1)-rd);

  // Banking block, dominant iter04-a choices.
  [name='C69_incentive_multiplier_foc']
  mu = LAMB_K/(LAMB_K-NU_K)*(nu_k-lamb_k);

  [name='C70_bond_shadow_value_relative_to_capital']
  nu_b = nu_k - lamb_k;

  [name='C71_bank_asset_supply_or_incentive_foc']
  (LAMB_K-NU_K)*KB_Y*(q+kb) - KB_Y*nu_k*NU_K + KB_Y*LAMB_K*lamb_k =
    QB*BB_Y*((NU_B-lamb_b)*(qb+bb) + nu_b*NU_B) + NU_N*N_Y*(nu_n+n) + (lamb_cbl+NU_CBL)*cbl;

  [name='C72_shadow_value_capital_assets']
  nu_k*NU_K = betabar*OM*((RK-R)*omeg(+1) + rk(+1)*RK - rd*R);

  [name='C73_shadow_value_government_bonds']
  nu_b*NU_B = betabar*OM*((RB-R)*omeg(+1) + rb(+1)*RB - rd*R);

  [name='C74_shadow_value_net_worth']
  nu_n = omeg(+1) + rd;

  [name='C75_banker_sdf_yaml_sign_world']
  omeg*OM = -rd(-1)*OM + theta*NU_N*((1+MU)*nu_n + MU*mu);

  [name='C76_old_banker_networth_law']
  n*N_Y = theta/gamma*(RK*KB_Y*rk +(RK-R)*KB_Y*(q(-1) + kb(-1)) + RB*QB*BB_Y*rb
    + (RB-R)*QB*BB_Y*(qb(-1) + bb(-1)) + (R-RCBL)/Y*cbl(-1)
    - R*D_Y*rd(-1)+ n(-1)*R*N_Y) + nn*N_N;

  [name='C77_new_banker_entry_paper_bank_held_world']
  nn*N_N = omega/gamma*(KB_Y*(q(-1)+kb(-1)) + QB*BB_Y*(qb(-1)+bb(-1)));

  // Fiscal, long-bond, and market-clearing closure witnesses.
  [name='C78_government_budget_constraint']
  RB*QB*B_Y/gamma*(rb+qb(-1)+b(-1)) + G_Y*g - kap_tau*b(-1)*B_Y/gamma =
    QB*B_Y*(qb+b);

  [name='C79_long_bond_return_yaml_primitive_world']
  RB*(rb+qb(-1)) = mat*qb;

  [name='C82_capital_market_clearing']
  k = KH/K*kh + KB/K*kb + eps_qe_k;

  [name='C83_bond_market_clearing']
  b = BH/B*bh + BB/B*bb + eps_qe_b;

  // QE measurement transforms and exogenous-policy processes.
  [name='C84_qe_capital_gdp_transform']
  eps_qe_k_GDP = K_Y/4*eps_qe_k;

  [name='C85_qe_bond_gdp_transform']
  eps_qe_b_GDP = QB*B_Y/4*eps_qe_b;

  [name='C93_divertibility_shock']
  lamb_k = rho_lk*lamb_k(-1) + 10*e_lk;

  [name='C96_cbl_ar1']
  cbl = rho_cbl*cbl(-1) + e_cbl;

  [name='Definition_aggregate_qe']
  qe_all = eps_qe_b_GDP + eps_qe_k_GDP + cbl;

  [name='C94_qe_capital_ar2_exogenous_world']
  eps_qe_k_GDP = rho_qe_k1*eps_qe_k_GDP(-1) + rho_qe_k2*eps_qe_k_GDP(-2) + e_qe_k;

  [name='C95_qe_bond_ar2_exogenous_world']
  eps_qe_b_GDP = rho_qe_b1*eps_qe_b_GDP(-1) + rho_qe_b2*eps_qe_b_GDP(-2) + e_qe_b;

  // Policy/Fisher block. OBC runtime semantics are not tested here.
  [name='Fisher_real_rate']
  rr = r - Pi(+1);

  [name='Deposit_return']
  rd = rr + u;

  [name='Taylor_shadow_rate']
  rn = rho*rn(-1) + (1-rho)*(phi_pi*Pi + phi_y*y_gap + phi_dy*(y_gap-y_gap(-1))
    + phi_sprd*(rd-rk(+1))) + eps_r;

  [name='OBC_source_constraint_placeholder']
  r = rn;
end;

// Placeholder parameter assignments are included only to support static source
// parsing and optional residual experiments. They are not calibrated to the
// paper or YAML package.
LAMB_K = 0.5;
NU_K = 0.2;
NU_B = 0.1;
NU_N = 1.0;
NU_CBL = 0.05;
MU = 0.3;
OM = 1.0;
betabar = 1.0;
theta = 0.95;
gamma = 1.0;
MC = 1.0;
MPK = 0.3;
RK = 1.01;
R = 1.0;
RB = 1.005;
QB = 1.0;
BB_Y = 0.25;
KB_Y = 5.0;
RCBL = 1.0;
Y = 1.0;
D_Y = 2.0;
N_Y = 3.0;
N_N = 0.1;
omega = 0.02;
lamb_cbl = 0.1;
lamb_b = 0.05;
pac = 1.0;
KH = 5.0;
BH = 2.0;
K = 10.0;
B = 8.0;
KB = 5.0;
BB = 2.0;
G_Y = 0.18;
B_Y = 3.0;
kap_tau = 0.1;
mat = 0.975;
rho_lk = 0.9;
rho_cbl = 0.5;
rho_qe_b1 = 1.5;
rho_qe_b2 = -0.5;
rho_qe_k1 = 1.5;
rho_qe_k2 = -0.5;
K_Y = 10.0;
rho = 0.8;
phi_pi = 1.7;
phi_y = 0.125;
phi_dy = 0.125;
phi_sprd = 0.0;
rho_u = 0.85;
rho_g = 0.85;
rho_gz = 0.0;
rho_i = 0.3;
rho_p = 0.3;
rho_r = 0.5;
mu_p = 0.1;
mu_w = 0.1;
phiss = 1.0;
delta = 0.025;
psi = 0.5;
kappa = 0.05;
i_p = 0.5;
k_1 = 0.1;
rho_z = 0.9;
rho_w = 0.3;
alpha = 0.33;
Phi_p = 1.0;
C_Y = 0.6;
I_Y = 0.22;
rkky = 0.02;
h = 0.5;
sig_c = 1.5;
c_2 = 1.0;
sig_l = 2.0;
lamda = 0.25;
i_w = 0.5;
kappa_w = 0.05;
LEV = 4.0;

initval;
  mu = 0;
  nu_b = 0;
  q = 0;
  kb = 0;
  qb = 0;
  bb = 0;
  cbl = 0;
  nu_k = 0;
  lamb_k = 0;
  nu_n = 0;
  n = 0;
  omeg = 0;
  rd = 0;
  rk = 0;
  rb = 0;
  nn = 0;
  kh = 0;
  bh = 0;
  k = 0;
  b = 0;
  eps_qe_k = 0;
  eps_qe_b = 0;
  eps_qe_k_GDP = 0;
  eps_qe_b_GDP = 0;
  rr = 0;
  r = 0;
  rn = 0;
  Pi = 0;
  y_gap = 0;
  g = 0;
  u = 0;
  i = 0;
  keff = 0;
  mc = 0;
  mpk = 0;
  cap = 0;
  eps_p = 0;
  eps_i = 0;
  eps_w = 0;
  z = 0;
  y = 0;
  w = 0;
  l = 0;
  c = 0;
  c_r = 0;
  c_h2m = 0;
  l_r = 0;
  l_h2m = 0;
  wh = 0;
  e_lk = 0;
  e_cbl = 0;
  e_qe_b = 0;
  e_qe_k = 0;
  e_i = 0;
  e_p = 0;
  e_u = 0;
  e_g = 0;
  e_z = 0;
  e_r = 0;
  e_cap = 0;
  e_w = 0;
  yf = 0;
  qf = 0;
  rkf = 0;
  i_f = 0;
  kf = 0;
  keff_f = 0;
  capf = 0;
  mpkf = 0;
  wf = 0;
  lf = 0;
  rrf = 0;
  cf = 0;
  cf_r = 0;
  cf_h2m = 0;
  lf_r = 0;
  lf_h2m = 0;
  e_capf = 0;
  dy = 0;
  dc = 0;
  di = 0;
  dw = 0;
  excess_return_k = 0;
  excess_return_b = 0;
  excessreturnkb = 0;
  lev = 0;
  qe_all = 0;
  eps_r = 0;
end;
