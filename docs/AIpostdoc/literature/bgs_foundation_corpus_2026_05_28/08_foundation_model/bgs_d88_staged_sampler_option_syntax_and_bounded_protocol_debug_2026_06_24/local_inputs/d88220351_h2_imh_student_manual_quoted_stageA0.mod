// D88 staged sampler/proposal protocol debug.
// stem = d88220351_h2_imh_student_manual_quoted_stageA0
// candidate_id = H2_total_incentive_zero
// interpretation = lamb_cbl=0 and NU_CBL=0; lagged CBL cashflow retained
// sampler_family = imh_student; variant = imh_student_manual_quoted; method = independent_metropolis_hastings.
// sampler_purpose = independent MH heavy-tailed proposal diagnostic
// stage = stageA0; mh_replic = 40; mh_nblocks = 2; mh_jscale = 0.15.
// timeout_label = preprocessor_only
// backend = lyapunov_db documented doubling backend from D85.
// No source YAML/data/model edits. No shock/counterfactual/final BGS truth claim.
// D86 H2/H3 posterior-protocol preflight.
// stem = d86053240f15_h2_mh4000
// candidate_id = H2_total_incentive_zero
// interpretation = lamb_cbl=0 and NU_CBL=0; lagged CBL cashflow retained
// backend = lyapunov_db documented doubling backend from D85.
// mode = mh4000; mh_replic = 4000; mh_nblocks = 2; mh_jscale = 0.15; lik_init = 2.
// No source YAML/data/model edits. No shocks/counterfactuals/final BGS truth claim.
// D85H clean documented Lyapunov-backend replay.
// stem = d85h031024_h2gdp0_db
// candidate_id = H2_total_incentive_zero_clean_lyapunov_db
// backend = lyapunov_db documented doubling backend.
// Generated driver sets options_.lyapunov_db before estimation.
// Fresh package-local artifacts only. No source YAML/data/model edits.
// No posterior convergence, economic, shock, counterfactual, or final-truth claim.
// D76 package-local D75-D matched-H no-MCMC replay.
// Starts from D75-D d75d_joint.mod, uses saved D75-D mode, source data copy, mh_replic=0, lik_init=1.
// No source YAML/data/model edit. No posterior, convergence, shock, counterfactual, or final truth claim.
// D75 fixed-low lamb_cbl finite-family sensitivity.
// Node card: node_cards/d75_node_002_fixed_low_lamb_cbl_sensitivity.md
// variant_id = d75d_joint_phiy_lev_pac_theta_lcbl_fixed0149
// purpose = One conditional integration probe: active phi_y/LEV/pac/theta with lamb_cbl fixed at paper-posterior proxy 0.149.
// Bounded mode/covariance diagnostic only; no posterior/convergence/final-truth claim.
// D74 final matched finite-family candidate: d74_d64_matched_finite_family.
// Family: D64 active pac/theta family with fixed phi_y, LEV, lamb_cbl, zeta_w, rho_i, rho_w, rho_z.
// Adds calibrated observable measurement variances matching pydsge filter.R.
// Uses lik_init=1 for objective-accounting comparison and mh_replic=0.
// No source YAML/data/model edit. No posterior/MCMC/convergence claim.
// D64 bounded mechanics candidate from D64-H integrated finite/PD mode.
// node_card = node_cards/d64_node_005_integrated_candidate_mechanics.md
// Nonclaim: mechanics only; no posterior/convergence/final BGS truth claim.
// D64 source-backed remaining-active support debug variant.
// variant_id = d64i_integrated_candidate_mh40
// node_card = node_cards/d64_node_004_coupling_isolation.md
// purpose = Integrated active pac and active theta with phi_y and LEV fixed at D63 finite/PD mode values.
// Nonclaim: bounded diagnostic only; no posterior/final BGS truth claim.
// D63 bounded mechanics candidate from D62 best source-calibrated partial candidate.
// node_card = node_cards/d63_node_001_bounded_mh_mechanics_confirmation.md
// Nonclaim: mechanics only; no posterior/convergence/final BGS truth claim.
// D62 source-first wage/PAC repair variant.
// variant_id = d63_candidate_mh40
// node_card = node_cards/d62_node_003_source_calibrated_phi_y_lev_integration.md
// purpose = Joint active phi_y and LEV integration check under source zeta_w/lamb_cbl support.
// Nonclaim: bounded diagnostic only; no posterior/final BGS truth claim.
// D61 source-phi_y policy-identification node.
// variant_id = d61c_phiy_active_sbri_rw_rzfix
// node_card = node_cards/d61_node_001_source_phi_y_policy_identification_repair.md
// purpose = Active phi_y with source rho_i plus joint source rho_w/rho_z support after D61-B migrated to rho_z.
// Nonclaim: bounded diagnostic only; no posterior/final BGS truth claim.
// Executable convergence-ladder candidate generated from BASE-A.
// candidate_id = cand_l64a_l68a_eq8a
// branch_vector = L64-A,L68-A,EQ8-A
// D56F PACKAGE-LOCAL BRIDGE: dynamic parafunc boundary diagnostic; frozen=lamb_cbl,rho_g.
// FORBIDDEN: source edits, production posterior claims, shock extraction, counterfactuals, final claims.
// Date: 2026-06-13
//
// FIRST_DRAFT_ONLY_RESIDUAL_ENTRY
// AUTHORIZED_RESIDUAL_ONLY_RUNTIME_GATE_2026_06_13
// YAML_AS_TARGET_WITNESS_NOT_ORACLE
// BRANCH_TRUTH_NOT_CERTIFIED
// RUNTIME_RESID_ONLY_BOUNDARY
//
// This file is a planning-leading model-file draft, not a corrected BGS model.
// Active planning branches:
//   L64-A_CODE_EULER_NEGATIVE_RD_LAG
//   L68-A_BANK_HELD_KB_BB
//   EQ8-A_BGS_SOURCE_YAML_FACTOR
// Retained branches and comparators are documented in branch_sidecar.md.
// Guard statuses are documented in guard_sidecar.md and cbl_unit_ledger.md.
//
// Authorized in this D56-C isolated package:
//   DYNARE_PREPROCESSOR
//   DYNARE_OCTAVE_STEADY_CHECK_AS_PART_OF_ESTIMATION_PREFLIGHT
//   DYNARE_ESTIMATION_MODE_COVARIANCE_PROTOCOL
//   DYNARE_SHORT_CONFIRMATION_MCMC_ONLY_IF_REAL_MODE_COVARIANCE_PASSES
// Forbidden in this D56-C package:
//   NO_SOURCE_YAML_DATA_MODEL_EDIT
//   NO_PRODUCTION_OR_LONG_POSTERIOR
//   NO_SHOCK_EXTRACTION
//   NO_COUNTERFACTUAL
//   NO_BRANCH_DEMOTION_OR_TRUTH_CLAIM
//   NO_BGS_CORRECTNESS_CLAIM

