// Diagnostic candidate branch for BGS forensic pilot.
// Status: diagnostic_candidate_mod, not a corrected model and not a full BGS implementation.
// Branch: bgs-branch-iter03-b.
// Purpose: source/timing/equation inventory for the YAML-literal aggregate-k/b banking shortcut branch.

var mu nu_b q kb qb bb cbl nu_k lamb_k nu_n n omeg rd rk rb nn k b;
varexo e_dummy;
parameters LAMB_K NU_K NU_B NU_N NU_CBL MU OM betabar theta gamma RK R RB QB BB_Y KB_Y RCBL Y D_Y N_Y N_N omega lamb_cbl lamb_b;

model;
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
  n*N_Y = theta/gamma*(RK*KB_Y*rk +(RK-R)*KB_Y*(q(-1) + kb(-1)) + RB*QB*BB_Y*rb + (RB-R)*QB*BB_Y*(qb(-1) + bb(-1)) + (R-RCBL)/Y*cbl(-1) - R*D_Y*rd(-1)+ n(-1)*R*N_Y) + nn*N_N;

  [name='C77_new_banker_entry_yaml_literal_world']
  nn*N_N = omega/gamma*(KB_Y*(q(-1)+k(-1)) + QB*BB_Y*(qb(-1)+b(-1)));
end;

// Placeholder parameter assignments are included only to support static source parsing and optional residual experiments.
// They are not calibrated to the paper or YAML package.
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
  k = 0;
  b = 0;
  e_dummy = 0;
end;
