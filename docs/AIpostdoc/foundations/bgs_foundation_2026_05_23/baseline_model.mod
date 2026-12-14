// Didactic no-QE New Keynesian ZLB baseline for BGS foundation package.
// Status: instructional alignment artifact only.
// Not run in this task. Not implementation-ready. Not a corrected BGS model.
// Purpose: provide a source-to-LaTeX-to-code anchor for the foundation chapters.

var y c i k q pi r rn mc z g;
varexo e_z e_g e_r e_i;

parameters beta sigma kappa phi_pi phi_y rho_r rho_z rho_g rho_i delta alpha;
parameters rho r_bar gamma_adj;

beta = 0.99;
sigma = 1.5;
kappa = 0.05;
phi_pi = 1.7;
phi_y = 0.125;
rho_r = 0.8;
rho_z = 0.9;
rho_g = 0.9;
rho_i = 0.7;
delta = 0.025;
alpha = 0.33;
rho = 0.8;
r_bar = 0;
gamma_adj = 6;

model;
  // Household Euler: foundation analogue of BGS C.52 without habit/labor-scale details.
  c = c(+1) - (1/sigma)*(r - pi(+1));

  // Investment-q relation: reduced analogue of BGS C.58.
  i = (i(-1) + beta*i(+1) + (1/gamma_adj)*q)/(1+beta) + e_i;

  // Capital accumulation: reduced analogue of BGS C.59.
  k = (1-delta)*k(-1) + delta*i;

  // Production and marginal cost: reduced analogues of BGS C.60-C.66.
  y = alpha*k(-1) + (1-alpha)*c + z;
  mc = y - z - alpha*k(-1);

  // New Keynesian Phillips curve: foundation analogue of BGS C.67.
  pi = beta*pi(+1) + kappa*mc;

  // Notional Taylor rule.
  rn = rho*rn(-1) + (1-rho)*(phi_pi*pi + phi_y*y) + e_r;

  // ZLB/OBC placeholder. Dynare itself needs OccBin/complementarity tooling for regimes;
  // this didactic line records the mathematical policy rule used in the foundation chapters.
  r = max(r_bar, rn);

  // Exogenous processes.
  z = rho_z*z(-1) + e_z;
  g = rho_g*g(-1) + e_g;
end;

initval;
  y = 0;
  c = 0;
  i = 0;
  k = 0;
  q = 0;
  pi = 0;
  r = 0;
  rn = 0;
  mc = 0;
  z = 0;
  g = 0;
end;

// No stoch_simul command: this file is not executed in the foundation pilot.