var
  GDP Cons Inv Lab Infl Wage FFR CB_Bonds_10Y CBL CB_Loans GZSpread
  excessreturnkb wh dy dc di dw rd mu kh bh kb bb nu_n rr w mc cap mpk r rn
  keff q c c_h2m c_r i y l l_h2m l_r Pi k z u g eps_p eps_w eps_r eps_i
  rk eps_qe_b eps_qe_b_GDP eps_qe_k eps_qe_k_GDP rb n nn nu_k nu_b b omeg qb
  excess_return_k excess_return_b lev cbl qe_all wf lf lf_h2m lf_r keff_f mpkf
  capf i_f qf rkf yf kf cf cf_h2m cf_r rrf y_gap lamb_k;

varexo
  e_z e_u e_g e_i e_r e_p e_w e_lk e_qe_b e_qe_k e_cbl;

parameters
  MC gamma lamb_p beta PI betabar RN RCBL R RB RK MPK W k_1 I_K L_K K_Y I_Y
  C_Y rkky c_2 wly conster kappa kappa_w QB BH_Y BB_Y KH_Y KB_Y N_Y D_Y
  N_O N_N omega asset_growth OM NU_N NU_B NU_K LAMB_K lamb_b MU NU_CBL
  x_bar Y C N B K BB KB BH KH rho_qe_b1 rho_qe_k1 rho_qe_b2 rho_qe_k2
  delta lamb_w G_Y epsilon kap_tau theta mat r_c lamb_cbl elb_level B_Y
  LEV mean_spread mean_term_spread trend mean_l mean_Pi lamda pac L tpr_beta
  alpha sig_c sig_l Phi_p phiss h zeta_w zeta_p i_w i_p psi phi_pi phi_y
  phi_dy phi_sprd phi_qeb phi_qek rho rho_z rho_u rho_g rho_i rho_r rho_p
  rho_w rho_lk rho_cbl rootb1 rootb2 rootk1 rootk2 mu_w mu_p rho_gz sig_z
  sig_u sig_g sig_i sig_r sig_p sig_w sig_lk sig_qe_b sig_cbl sig_qe_k;

// Base calibration copied from the BGS YAML target witness for static drafting.
// These assignments are not a steady-state or runtime certificate.
delta = 0.025;
lamb_w = 1.1;
G_Y = 0.18;
epsilon = 10;
kap_tau = 0.1;
theta = 0.823; // D64 active-row start assignment for d64i_integrated_candidate_mh40
mat = 0.975;
r_c = 0.04;
lamb_cbl = 0; // D85H H2_total_incentive_zero_clean_lyapunov_db
elb_level = 0.05;
B_Y = 3.152;
LEV = 1.298515716540152; // D75 active-row start for d75d_joint_phiy_lev_pac_theta_lcbl_fixed0149
mean_spread = 0.5739; // D59 Node 006 isolated source-fixed value
mean_term_spread = 0.1975; // D61 source-backed fixed support for d61c_phiy_active_sbri_rw_rzfix
trend = 0.4123;
mean_l = 0;
mean_Pi = 0.5475;
lamda = 0.0;
pac = 0.572; // D64 active-row start assignment for d64i_integrated_candidate_mh40
L = 0.33;
tpr_beta = 0.25;
alpha = 0.1901;
sig_c = 1.5;
sig_l = 1.5;
Phi_p = 1.8;
phiss = 6;
h = 0.7;
zeta_w = 0.7; // D62 source-backed fixed support for d63_candidate_mh40
zeta_p = 0.7;
i_w = 0.4;
i_p = 0.4;
psi = 0.8;
phi_pi = 1.7;
phi_y = 0.01788098939115143; // D75 active-row start for d75d_joint_phiy_lev_pac_theta_lcbl_fixed0149
phi_dy = 0.125;
phi_sprd = 0;
phi_qeb = 0;
phi_qek = 0;
rho = 0.8;
rho_z = 0.7; // D62 source-backed fixed support for d63_candidate_mh40
rho_u = 0.8;
rho_g = 0.8;
rho_i = 0.5; // D62 source-backed fixed support for d63_candidate_mh40
rho_r = 0.5;
rho_p = 0.7;
rho_w = 0.7; // D62 source-backed fixed support for d63_candidate_mh40
rho_lk = 0.9;
rho_cbl = 0.5;
rootb1 = 0.95;
rootb2 = 0.55;
rootk1 = 0.95;
rootk2 = 0.55;
mu_w = 0.01;
mu_p = 0.01;
rho_gz = 0.01; // D59 Node 008 source-fixed value
sig_z = 0.3;
sig_u = 1.0;
sig_g = 0.3;
sig_i = 0.3;
sig_r = 0.3;
sig_p = 0.3;
sig_w = 1.0;
sig_lk = 0.5;
sig_qe_b = 10;
sig_cbl = 10;
sig_qe_k = 10;

