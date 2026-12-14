// Diagnostic candidate branch for BGS forensic pilot.
// Status: surrounding_closure_slice_diagnostic, not a corrected model and not a full BGS implementation.
// Branch: bgs-branch-iter06-a.
// Purpose: test whether the dominant C.69-C.77 banking block can be connected
// to witnessed household portfolio, asset-market/QE, fiscal/bond, policy, and
// shock equations when u/g are closed by witnessed AR(1) processes and the
// remaining unreconstructed real-side drivers are explicitly exogenous.

var mu nu_b q kb qb bb cbl nu_k lamb_k nu_n n omeg rd rk rb nn
    kh bh k b eps_qe_k eps_qe_b eps_qe_k_GDP eps_qe_b_GDP
    rr r rn Pi y_gap g u;

varexo e_lk e_cbl e_qe_b e_qe_k e_q e_rk e_pi e_y_gap e_u e_g e_z e_r;

parameters LAMB_K NU_K NU_B NU_N NU_CBL MU OM betabar theta gamma RK R RB QB
    BB_Y KB_Y RCBL Y D_Y N_Y N_N omega lamb_cbl lamb_b pac KH BH K B KB BB
    G_Y B_Y kap_tau mat rho_lk rho_cbl rho_qe_b1 rho_qe_b2 rho_qe_k1 rho_qe_k2
    K_Y rho phi_pi phi_y phi_dy phi_sprd rho_u rho_g rho_gz;

model;
  // Explicitly exogenous real-side/policy drivers for this diagnostic slice.
  [name='driver_capital_price']
  q = e_q;

  [name='driver_capital_return']
  rk = e_rk;

  [name='driver_inflation']
  Pi = e_pi;

  [name='driver_output_gap']
  y_gap = e_y_gap;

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
    + phi_sprd*(rd-rk(+1))) + e_r;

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
  e_lk = 0;
  e_cbl = 0;
  e_qe_b = 0;
  e_qe_k = 0;
  e_q = 0;
  e_rk = 0;
  e_pi = 0;
  e_y_gap = 0;
  e_u = 0;
  e_g = 0;
  e_z = 0;
  e_r = 0;
end;
