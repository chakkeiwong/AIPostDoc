// Diagnostic candidate branch for BGS forensic pilot.
// Status: diagnostic_candidate_mod, not a corrected model and not a full BGS implementation.
// Branch: bgs-branch-iter02-b.
// Purpose: source/timing/equation inventory for the literal YAML C.77 aggregate-k/b witness world.

var n nn rk rb q kb qb bb cbl rd k b;
varexo e_dummy;
parameters theta gamma RK R RB QB BB_Y KB_Y RCBL Y D_Y N_Y N_N omega;

model;
  [name='C76_visual_page_yaml_bank_networth_law']
  n*N_Y = theta/gamma*(RK*KB_Y*rk +(RK-R)*KB_Y*(q(-1) + kb(-1)) + RB*QB*BB_Y*rb + (RB-R)*QB*BB_Y*(qb(-1) + bb(-1)) + (R-RCBL)/Y*cbl(-1) - R*D_Y*rd(-1)+ n(-1)*R*N_Y) + nn*N_N;

  [name='C77_new_banker_entry_yaml_literal_world']
  nn*N_N = omega/gamma*(KB_Y*(q(-1)+k(-1)) + QB*BB_Y*(qb(-1)+b(-1)));
end;

// Placeholder parameter assignments are included only to support static source parsing and optional residual experiments.
// They are not calibrated to the paper or YAML package.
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

initval;
  n = 0;
  nn = 0;
  rk = 0;
  rb = 0;
  q = 0;
  kb = 0;
  qb = 0;
  bb = 0;
  cbl = 0;
  rd = 0;
  k = 0;
  b = 0;
  e_dummy = 0;
end;