// D56F package-local dynamic-parafunc bridge.
// Derived calibration assignments below are retained only as initial/display values.
// Model equations use DYN_* model-local expressions so derived quantities update with estimated primitives.
// Derived calibration. Order is chosen for a future parser/runtime gate, but not tested here.
MC = (epsilon-1)/epsilon;
gamma = trend/100+1;
lamb_p = Phi_p;
beta = 100/(tpr_beta+100);
PI = mean_Pi/100+1;
betabar = beta*gamma^(-sig_c);
RN = PI/(beta*gamma^(-sig_c));
RCBL = 1/PI;
R = 1/(beta*gamma^(-sig_c));
RB = R + mean_term_spread/100;
RK = RB + mean_spread/100;
MPK = RK - (1-delta);
W = (alpha^alpha*(1-alpha)^(1-alpha)/(lamb_p*MPK^alpha))^(1/(1-alpha));
k_1 = (1-(1-delta)/gamma);
I_K = (1-(1-delta)/gamma)*gamma;
L_K = (1-alpha)/alpha*MPK/W;
K_Y = Phi_p*(L_K)^(alpha-1);
I_Y = I_K*K_Y;
C_Y = 1-G_Y-I_K*K_Y;
rkky = MPK*K_Y;
c_2 = (1/lamb_w)*(1-alpha)/alpha*MPK*K_Y/C_Y;
wly = 1-MPK*K_Y;
conster = (RN-1)*100;
kappa = ((1-zeta_p)*(1-betabar*gamma*zeta_p)/zeta_p)/((lamb_p-1)*epsilon+1);
kappa_w = (1-zeta_w)*(1-betabar*gamma*zeta_w)/((1+betabar*gamma)*zeta_w)*(1/((lamb_w-1)*epsilon+1));
QB = r_c/(RB-mat);
BH_Y = B_Y*0.75;
BB_Y = B_Y*0.25;
KH_Y = K_Y*0.5;
KB_Y = K_Y*0.5;
N_Y = (KB_Y + QB*BB_Y)/LEV;
D_Y = (KB_Y+QB*BB_Y)*(1-1/LEV);
N_O = theta/gamma*(RK*KB_Y+RB*QB*BB_Y-R*D_Y);
N_N = N_Y-N_O;
omega = N_N/(KB_Y/gamma+QB*BB_Y/gamma);
asset_growth = ((RK-R)*KB_Y+(RB-R)*QB*BB_Y+R*N_Y)/N_Y*gamma;
OM = (1-theta)/(1-betabar*theta*asset_growth);
NU_N = betabar*OM*R;
NU_B = betabar*OM*(RB-R);
NU_K = betabar*OM*(RK-R);
LAMB_K = (NU_K*KB_Y+NU_B*QB*BB_Y+NU_N*N_Y)/(KB_Y+(RB-R)/(RK-R)*QB*BB_Y);
lamb_b = (RB-R)/(RK-R)*LAMB_K;
MU = NU_K/(LAMB_K-NU_K);
NU_CBL = 0; // D85H paper-zero-effect hypothesis
x_bar = -(PI/((beta)*(gamma)^(-sig_c))-1)*100 + elb_level;
Y = (L_K*K_Y)^(-1)*L;
C = C_Y*Y;
N = N_Y*Y;
B = B_Y*Y;
K = K_Y*Y;
BB = BB_Y*Y;
KB = KB_Y*Y;
BH = BH_Y*Y;
KH = KH_Y*Y;
rho_qe_b1 = rootb1 + rootb2;
rho_qe_k1 = rootk1 + rootk2;
rho_qe_b2 = -rootb1*rootb2;
rho_qe_k2 = -rootk1*rootk2;

model(linear);

  // D56F dynamic parafunc bridge: model-local derived quantities.
  #DYN_MC = (epsilon-1)/epsilon;
  #DYN_gamma = trend/100+1;
  #DYN_lamb_p = Phi_p;
  #DYN_beta = 100/(tpr_beta+100);
  #DYN_PI = mean_Pi/100+1;
  #DYN_betabar = DYN_beta*DYN_gamma^(-sig_c);
  #DYN_RN = DYN_PI/(DYN_beta*DYN_gamma^(-sig_c));
  #DYN_RCBL = 1/DYN_PI;
  #DYN_R = 1/(DYN_beta*DYN_gamma^(-sig_c));
  #DYN_RB = DYN_R + mean_term_spread/100;
  #DYN_RK = DYN_RB + mean_spread/100;
  #DYN_MPK = DYN_RK - (1-delta);
  #DYN_W = (alpha^alpha*(1-alpha)^(1-alpha)/(DYN_lamb_p*DYN_MPK^alpha))^(1/(1-alpha));
  #DYN_k_1 = (1-(1-delta)/DYN_gamma);
  #DYN_I_K = (1-(1-delta)/DYN_gamma)*DYN_gamma;
  #DYN_L_K = (1-alpha)/alpha*DYN_MPK/DYN_W;
  #DYN_K_Y = Phi_p*(DYN_L_K)^(alpha-1);
  #DYN_I_Y = DYN_I_K*DYN_K_Y;
  #DYN_C_Y = 1-G_Y-DYN_I_K*DYN_K_Y;
  #DYN_rkky = DYN_MPK*DYN_K_Y;
  #DYN_c_2 = (1/lamb_w)*(1-alpha)/alpha*DYN_MPK*DYN_K_Y/DYN_C_Y;
  #DYN_wly = 1-DYN_MPK*DYN_K_Y;
  #DYN_conster = (DYN_RN-1)*100;
  #DYN_kappa = ((1-zeta_p)*(1-DYN_betabar*DYN_gamma*zeta_p)/zeta_p)/((DYN_lamb_p-1)*epsilon+1);
  #DYN_kappa_w = (1-zeta_w)*(1-DYN_betabar*DYN_gamma*zeta_w)/((1+DYN_betabar*DYN_gamma)*zeta_w)*(1/((lamb_w-1)*epsilon+1));
  #DYN_QB = r_c/(DYN_RB-mat);
  #DYN_BH_Y = B_Y*0.75;
  #DYN_BB_Y = B_Y*0.25;
  #DYN_KH_Y = DYN_K_Y*0.5;
  #DYN_KB_Y = DYN_K_Y*0.5;
  #DYN_N_Y = (DYN_KB_Y + DYN_QB*DYN_BB_Y)/LEV;
  #DYN_D_Y = (DYN_KB_Y+DYN_QB*DYN_BB_Y)*(1-1/LEV);
  #DYN_N_O = theta/DYN_gamma*(DYN_RK*DYN_KB_Y+DYN_RB*DYN_QB*DYN_BB_Y-DYN_R*DYN_D_Y);
  #DYN_N_N = DYN_N_Y-DYN_N_O;
  #DYN_omega = DYN_N_N/(DYN_KB_Y/DYN_gamma+DYN_QB*DYN_BB_Y/DYN_gamma);
  #DYN_asset_growth = ((DYN_RK-DYN_R)*DYN_KB_Y+(DYN_RB-DYN_R)*DYN_QB*DYN_BB_Y+DYN_R*DYN_N_Y)/DYN_N_Y*DYN_gamma;
  #DYN_OM = (1-theta)/(1-DYN_betabar*theta*DYN_asset_growth);
  #DYN_NU_N = DYN_betabar*DYN_OM*DYN_R;
  #DYN_NU_B = DYN_betabar*DYN_OM*(DYN_RB-DYN_R);
  #DYN_NU_K = DYN_betabar*DYN_OM*(DYN_RK-DYN_R);
  #DYN_LAMB_K = (DYN_NU_K*DYN_KB_Y+DYN_NU_B*DYN_QB*DYN_BB_Y+DYN_NU_N*DYN_N_Y)/(DYN_KB_Y+(DYN_RB-DYN_R)/(DYN_RK-DYN_R)*DYN_QB*DYN_BB_Y);
  #DYN_lamb_b = (DYN_RB-DYN_R)/(DYN_RK-DYN_R)*DYN_LAMB_K;
  #DYN_MU = DYN_NU_K/(DYN_LAMB_K-DYN_NU_K);
  #DYN_NU_CBL = 0; // D85H paper-zero-effect hypothesis
  #DYN_x_bar = -(DYN_PI/((DYN_beta)*(DYN_gamma)^(-sig_c))-1)*100 + elb_level;
  #DYN_Y = (DYN_L_K*DYN_K_Y)^(-1)*L;
  #DYN_C = DYN_C_Y*DYN_Y;
  #DYN_N = DYN_N_Y*DYN_Y;
  #DYN_B = B_Y*DYN_Y;
  #DYN_K = DYN_K_Y*DYN_Y;
  #DYN_BB = DYN_BB_Y*DYN_Y;
  #DYN_KB = DYN_KB_Y*DYN_Y;
  #DYN_BH = DYN_BH_Y*DYN_Y;
  #DYN_KH = DYN_KH_Y*DYN_Y;
  #DYN_rho_qe_b1 = rootb1 + rootb2;
  #DYN_rho_qe_k1 = rootk1 + rootk2;
  #DYN_rho_qe_b2 = -rootb1*rootb2;
  #DYN_rho_qe_k2 = -rootk1*rootk2;


  [name='NRP-001 marginal cost YAML-L15']
  mc = w - z + alpha*(l-keff);

  [name='NRP-007 capital utilization YAML-L17']
  mpk = psi/(1-psi)*cap;

  [name='NRP-007 marginal product of capital YAML-L19']
  mpk = w+l-keff;

  [name='NRP-001 effective capital YAML-L21']
  keff = k(-1) + cap;

  [name='NRP-002 investment Euler YAML-L23']
  i = (1/(1+DYN_betabar*DYN_gamma))*(i(-1) + DYN_betabar*DYN_gamma*i(+1)+(1/(DYN_gamma^2*phiss))*q) + eps_i;

  [name='NRP-003 real return on capital YAML-L25']
  DYN_RK*rk = DYN_MC*DYN_MPK*(mc+y-keff) + (1-delta)*q - DYN_RK*q(-1);

  [name='NRP-004 saver consumption Euler YAML-L27']
  c_r = (h/DYN_gamma)/(1+h/DYN_gamma)*c_r(-1) + (1/(1+h/DYN_gamma))*c_r(+1)
        + ((sig_c-1)*DYN_c_2/(sig_c*(1+h/DYN_gamma)))*(l_r-l_r(+1))
        - (1-h/DYN_gamma)/(sig_c*(1+h/DYN_gamma))*(r-Pi(+1)+u);

  [name='NRP-004 hand-to-mouth consumption YAML-L28']
  c_h2m = w + l_h2m;

  [name='NRP-004 saver wage condition YAML-L29']
  wh = 1/(1-h/DYN_gamma)*(c_r-h/DYN_gamma*c_r(-1)) + sig_l*l_r;

  [name='NRP-004 hand-to-mouth wage condition YAML-L30']
  wh = 1/(1-h/DYN_gamma)*(c_h2m-h/DYN_gamma*c_h2m(-1)) + sig_l*l_h2m;

  [name='NRP-004 labor aggregation YAML-L31']
  l = lamda*l_h2m+(1-lamda)*l_r;

  [name='NRP-004 consumption aggregation YAML-L32']
  c = lamda*c_h2m+(1-lamda)*c_r;

  [name='NRP-005 household capital holdings YAML-L34']
  pac*DYN_KH*kh = (DYN_RK/DYN_R)*(rk(+1)-rd);

  [name='NRP-005 household bond holdings YAML-L35']
  pac*DYN_BH*bh = (DYN_RB/DYN_R)*(rb(+1)-rd);

  [name='NRP-006 resource constraint YAML-L37']
  y = DYN_C_Y*c+DYN_I_Y*i+g + DYN_rkky*cap;

  [name='NRP-007 production function YAML-L39']
  y = Phi_p*(alpha*keff + (1-alpha)*l + z);

  [name='NRP-008 NK Phillips curve YAML-L41']
  Pi = (1/(1+DYN_betabar*DYN_gamma*i_p))*(DYN_betabar*DYN_gamma*Pi(+1) + i_p*Pi(-1) + DYN_kappa*mc) + eps_p;

  [name='NRP-008 wage Phillips curve YAML-L43']
  w = (1/(1+DYN_betabar*DYN_gamma))*w(-1)
      + (DYN_betabar*DYN_gamma/(1+DYN_betabar*DYN_gamma))*w(+1)
      + (i_w/(1+DYN_betabar*DYN_gamma))*Pi(-1)
      - (1+DYN_betabar*DYN_gamma*i_w)/(1+DYN_betabar*DYN_gamma)*Pi
      + (DYN_betabar*DYN_gamma)/(1+DYN_betabar*DYN_gamma)*Pi(+1)
      + DYN_kappa_w*(wh-w) + eps_w;

  [name='NRP-009 EQ8-A_BGS_SOURCE_YAML_FACTOR capital accumulation YAML-L45']
  k = (1-DYN_k_1)*k(-1)+DYN_k_1*i + (1+DYN_betabar*DYN_gamma)*DYN_k_1*DYN_gamma^2*phiss*eps_i;

  [name='NRP-010 Fisher equation YAML-L47']
  rr = r - Pi(+1);

  [name='NRP-010 deposit funding rate YAML-L48']
  rd = rr + u;

  [name='NRP-011 bank incentive multiplier FOC YAML-L52']
  mu = DYN_LAMB_K/(DYN_LAMB_K-DYN_NU_K)*(nu_k-lamb_k);

  [name='NRP-011 bank capital-bond arbitrage FOC YAML-L54']
  nu_b = nu_k - lamb_k;

  [name='NRP-011 bank incentive liquidity row CBL_EXECUTABLE_CONVENTION_FLAG YAML-L56']
  (DYN_LAMB_K-DYN_NU_K)*DYN_KB_Y*(q+kb) - DYN_KB_Y*nu_k*DYN_NU_K + DYN_KB_Y*DYN_LAMB_K*lamb_k
    = DYN_QB*DYN_BB_Y*((DYN_NU_B-DYN_lamb_b)*(qb+bb) + nu_b*DYN_NU_B) + DYN_NU_N*DYN_N_Y*(nu_n+n)
      + (lamb_cbl+DYN_NU_CBL)*cbl;

  [name='NRP-012 shadow value capital L64-dependent YAML-L58']
  nu_k*DYN_NU_K = DYN_betabar*DYN_OM*((DYN_RK-DYN_R)*omeg(+1) + rk(+1)*DYN_RK - rd*DYN_R);

  [name='NRP-013 shadow value bonds L64-dependent YAML-L60']
  nu_b*DYN_NU_B = DYN_betabar*DYN_OM*((DYN_RB-DYN_R)*omeg(+1) + rb(+1)*DYN_RB - rd*DYN_R);

  [name='NRP-014 shadow value net worth L64-dependent YAML-L62']
  nu_n = omeg(+1)+rd;

  [name='NRP-015A L64-A_CODE_EULER_NEGATIVE_RD_LAG banker SDF YAML-L64']
  omeg*DYN_OM = -rd(-1)*DYN_OM + theta*DYN_NU_N*((1+DYN_MU)*nu_n + DYN_MU*mu);

  [name='NRP-016 old-bank net worth CBL_EXECUTABLE_CONVENTION_FLAG YAML-L66']
  n*DYN_N_Y = theta/DYN_gamma*(DYN_RK*DYN_KB_Y*rk +(DYN_RK-DYN_R)*DYN_KB_Y*(q(-1)+kb(-1))
          + DYN_RB*DYN_QB*DYN_BB_Y*rb + (DYN_RB-DYN_R)*DYN_QB*DYN_BB_Y*(qb(-1)+bb(-1))
          + (DYN_R-DYN_RCBL)/DYN_Y*cbl(-1) - DYN_R*DYN_D_Y*rd(-1) + n(-1)*DYN_R*DYN_N_Y) + nn*DYN_N_N;

  [name='NRP-017A L68-A_BANK_HELD_KB_BB new-bankers net worth source-favored']
  nn*DYN_N_N = DYN_omega/DYN_gamma*(DYN_KB_Y*(q(-1)+kb(-1)) + DYN_QB*DYN_BB_Y*(qb(-1)+bb(-1)));

  [name='NRP-018 government budget constraint YAML-L72']
  DYN_RB*DYN_QB*B_Y/DYN_gamma*(rb+qb(-1)+b(-1)) + G_Y*g - kap_tau*b(-1)*B_Y/DYN_gamma
    = DYN_QB*B_Y*(qb+b);

  [name='NRP-019 long bond return YAML-L74']
  DYN_RB*(rb+qb(-1)) = mat*qb;

  [name='NRP-020 capital market clearing with QE YAML-L76']
  k = DYN_KH/DYN_K*kh + DYN_KB/DYN_K*kb + eps_qe_k;

  [name='NRP-020 bond market clearing with QE YAML-L77']
  b = DYN_BH/DYN_B*bh + DYN_BB/DYN_B*bb + eps_qe_b;

  [name='NRP-021 flex marginal cost YAML-L81']
  z = wf + alpha*(lf-keff_f);

  [name='NRP-021 flex capital utilization YAML-L83']
  mpkf = psi/(1-psi)*capf;

  [name='NRP-021 flex marginal product of capital YAML-L85']
  mpkf = wf+lf-keff_f;

  [name='NRP-021 flex effective capital YAML-L87']
  keff_f = kf(-1)+capf;

  [name='NRP-021 flex investment Euler YAML-L89']
  i_f = (1/(1+DYN_betabar*DYN_gamma))*(i_f(-1) + DYN_betabar*DYN_gamma*i_f(+1)+(1/(DYN_gamma^2*phiss))*qf) + eps_i;

  [name='NRP-021 flex real return on capital YAML-L91']
  DYN_RK*rkf = DYN_MC*DYN_MPK*(yf-keff_f) + (1-delta)*qf - DYN_RK*qf(-1);

  [name='NRP-021 flex saver consumption Euler YAML-L93']
  cf_r = (h/DYN_gamma)/(1+h/DYN_gamma)*cf_r(-1) + (1/(1+h/DYN_gamma))*cf_r(+1)
         + ((sig_c-1)*DYN_c_2/(sig_c*(1+h/DYN_gamma)))*(lf_r-lf_r(+1))
         - (1-h/DYN_gamma)/(sig_c*(1+h/DYN_gamma))*(rrf+u);

  [name='NRP-021 flex hand-to-mouth consumption YAML-L94']
  cf_h2m = wf + lf_h2m;

  [name='NRP-021 flex saver wage condition YAML-L95']
  wf = 1/(1-h/DYN_gamma)*(cf_r-h/DYN_gamma*cf_r(-1)) + sig_l*lf_r;

  [name='NRP-021 flex hand-to-mouth wage condition YAML-L96']
  wf = 1/(1-h/DYN_gamma)*(cf_h2m-h/DYN_gamma*cf_h2m(-1)) + sig_l*lf_h2m;

  [name='NRP-021 flex labor aggregation YAML-L97']
  lf = lamda*lf_h2m+(1-lamda)*lf_r;

  [name='NRP-021 flex consumption aggregation YAML-L98']
  cf = lamda*cf_h2m+(1-lamda)*cf_r;

  [name='NRP-021 flex resource constraint YAML-L100']
  yf = DYN_C_Y*cf+DYN_I_Y*i_f+g + DYN_rkky*capf;

  [name='NRP-021 flex production function YAML-L102']
  yf = Phi_p*(alpha*keff_f+(1-alpha)*lf + z);

  [name='NRP-009 EQ8-A_BGS_SOURCE_YAML_FACTOR flex capital accumulation YAML-L104']
  kf = (1-DYN_k_1)*kf(-1)+DYN_k_1*i_f + (1+DYN_betabar*DYN_gamma)*DYN_k_1*DYN_gamma^2*phiss*eps_i;

  [name='NRP-021 flex return relation YAML-L105']
  rrf + u = rkf(+1);

  [name='NRP-021 output gap YAML-L107']
  y_gap = y-yf;

  [name='NRP-022 excess return capital YAML-L111']
  excess_return_k = rk(+1)-rd;

  [name='NRP-022 excess return bonds YAML-L112']
  excess_return_b = rb(+1)-rd;

  [name='NRP-022 capital-bond excess return YAML-L113']
  excessreturnkb = rk(+1)-rb(+1);

  [name='NRP-022 leverage identity YAML-L114']
  LEV*DYN_N_Y*(lev+n) = DYN_KB_Y*(q+kb) + DYN_QB*DYN_BB_Y*(qb+bb);

  [name='NRP-023 output growth measurement helper YAML-L117']
  dy = y - y(-1);

  [name='NRP-023 consumption growth measurement helper YAML-L118']
  dc = c - c(-1);

  [name='NRP-023 investment growth measurement helper YAML-L119']
  di = i - i(-1);

  [name='NRP-023 wage growth measurement helper YAML-L120']
  dw = w - w(-1);

  [name='NRP-024 productivity shock YAML-L123']
  z = rho_z*z(-1) + e_z;

  [name='NRP-024 government spending shock YAML-L124']
  g = rho_g*g(-1) + e_g + rho_gz*e_z;

  [name='NRP-024 price markup shock YAML-L125']
  eps_p = rho_p*eps_p(-1) + e_p - mu_p*e_p(-1);

  [name='NRP-024 wage markup shock YAML-L126']
  eps_w = rho_w*eps_w(-1) + e_w - mu_w*e_w(-1);

  [name='NRP-024 monetary policy shock YAML-L127']
  eps_r = rho_r*eps_r(-1) + e_r;

  [name='NRP-024 investment shock YAML-L128']
  eps_i = rho_i*eps_i(-1) + e_i;

  [name='NRP-024 risk-premium shock YAML-L129']
  u = rho_u*u(-1) + e_u;

  [name='NRP-024 lambda-k shock YAML-L130']
  lamb_k = rho_lk*lamb_k(-1) + 10*e_lk;

  [name='NRP-027 QE bond GDP transform QE_OBSERVABLE_MEASUREMENT_FLAG YAML-L131']
  eps_qe_b_GDP = DYN_QB*B_Y/4*eps_qe_b;

  [name='NRP-027 QE capital GDP transform QE_OBSERVABLE_MEASUREMENT_FLAG YAML-L132']
  eps_qe_k_GDP = DYN_K_Y/4*eps_qe_k;

  [name='NRP-024 CBL process CBL_EXECUTABLE_CONVENTION_FLAG YAML-L133']
  cbl = rho_cbl*cbl(-1) + e_cbl;

  [name='NRP-025 aggregate QE identity QE_OBSERVABLE_MEASUREMENT_FLAG YAML-L136']
  qe_all = eps_qe_b_GDP + eps_qe_k_GDP + cbl;

  [name='NRP-026 notional monetary policy rule OBC_ZLB_NO_RUN_GUARD YAML-L139']
  rn = rho*rn(-1) + (1-rho)*(phi_pi*Pi + phi_y*y_gap
       + phi_dy*(y_gap-y_gap(-1)) + phi_sprd*(rd-rk(+1))) + eps_r;

  [name='NRP-027 QE bond feedback QE_OBSERVABLE_MEASUREMENT_FLAG YAML-L140']
  eps_qe_b_GDP = phi_qeb/(1-phi_qeb)*(1-DYN_rho_qe_b1-DYN_rho_qe_b2)
                 *((r-rn) - rho*(r(-1)-rn(-1)))/(1-rho)
                 + DYN_rho_qe_b1*eps_qe_b_GDP(-1) + DYN_rho_qe_b2*eps_qe_b_GDP(-2)
                 + e_qe_b;

  [name='NRP-027 QE capital feedback QE_OBSERVABLE_MEASUREMENT_FLAG YAML-L141']
  eps_qe_k_GDP = phi_qek/(1-phi_qek)*(1-DYN_rho_qe_k1-DYN_rho_qe_k2)
                 *((r-rn) - rho*(r(-1)-rn(-1)))/(1-rho)
                 + DYN_rho_qe_k1*eps_qe_k_GDP(-1) + DYN_rho_qe_k2*eps_qe_k_GDP(-2)
                 + e_qe_k;

  [name='NRP-028 constrained rate placeholder OBC_ZLB_NO_RUN_GUARD YAML-L143-L144']
  r = rn;

  // D56-A package-local measurement equations from pydsge YAML observables.
  [name='D56A measurement GDP']
  GDP = trend + dy;

  [name='D56A measurement Cons']
  Cons = trend + dc;

  [name='D56A measurement Inv']
  Inv = trend + di;

  [name='D56A measurement Lab']
  Lab = mean_l + l;

  [name='D56A measurement Infl']
  Infl = mean_Pi + Pi;

  [name='D56A measurement Wage']
  Wage = trend + dw;

  [name='D56A measurement FFR']
  FFR = (DYN_PI/((DYN_beta)*(DYN_gamma)^(-sig_c))-1)*100 + r;

  [name='D56A measurement CB_Bonds_10Y']
  CB_Bonds_10Y = eps_qe_b_GDP;

  [name='D56A measurement CBL']
  CBL = cbl;

  [name='D56A measurement CB_Loans']
  CB_Loans = eps_qe_k_GDP;

  [name='D56A measurement GZSpread']
  GZSpread = mean_spread + excessreturnkb;

end;

// Measurement witness rows from BGS YAML lines 146-157 are intentionally comments here.
// They are source/measurement anchors only, not data, likelihood, posterior, or empirical claims.
// NRP-029 QE_OBSERVABLE_MEASUREMENT_FLAG:
//   GDP = trend + dy
//   Cons = trend + dc
//   Inv = trend + di
//   Lab = mean_l + l
//   Infl = mean_Pi + Pi
//   Wage = trend + dw
//   FFR = (DYN_PI/((DYN_beta)*(DYN_gamma)^(-sig_c))-1)*100 + r
//   CB_Bonds_10Y = 0 + eps_qe_b_GDP
//   CBL = 0 + cbl
//   CB_Loans = 0 + eps_qe_k_GDP
//   GZSpread = mean_spread + excessreturnkb
//
// Residual-only runtime entry block. This is a mechanical diagnostic start only,
// not a steady-state, branch-truth, runtime-readiness, or BGS-correctness claim.
initval;
  excessreturnkb = 0;
  wh = 0;
  dy = 0;
  dc = 0;
  di = 0;
  dw = 0;
  rd = 0;
  mu = 0;
  kh = 0;
  bh = 0;
  kb = 0;
  bb = 0;
  nu_n = 0;
  rr = 0;
  w = 0;
  mc = 0;
  cap = 0;
  mpk = 0;
  r = 0;
  rn = 0;
  keff = 0;
  q = 0;
  c = 0;
  c_h2m = 0;
  c_r = 0;
  i = 0;
  y = 0;
  l = 0;
  l_h2m = 0;
  l_r = 0;
  Pi = 0;
  k = 0;
  z = 0;
  u = 0;
  g = 0;
  eps_p = 0;
  eps_w = 0;
  eps_r = 0;
  eps_i = 0;
  rk = 0;
  eps_qe_b = 0;
  eps_qe_b_GDP = 0;
  eps_qe_k = 0;
  eps_qe_k_GDP = 0;
  rb = 0;
  n = 0;
  nn = 0;
  nu_k = 0;
  nu_b = 0;
  b = 0;
  omeg = 0;
  qb = 0;
  excess_return_k = 0;
  excess_return_b = 0;
  lev = 0;
  cbl = 0;
  qe_all = 0;
  wf = 0;
  lf = 0;
  lf_h2m = 0;
  lf_r = 0;
  keff_f = 0;
  mpkf = 0;
  capf = 0;
  i_f = 0;
  qf = 0;
  rkf = 0;
  yf = 0;
  kf = 0;
  cf = 0;
  cf_h2m = 0;
  cf_r = 0;
  rrf = 0;
  y_gap = 0;
  lamb_k = 0;
  e_z = 0;
  e_u = 0;
  e_g = 0;
  e_i = 0;
  e_r = 0;
  e_p = 0;
  e_w = 0;
  e_lk = 0;
  e_qe_b = 0;
  e_qe_k = 0;
  e_cbl = 0;
end;



// D56-DYN_C package-local estimation bridge. Not source BGS/Dynare code.
shocks;
  var e_z;
  stderr sig_z;
  var e_u;
  stderr sig_u;
  var e_g;
  stderr sig_g;
  var e_i;
  stderr sig_i;
  var e_r;
  stderr sig_r;
  var e_p;
  stderr sig_p;
  var e_w;
  stderr sig_w;
  var e_lk;
  stderr sig_lk;
  var e_qe_b;
  stderr sig_qe_b;
  var e_qe_k;
  stderr sig_qe_k;
  var e_cbl;
  stderr sig_cbl;
  // D74 calibrated observable measurement variances.
  // Variances match the pydsge QE author-script filter.R diagonal in varobs order.
  var GDP;
  stderr 0.07560752380902111;
  var Cons;
  stderr 0.04845210002023975;
  var Inv;
  stderr 0.2818995382194331;
  var Lab;
  stderr 0.3475679976882073;
  var Infl;
  stderr 0.06073059291818735;
  var Wage;
  stderr 0.07347862067557555;
  var FFR;
  stderr 0.03153184647585074;
  var CB_Bonds_10Y;
  stderr 0.1134241933276596;
  var CBL;
  stderr 0.02823149677700717;
  var CB_Loans;
  stderr 0.1083170349973056;
  var GZSpread;
  stderr 0.02334678064171714;

end;

estimated_params;
// D56-DYN_C package-local prior translation from pydsge YAML.
// Real mode/covariance protocol only; this does not certify a production Dynare posterior surface.
// D56G optimizer-geometry diagnostic: mode_compute=4 and cova_compute=1; mode-save only, not covariance evidence.
// D56F warm-start diagnostic: initialized from d56g_w50_start_mode.mat; start Hessian is not covariance evidence.
// Prior-warning quarantine: D56-A reported unbounded prior-density warnings for theta and pac.
// D56-DYN_C keeps the D56-DYN_B freeze of theta and pac at the inherited calibration assignments above.
stderr e_z,0.1,0.0001,100,INV_GAMMA_PDF,0.1,.25;
stderr e_u,0.1,0.0001,100,INV_GAMMA_PDF,0.1,.25;
stderr e_g,0.1,0.0001,100,INV_GAMMA_PDF,0.1,.25;
stderr e_i,0.1,0.0001,100,INV_GAMMA_PDF,0.1,.25;
stderr e_r,0.1,0.0001,100,INV_GAMMA_PDF,0.1,.25;
stderr e_p,0.1,0.0001,100,INV_GAMMA_PDF,0.1,.25;
stderr e_w,0.1,0.0001,100,INV_GAMMA_PDF,0.1,.25;
stderr e_lk,0.1,0.0001,100,INV_GAMMA_PDF,0.1,.25;
stderr e_qe_b,0.1,0.0001,100,INV_GAMMA_PDF,0.1,.25;
stderr e_qe_k,0.1,0.0001,100,INV_GAMMA_PDF,0.1,.25;
stderr e_cbl,0.1,0.0001,100,INV_GAMMA_PDF,0.1,.25;
sig_c,1.50,0.25,5,NORMAL_PDF,1.50,0.375;
sig_l,2,0.25,10,NORMAL_PDF,2,0.75;
tpr_beta,0.25,0.01,2,GAMMA_PDF,0.25,0.1;
h,0.7,0.001,0.99,BETA_PDF,0.7,0.1;
phiss,4,0.5,15,NORMAL_PDF,4,1.5;
i_p,0.5,0.01,0.99,BETA_PDF,0.5,0.15;
i_w,0.5,0.01,0.99,BETA_PDF,0.5,0.15;
alpha,0.3,0.01,0.99,NORMAL_PDF,0.3,0.05;
zeta_p,0.5,0.01,0.99,BETA_PDF,0.5,0.10;
// D62 fixed source row: removed from estimated_params after d63_candidate_mh40: zeta_w,0.5,0.01,0.99,BETA_PDF,0.5,0.1;
Phi_p,1.25,1.0,3.0,NORMAL_PDF,1.25,0.125;
psi,0.5,0.01,0.99,BETA_PDF,0.5,0.15;
phi_pi,1.5,1.0,3.0,NORMAL_PDF,1.5,0.25;
phi_y,0.01788098939115143,0.001,0.5,NORMAL_PDF,0.125,0.05;
phi_dy,0.125,0.001,0.5,NORMAL_PDF,0.125,0.05;
phi_sprd,0.125,0.001,0.5,NORMAL_PDF,0.125,0.05;
rho,0.75,0.01,0.999,BETA_PDF,0.75,0.10;
rho_r,0.5,0.01,0.999,BETA_PDF,0.5,0.20;
// D56F diagnostic freeze: removed from estimated_params: rho_g,0.5,0.01,0.999,BETA_PDF,0.5,0.20;
// D61 fixed row: removed from estimated_params after d61c_phiy_active_sbri_rw_rzfix: rho_i,0.5,0.01,0.999,BETA_PDF,0.5,0.20;
// D61 fixed row: removed from estimated_params after d61c_phiy_active_sbri_rw_rzfix: rho_z,0.5,0.01,0.999,BETA_PDF,0.5,0.20;
rho_p,0.5,0.01,0.999,BETA_PDF,0.5,0.20;
// D61 fixed row: removed from estimated_params after d61c_phiy_active_sbri_rw_rzfix: rho_w,0.5,0.01,0.999,BETA_PDF,0.5,0.20;
rho_u,0.5,0.01,0.999,BETA_PDF,0.5,0.20;
rho_lk,0.5,0.01,0.999,BETA_PDF,0.5,0.20;
rho_cbl,0.5,0.01,0.999,BETA_PDF,0.5,0.2;
rootb1,0.5,0.01,0.999,BETA_PDF,0.5,0.2;
rootb2,0.5,0.01,0.999,BETA_PDF,0.5,0.2;
rootk1,0.5,0.01,0.999,BETA_PDF,0.5,0.2;
rootk2,0.5,0.01,0.999,BETA_PDF,0.5,0.2;
mu_p,0.5,0.001,0.999,BETA_PDF,0.5,0.2;
mu_w,0.5,0.001,0.999,BETA_PDF,0.5,0.2;
// D59 Node 008 source-fixed row: removed from estimated_params: rho_gz,0.5,-2,2,NORMAL_PDF,0.5,0.25;
kap_tau,0.3,0.001,2,GAMMA_PDF,0.3,0.1;
// D56-DYN_C quarantined: pac prior from YAML [DYN_gamma,2.0,4.0] is not estimated in this mode/covariance rung.
pac,0.572,1e-6,20,GAMMA_PDF,2.0,4.0;
theta,0.823,0.5,0.98,BETA_PDF,0.95,0.05;
LEV,1.298515716540152,0.5,10,NORMAL_PDF,3.0,1.;
// D56-DYN_C quarantined: theta prior from YAML [DYN_beta,0.95,0.05] is not estimated in this mode/covariance rung.
// D56F diagnostic freeze: removed from estimated_params: lamb_cbl,3.0,0.1,20,GAMMA_PDF,3.0,3.0;
// D61 fixed row: removed from estimated_params after d61c_phiy_active_sbri_rw_rzfix: mean_term_spread,0.5,0.001,2,GAMMA_PDF,0.5,0.1;
// D59 Node 006 isolated source-fixed row: removed from estimated_params: mean_spread,0.5,-2,2,NORMAL_PDF,0.5,0.1;
trend,0.44,0.01,2,NORMAL_PDF,0.44,0.05;
mean_Pi,0.625,0.001,2,GAMMA_PDF,0.625,0.1;
mean_l,0.0,-10,10,NORMAL_PDF,0.0,2.0;
end;

varobs GDP Cons Inv Lab Infl Wage FFR CB_Bonds_10Y CBL CB_Loans GZSpread;

estimation(mode_file='d88220351_h2_imh_student_manual_quoted_stageA0_mode', datafile='BGS_est_data_d88220351_h2_imh_student_manual_quoted_stageA0.csv', first_obs=1, nobs=187, mode_compute=0, mh_replic=40, mh_nblocks=2, mh_drop=0, mh_jscale=0.15, cova_compute=1, lik_init=2, prefilter=0, sub_draws=0, posterior_sampling_method='independent_metropolis_hastings', posterior_sampler_options=('proposal_distribution','rand_multivariate_student','student_degrees_of_freedom',5), nodisplay, nograph, nodiagnostic) GDP;
