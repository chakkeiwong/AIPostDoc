// D279 package-local bounded runtime preflight.
// Built from D246 paper-shadow equations with source lamb_cbl prior restored.
// Bounded command: mode_compute=0, mh_replic=0, cova_compute=0.
// No posterior, final-BGS, OBC, effect-size, or paper-error claim.
// D246 package-local bounded runtime preflight.
// Built from D139A runtime bridge with exactly the D245 paper-shadow deltas.
// Bounded command: mode_compute=0, mh_replic=0, cova_compute=0.
// No posterior, final-BGS, active-CBL repair, or paper-error claim.
// D139A package-local B16 same-surface Dynare replay.
// Built from D76 matched-H replay with exactly the B16 YAML deltas:
// capital shock convention plus rho_z/rho_g/rho_gz fixed calibrations.
// Uses B16 data, B16-compatible 186-observation window, no MCMC, no source edits.
// No published-paper replication or error claim follows from this file.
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
delta = 0.025000000000000001; // D330 active-lambda pydsge primitive overwrite
lamb_w = 1.1000000000000001; // D330 active-lambda pydsge primitive overwrite
G_Y = 0.17999999999999999; // D330 active-lambda pydsge primitive overwrite
epsilon = 10; // D330 active-lambda pydsge primitive overwrite
kap_tau = 0.26626526829844244; // D330 active-lambda pydsge primitive overwrite
theta = 0.81516289599499236; // D330 active-lambda pydsge primitive overwrite // D64 active-row start assignment for d64i_integrated_candidate_mh40
mat = 0.97499999999999998; // D330 active-lambda pydsge primitive overwrite
r_c = 0.040000000000000001; // D330 active-lambda pydsge primitive overwrite
lamb_cbl = 0.14899999999999999; // D330 active-lambda pydsge primitive overwrite // D75 fixed-low lamb_cbl sensitivity for d75d_joint_phiy_lev_pac_theta_lcbl_fixed0149
elb_level = 0.050000000000000003; // D330 active-lambda pydsge primitive overwrite
B_Y = 3.1520000000000001; // D330 active-lambda pydsge primitive overwrite
LEV = 3.0837477684048733; // D330 active-lambda pydsge primitive overwrite // D75 active-row start for d75d_joint_phiy_lev_pac_theta_lcbl_fixed0149
mean_spread = 0.57389999999999997; // D330 active-lambda pydsge primitive overwrite // D59 Node 006 isolated source-fixed value
mean_term_spread = 0.19750000000000001; // D330 active-lambda pydsge primitive overwrite // D61 source-backed fixed support for d61c_phiy_active_sbri_rw_rzfix
trend = 0.32351068206498257; // D330 active-lambda pydsge primitive overwrite
mean_l = -0.79704212980613254; // D330 active-lambda pydsge primitive overwrite
mean_Pi = 0.6950038527132324; // D330 active-lambda pydsge primitive overwrite
lamda = 0; // D330 active-lambda pydsge primitive overwrite
pac = 0.017846651571437697; // D330 active-lambda pydsge primitive overwrite // D64 active-row start assignment for d64i_integrated_candidate_mh40
L = 0.33000000000000002; // D330 active-lambda pydsge primitive overwrite
tpr_beta = 0.13419011797937791; // D330 active-lambda pydsge primitive overwrite
alpha = 0.24985285497288659; // D330 active-lambda pydsge primitive overwrite
sig_c = 1.0304328786037049; // D330 active-lambda pydsge primitive overwrite
sig_l = 0.66194296045860823; // D330 active-lambda pydsge primitive overwrite
Phi_p = 1.5777171414028768; // D330 active-lambda pydsge primitive overwrite
phiss = 10.093680600575706; // D330 active-lambda pydsge primitive overwrite
h = 0.86137131241637444; // D330 active-lambda pydsge primitive overwrite
zeta_w = 0.69999999999999996; // D330 active-lambda pydsge primitive overwrite // D62 source-backed fixed support for d63_candidate_mh40
zeta_p = 0.62578248931256009; // D330 active-lambda pydsge primitive overwrite
i_w = 0.74681190683327958; // D330 active-lambda pydsge primitive overwrite
i_p = 0.60151319782791779; // D330 active-lambda pydsge primitive overwrite
psi = 0.78078361201527335; // D330 active-lambda pydsge primitive overwrite
phi_pi = 1.4770320679022462; // D330 active-lambda pydsge primitive overwrite
phi_y = 0.0069681781735001311; // D330 active-lambda pydsge primitive overwrite // D75 active-row start for d75d_joint_phiy_lev_pac_theta_lcbl_fixed0149
phi_dy = 0.19323015459259787; // D330 active-lambda pydsge primitive overwrite
phi_sprd = 0.10010956178263745; // D330 active-lambda pydsge primitive overwrite
phi_qeb = 0; // D330 active-lambda pydsge primitive overwrite
phi_qek = 0; // D330 active-lambda pydsge primitive overwrite
rho = 0.73793966221687857; // D330 active-lambda pydsge primitive overwrite
rho_z = 0.96760000000000002; // D330 active-lambda pydsge primitive overwrite // D62 source-backed fixed support for d63_candidate_mh40 // D139A B16 same-surface fixed calibration
rho_u = 0.57028348532878659; // D330 active-lambda pydsge primitive overwrite
rho_g = 0.99299999999999999; // D330 active-lambda pydsge primitive overwrite // D139A B16 same-surface fixed calibration
rho_i = 0.5; // D330 active-lambda pydsge primitive overwrite // D62 source-backed fixed support for d63_candidate_mh40
rho_r = 0.3511749767915141; // D330 active-lambda pydsge primitive overwrite
rho_p = 0.96710838666439491; // D330 active-lambda pydsge primitive overwrite
rho_w = 0.69999999999999996; // D330 active-lambda pydsge primitive overwrite // D62 source-backed fixed support for d63_candidate_mh40
rho_lk = 0.97792286846486765; // D330 active-lambda pydsge primitive overwrite
rho_cbl = 0.7725527668328076; // D330 active-lambda pydsge primitive overwrite
rootb1 = 0.97426539970292592; // D330 active-lambda pydsge primitive overwrite
rootb2 = 0.83159787231696392; // D330 active-lambda pydsge primitive overwrite
rootk1 = 0.91014419995880413; // D330 active-lambda pydsge primitive overwrite
rootk2 = 0.9101411568417116; // D330 active-lambda pydsge primitive overwrite
mu_w = 0.33898828528328434; // D330 active-lambda pydsge primitive overwrite
mu_p = 0.84075895254692101; // D330 active-lambda pydsge primitive overwrite
rho_gz = 0.5; // D330 active-lambda pydsge primitive overwrite // D59 Node 008 source-fixed value // D139A B16 same-surface fixed calibration
sig_z = 0.38745973756849544; // D330 active-lambda pydsge primitive overwrite
sig_u = 1.4832828480352025; // D330 active-lambda pydsge primitive overwrite
sig_g = 0.3001850232423397; // D330 active-lambda pydsge primitive overwrite
sig_i = 0.86570171053334111; // D330 active-lambda pydsge primitive overwrite
sig_r = 0.22144019707804824; // D330 active-lambda pydsge primitive overwrite
sig_p = 0.12011259010436091; // D330 active-lambda pydsge primitive overwrite
sig_w = 0.3816496548082241; // D330 active-lambda pydsge primitive overwrite
sig_lk = 0.52914055801215587; // D330 active-lambda pydsge primitive overwrite
sig_qe_b = 0.13810847716163144; // D330 active-lambda pydsge primitive overwrite
sig_cbl = 0.4974104660611901; // D330 active-lambda pydsge primitive overwrite
sig_qe_k = 0.17580027743256049; // D330 active-lambda pydsge primitive overwrite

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
NU_CBL = 0; // D246 paper-shadow runtime preflight: CBL shadow non-propagating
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
  #DYN_NU_CBL = 0; // D246 paper-shadow runtime preflight: CBL shadow non-propagating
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
  k = (1-DYN_k_1)*k(-1)+DYN_k_1*i + DYN_k_1*DYN_gamma^2*phiss*eps_i;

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
      + lamb_cbl*cbl;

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
  kf = (1-DYN_k_1)*kf(-1)+DYN_k_1*i_f + DYN_k_1*DYN_gamma^2*phiss*eps_i;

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
  [name='NRP-028 constrained rate OBC_ZLB_ADAPTER_D318 YAML-L143-L144 BGS-C80', relax = 'ZLB']
  r = rn;

  [name='NRP-028 constrained rate OBC_ZLB_ADAPTER_D318 YAML-L143-L144 BGS-C80', bind = 'ZLB']
  r = x_bar;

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

occbin_constraints;
  name 'ZLB'; bind rn < x_bar; relax rn >= x_bar;
end;


// D330 active-lambda same-parameter OccBin replay.
// mask = baseline
// Source surface: D285 active-lambda Dynare runtime.
// Shock path: D286 active-lambda residual path; this is a constructibility
// hypothesis, not a proven pydsge-vs-Dynare shock-unit identity.
// Initial state: high-level Dynare OccBin zero-state convention; D286 init is
// recorded separately and not yet mapped into this path.

// D330 active-lambda same-parameter replay.
// Primitive calibration assignments above are overwritten from D286 pydsge
// active-lambda parameters before derived calibration formulas.
steady;

shocks(surprise);
  var e_z;
  periods 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 121, 122, 123, 124, 125, 126, 127, 128, 129, 130, 131, 132, 133, 134, 135, 136, 137, 138, 139, 140, 141, 142, 143, 144, 145, 146, 147, 148, 149, 150, 151, 152, 153, 154, 155, 156, 157, 158, 159, 160, 161, 162, 163, 164, 165, 166, 167, 168, 169, 170, 171, 172, 173, 174, 175, 176, 177, 178, 179, 180, 181, 182, 183, 184, 185;
  values 0.098617314474157697, 0.015794652798265894, -0.35088884452538527, -0.72717545209342149, -0.091055441780856977, 0.54605159754246169, 0.76263258783515508, -0.2144631335445194, 0.32926311723039792, 0.11562700388947382, -0.1579884801542657, -0.19235018866431922, 0.029139268419492586, 0.31668059438294593, 0.13824009710517429, -0.29296162559240108, -0.58864495746834411, 0.29923684517598248, 0.25685385331696176, -0.37665301539894713, -0.053616796597790145, -0.33347675929762599, -0.79010624868779655, -0.21821817310894506, -1.0270588047143634, -0.18231495234667483, -0.37477501840088573, -0.056369696414217074, 0.53735540737151455, 0.16614792605918718, -0.73890812181413112, 0.67005105697935308, -0.23289983145140161, -0.47339553467535306, -0.20193986559291757, -0.1358495133890863, 0.50198264784209434, 0.41729066608493126, -0.22501723225336259, -0.50228050625512177, 0.045285343178398198, -0.10530457313757978, 0.18278901655970706, -0.15717921293468101, 0.36171356027794677, -0.86257809992475321, 0.59768908112242525, 0.069090211942823082, 0.057207072677121606, -0.45377066641277419, 0.31716094503210507, -0.35642050035431089, 0.072194803969191104, -1.4902256946936787, 0.21529511021759362, -0.87876771494183414, 0.5476652409609849, 0.035548125941963903, 0.43133919618315403, -0.72025541066519549, 0.31445994858166426, -0.48025902274061788, -0.31529711079769496, 0.094681779942815847, -0.15597869180253543, -0.3158324048427858, 0.37744259778444283, 0.40400663037206902, -0.21258861355839367, -0.64702292380477022, 0.12198033485080553, 0.042694875401341967, -0.098608239766029893, 0.75761677270538474, -0.17910359492959504, -0.071908586520976453, 0.42279433330006166, -0.20797554002646354, -0.74893315763203627, 0.55342615060725853, -0.21870003212987524, -0.67535168242187549, -0.45061785749064687, 0.39557051749046906, -1.2103408011232466, 0.65204419546527559, 0.54074337464228117, 0.24640364730612865, -0.5287029393115712, 0.17747250359765679, -0.48704085559699545, 0.20749631101554172, -0.47342837305467517, 0.6156390775064583, -0.978237952597384, 0.49410206025188158, -0.3854887109793938, 0.21506483665616399, 0.00123675346953636, 0.2505783218370885, 0.11001829174757578, 0.67124630163661703, -0.34523252022565398, 0.62995871772093726, -0.83292577497326481, -1.3916197240370676, 0.13540225261817748, 0.019577063550708877, -0.32388134748870806, 0.30472300603849484, 0.44099977419729935, 0.1209113724591161, 0.018365595877193171, 0.64423124165245127, -0.53143690388599929, -0.18632854750600392, -0.010323521676349923, -0.49475204377312737, 0.85970625256107203, 0.2023986496187952, 0.38113659765521296, -0.43904767321192573, 0.37834514618148879, 0.33521208640445388, -0.027092388703080068, 0.096045821726055997, -0.70585527058553355, 0.12356475620260127, -0.47084663634732471, 0.18699754773298738, -0.66628257432297933, 0.18295291516444809, -0.43729836586881382, -0.41717765776789717, 0.89316845365197439, 0.14648639896713864, 0.099799406308815508, 0.13124932789723517, -1.6455434386566703, -0.45725767072929974, -0.70526246547025817, -0.11115009297521856, 0.23562492297262755, 0.22408013979413677, 1.5585235997079008, 0.42511859293202908, 1.0173812962828384, -0.22700803203549078, 0.13949196117858809, 0.35125139925002008, -1.1756538232160672, 0.24380977178019989, -0.11964537210987458, 0.45947628794182033, 0.27826075819762813, -0.79784176203768198, -0.092468002544773067, 0.38999016445452067, -0.1189998833336189, 0.5284106724528892, 0.15993429706447509, -0.40283974059544359, -0.17467487806009521, 0.055058769593551229, -0.50130619722339909, 0.20941139781862889, 0.24901963865428256, -0.53146167905339281, -0.68610836565458222, -0.4505405294613542, -0.41936026090973982, 1.15194597246096, -0.41945930030849149, 0.11627485653772961, -0.29638934417163981, 0.13285244800116675, 0.33438920116303245, -0.18543524065266301, 0.025779739811052062, -0.57590331115603732, 0.46809374147208571, 0.53446972083935185, -0.34001543814350205, -0.11062923736556617, -0.14798100687891846;
  var e_u;
  periods 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 121, 122, 123, 124, 125, 126, 127, 128, 129, 130, 131, 132, 133, 134, 135, 136, 137, 138, 139, 140, 141, 142, 143, 144, 145, 146, 147, 148, 149, 150, 151, 152, 153, 154, 155, 156, 157, 158, 159, 160, 161, 162, 163, 164, 165, 166, 167, 168, 169, 170, 171, 172, 173, 174, 175, 176, 177, 178, 179, 180, 181, 182, 183, 184, 185;
  values -0.37199441825480456, -0.38476715135204637, -1.6751524736898458, 1.0989291466645872, 2.9265715797340599, 0.092108716648576255, -1.1149629455528942, 0.4138938167078221, 0.77530154247923933, -1.0190635903219498, 1.6722955600633433, -1.0571113042259235, 0.64381754352568632, 0.9249673551573856, 1.4574224055094724, -1.4275101891127124, 0.56753406647374227, -1.6140804866455536, -0.87581484604300586, 0.40591299321269647, -1.2365248564094644, -0.80957089837979401, -0.63799445199264737, -2.1750855493192751, -3.5484422512106359, -2.2679845778926739, 4.5968239095916745, -2.3599164906401358, -5.4384567672940145, 1.1247123474903582, -1.859950484731089, 0.015322883901204232, 0.56945930946570589, -1.1318653117562958, -0.16770150475784784, -1.0408915430838943, -1.5529738631484136, 0.15485219246817863, -2.1802898516414246, -2.6502929302872631, 0.14923884254393208, 0.41217752647789441, -2.8293691486873711, -0.97138976004540922, 0.75551407966652684, -3.7457779316943602, 1.0048590580531367, -2.2321118478624107, -0.52387190647684789, -0.14688472362388424, 2.3402797013743033, -0.5716581017963327, -1.0752623317986347, -2.2407974794161643, -1.129376932939977, -0.69837291887644826, -0.25506110237457991, -2.8032728327272198, -0.85185572746645988, -3.3252126465439757, -1.351250398650742, -2.1994519596387745, -1.3842269303406727, -1.6060491400838106, -2.5006737606868659, -1.1743440154402227, -1.959935952140345, -2.2686980698010593, 0.11919180507820266, 1.2736911691689472, -2.9143455033284309, -0.37825841009962269, 0.13126624192553418, -4.5357114823916378, 1.0890441275093958, -1.6928181906875157, -1.0386805021937267, 1.3671720867189205, -0.90637992211945739, -1.8554038105889494, -0.35700701116137606, -1.3453967894155283, -1.2237854227949008, -1.7509998052041227, -2.0273338816857431, -1.1257708726604481, -2.5957626329203021, -0.85372073131670878, -1.253032141226017, -2.7548620084784812, -1.9326299826844013, -1.3308199526976545, -1.6378522827832651, -1.6277468574355916, -1.624202919306899, -2.6552674472363247, -1.7500937565969639, -1.8667149029381214, -3.110685892750761, -0.99670607910693909, -0.50697538387049979, -2.1673465058031942, -2.8753249801234788, -1.2221277177340868, -3.3514927338021208, -1.6715584499899081, -1.798564743964697, -1.4969431914221567, -1.6643946112469794, -0.529478797982736, -0.18338289803574973, 0.99846122896019807, -0.34274619036410808, -0.86636677975053167, -2.0797042763964497, 0.77704962001094813, -1.3685154994317348, -1.2845005722921885, -0.20768691414048379, -2.3901775732268291, -0.23502614970133268, -1.9801086680654421, -0.20623863745707108, -1.9587021155103339, -2.0772786552534095, 0.003907645816381069, -2.6398223951172284, -3.2291751733316723, -0.89252509064904473, -1.3416038043138223, -2.1258637914819389, -1.7118914979016195, -1.5630559821893559, -2.7510350111245305, -1.6623438631242713, -1.5031186353315231, -1.833650276298969, -0.36960653902648266, -2.9811794177556581, 1.2960041391304515, 6.1190007588269797, -1.1405897339440416, -1.8014626605141801, -1.7082697732338816, -1.4412021306966476, -0.67888176138218781, -0.21765160902252534, -0.13397844219134566, -1.6288239853817079, -0.96254586202632908, -2.1399508395966085, 0.28701979430377472, 2.2347189450709384, -2.3427931171050855, 0.96305276287236397, -0.14453565385514014, -0.12139393974630007, -0.6058476281321572, 0.81512276803486272, 0.12648647813674821, -2.400194452628702, 1.2618675426170798, -0.97730216490252175, -2.3337165021894521, -0.55587619316422032, 0.40954812688291264, -0.72565158625523229, -1.0627354498101225, -0.23831197011033922, -0.95564018813694795, -0.7091448844331919, -0.7474603012325296, -1.6060591765415633, -1.487605844349577, -0.12188760735831082, -1.394882952019564, -1.8668382184971368, -0.53051658813350433, -0.73997647946628597, -1.8089823583131326, -0.18272311506541239, -1.0059149528356115, -1.7363165889317171, -1.5239917725914967, -0.91630149158433716;
  var e_g;
  periods 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 121, 122, 123, 124, 125, 126, 127, 128, 129, 130, 131, 132, 133, 134, 135, 136, 137, 138, 139, 140, 141, 142, 143, 144, 145, 146, 147, 148, 149, 150, 151, 152, 153, 154, 155, 156, 157, 158, 159, 160, 161, 162, 163, 164, 165, 166, 167, 168, 169, 170, 171, 172, 173, 174, 175, 176, 177, 178, 179, 180, 181, 182, 183, 184, 185;
  values -0.092323094508612619, -0.062172007496753702, -0.44468899382720062, 0.19673207258699144, 0.42368930690093909, 0.34125523222414406, -0.63425695200547849, 0.10021843289973502, 0.22470657842808861, -0.3469697249616352, -0.34123843539472715, -0.36352773665692051, -0.28999182108409732, -0.62773165281988552, 0.44471786271034902, 0.24459840509878808, -0.1299511548431822, -0.66486130065615012, 0.96947108402232152, 0.21522612610498532, 0.3793450212026922, -0.24250378447791734, -0.091766781636535052, -0.059703330515416, 0.1273690923174513, -0.27554611728951517, 0.41390934857504769, -0.1416598725576072, -0.35989769834030805, 0.35496941206601523, -0.079961361761747077, 0.13761661913375978, -0.22151399049383649, -0.4888180814910017, 0.58010365114784523, -0.69421606549896542, -0.48466198820981399, -0.13455680061096054, -0.22262391509595603, 0.0061770294769078115, -0.091694544907887435, -0.072287002245458323, 0.12119490248437045, -0.10393089530176713, 0.077526800221048228, 0.37420119839827581, -0.31377949749026346, 0.3972144778169609, -0.30336765287366463, 0.33649600102418581, 0.26679400878763831, 0.32719740648249512, -0.2010970335331054, 0.46237490828984096, -0.067373020086801655, 0.41490580967378049, -0.015805173802265243, -0.11361746842279719, -0.1101205406963707, 0.075159152135245891, 0.011002165949018879, 0.50898500888340792, 0.5298473303958704, 0.027789106297050965, -0.13606079622192888, 0.45591554705199167, -0.10005270692399096, -0.50464684047706065, -0.07781035272920496, 0.54719920494918806, -0.037736935759505708, -0.28806107339580178, 0.015589885451478736, -0.4244734937984857, -0.56947465172389733, 0.041302028080157802, -0.58231106078351613, -0.2192963670651904, 0.28964708469609757, -0.18136478988590976, 0.17108588686881498, 0.026856993720335308, 0.095457458215019261, 0.028104045925652313, 0.097120833361521774, -0.36315167984947616, -0.50259571002549319, 0.26485977685598155, 0.044835049308860044, -0.13463488589842432, 0.60255741436410959, -0.47737304261860319, 0.60933291237404397, -0.49418438831270384, 0.82362677259611761, -0.1778789519939355, 0.049296436869418356, -0.41494778599432758, -0.038164160414528504, -0.12303997569642054, 0.40480551891206756, -0.59730413325082576, 0.13863994795620213, 0.031933051884205907, 0.35054068097802255, -0.35806158817708272, 0.0066799876618127687, -0.28339381630783184, 0.077403943275667783, -0.35761707964205908, 0.22438657253201871, -0.28564768079393132, 0.16896731242952062, 0.2917823300341395, -0.18693269698358508, -0.012009654842036531, -0.26244371518419884, -0.0061404155987216215, -0.36949969663124299, 0.212493457231065, -0.14349448604229664, 0.17192062072080372, -0.58012852988207142, -0.14999403083617785, -0.1148621627423248, 0.26284387128027875, 0.11550989325817035, -0.39220884635163028, 0.022782782285817368, 0.44507504858453512, 0.46712823122463809, -0.1398406651258276, 0.68050631436439024, 0.017099679311043926, 0.18990284569483376, -0.35296442508782899, 0.15272367888619764, -0.33574716230810742, 0.85529107929240433, -0.18706660083858534, 0.52018267005490026, 0.50575556358150253, 0.66994490311777555, -0.21595745211013417, -0.87136083953234544, -0.36903305808906062, -0.65306705192190218, -0.23854460691258075, -0.17837245451023256, -1.0736205466931559, 0.20521502040952982, -0.31880872939910954, -0.10415162569401895, -0.19449063226339286, -0.27991997656131434, 0.079144612646054727, 0.17757407746266904, -0.40748755389241409, -0.14356751833535286, 0.050859936344712246, -0.14609607286685708, -0.33852579626701423, -0.093741538504095945, 0.066484993432582268, -0.34594775130455857, 0.082995772536415643, 0.04098715577831645, -0.3034690383426194, 0.28739632895016154, -0.096132850794211008, -0.12710577154890135, -0.38529191871013796, -0.21481861891271323, -0.21646990156460455, 0.11603270975995321, -0.14826275987368212, -0.07685688116726376, 0.10421112311771343, 0.39619125536788824, -0.14484898610982885, -0.39959112250094214, -0.13651164681693462, 0.031411963728044695, 0.33361846853614147, 0.24276207461177263;
  var e_i;
  periods 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 121, 122, 123, 124, 125, 126, 127, 128, 129, 130, 131, 132, 133, 134, 135, 136, 137, 138, 139, 140, 141, 142, 143, 144, 145, 146, 147, 148, 149, 150, 151, 152, 153, 154, 155, 156, 157, 158, 159, 160, 161, 162, 163, 164, 165, 166, 167, 168, 169, 170, 171, 172, 173, 174, 175, 176, 177, 178, 179, 180, 181, 182, 183, 184, 185;
  values 0.94825886771240298, -1.9580749253777276, 1.5392735360917196, 0.083550270612722161, 0.30670746772667218, -2.9463545626681689, 0.35175706708542387, 1.7068907698812961, -0.40595477024358417, 1.1420709955676314, -0.67787106995547242, -0.81072180801178551, 0.28532266364347197, 1.0404568069536071, 0.44678687500510683, -0.014398171456600044, -0.31857079792968362, -0.47695177815009454, 2.1273423345545686, -0.48578303416632629, 0.51443843870640271, -0.083087676537095256, 0.24571413959243993, 0.41891787252226298, 0.20416798628521468, 0.31357962012319057, -1.5201787335574124, 0.169283839782957, 2.9066176418839147, 2.1589998274452999, -1.3243816043667826, 2.0632281088845765, -1.2397243045673012, -0.87965804654038282, 1.684697050471146, 0.070938707770126494, -1.2744648064898905, 1.0566749039567851, 1.7388981926188216, 0.57859884129249206, 1.4107160625601585, 1.545788857214198, 0.063257485529194135, 0.2118005053801344, 0.47644770758050242, -0.0010231785444630322, 1.0671497256448776, 0.17505281595807792, 0.70430104329239851, 0.69509279628653864, 0.78180321833921818, 1.0184029804661026, 0.34005796082083806, 0.33790979622045553, 0.71988453622451842, 0.57900719354619223, 1.6922141418027012, -1.2345372075713967, 1.3861951494053826, 0.22697724681488698, 1.3266127920163229, 0.9109644977324366, 0.50250064636475877, 0.75238925257828049, -0.0076604877042627615, 1.1933717951632488, -0.29400146974724189, -0.06223467431733435, -0.60209333119397634, 0.25598272548716344, 0.56806443948312124, 0.59289299379294536, 0.31421397088008007, -0.56450949955626351, 2.1160894449986118, -0.11860602212827981, 0.57276082639609205, 0.28494756483226857, 0.64317941933942802, -0.16907386739104743, 1.5652458540804535, 0.65215238372306539, 1.0656910506163115, -0.42776108137918656, 1.7077035243972172, 0.082947346624582849, -0.10156150392112671, 1.0186020765888593, 1.0058082882198387, 0.52455056645310849, 1.2901546089486131, 1.1231701884703083, 0.2361575413834813, 1.0975961068101792, 1.0634398929776212, 0.79487621864340119, 0.93574318624059627, 1.154230701177807, 0.43581559677406456, 1.8134603602837343, 1.6376282281210064, 1.0433780984108891, 0.61091208623373638, 1.6008561536342016, 1.1904687358565378, 1.8913153839630259, 2.1962171558265631, 1.136879639447788, 2.2562351481110494, 0.76515944980338468, 1.5686358365394195, 1.365107404735596, 1.1774087517927661, 1.2690950831458938, 1.3607996173300565, 2.1779935300548248, 0.83860288371459557, 0.99410838111949862, 1.6480852945795668, 0.93602903474027144, 0.95405483126113189, 0.35711879541393687, 1.9533407771798983, 0.53978883874729056, 0.869107462373502, 1.6674949957919876, 0.91536243524476668, 1.3824056405917269, 1.5282286560938652, 1.592340651224001, 0.38810510437809004, 1.4391217223101971, 0.44428801194383699, 0.9256900546268495, 0.95241706786453006, 1.4796193826156261, 1.430327426642422, 0.58789927008606979, 1.9627510096622396, 2.6295472242997846, 2.2627034839911988, 0.034719177097143054, 0.60495375576693367, 0.67111485775551571, 1.4500467177455738, -0.35960645286026466, 2.0620905755307648, 1.2324545111861374, 0.27962750215325027, 0.41345423238543449, 1.9899571359977635, 1.3246796227071418, 3.0673472998984983, 0.054556634258434017, 0.92839963580019624, 0.79237303485758315, 0.29202721559191513, 2.0575824780030993, 0.68265648949403701, 0.98743329335581309, 0.47286013977929187, 0.64664066935038034, 1.4581132247430619, 0.77528784190619493, 1.2159869153218896, 0.55156732505042771, 1.0718756986675673, 1.1854321556683389, 0.42078632105519154, 1.8332145054647884, 0.12863629237045376, 0.78472969802365422, 1.2944213976103329, 0.15300671846126676, 0.86118692951218501, 0.8210147949789951, 0.55308285866590623, 0.92662559286624646, 0.24918907576483351, 1.4126124534702758, 1.1133171181484163, 0.751246933691884, 0.6013468426663412, 0.87224389028394811, 0.18654952857496973;
  var e_r;
  periods 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 121, 122, 123, 124, 125, 126, 127, 128, 129, 130, 131, 132, 133, 134, 135, 136, 137, 138, 139, 140, 141, 142, 143, 144, 145, 146, 147, 148, 149, 150, 151, 152, 153, 154, 155, 156, 157, 158, 159, 160, 161, 162, 163, 164, 165, 166, 167, 168, 169, 170, 171, 172, 173, 174, 175, 176, 177, 178, 179, 180, 181, 182, 183, 184, 185;
  values -0.21235635881700249, -0.3503815139370034, 0.26143822906763142, -0.094072566424689211, -0.90031811848977927, -0.69639742972351582, -0.0079741859748941185, -0.079944911316511172, -0.37873292216454185, -0.20031884880598255, 0.10943109056244556, -0.21203784493928141, -0.38464036187671213, -0.19676552960309671, -0.029821095959934679, -0.067584024619201419, -0.19976113163449868, 0.003147307305300912, -0.26482521218580946, 0.12367705134309932, 0.058006894550392547, -0.10672597883175824, -0.26626021499136088, 0.072855703181162024, 0.59490694663386356, 0.11487702141373246, -0.59363450090576042, -0.45931277596904629, 1.2936649743644111, -0.10882874170708375, 0.39699436005466049, 0.3204820081186267, -0.53083876484566717, 0.52726796775116813, 0.30025415278099021, -0.58689563280552026, -0.19467215552366973, 0.28699140571015574, 0.095478485344304212, 0.23538245523004789, 0.11522458208455559, 0.17089120077689179, 0.31419240343404559, 0.44455646794508313, -0.33912982996751745, 0.0070893305354465877, 0.060659094518021039, 0.15877907153661697, 0.24050041489793145, 0.045315451350375562, 0.11109250836951208, 0.024608369038243625, -0.010633435618136837, 0.052846240741102952, 0.071763078620573337, 0.090079614610748954, 0.04088015535940908, -0.044306392243159312, 0.13894483584795311, 0.12304419744758488, 0.10374034962669385, 0.42213760406557865, 0.0013394152793196972, 0.17638348989912758, -0.038231648787686603, -0.09216281499770837, 0.13628858449212675, -0.085668127690800178, 0.14286144303985132, -0.21636184037544773, 0.068963413007710431, -0.0047083513652921814, -0.23905447588373946, -0.003632595317498483, -0.043188086317247201, -0.18352331143877784, -0.059462944648991621, 0.0066316627206251984, -0.16862404758255362, -0.02548350240535224, 0.077947747001785764, -0.02383642195592988, 0.074899344297793533, -0.013435633913078095, 0.11074492995383763, 0.20378216283125342, 0.11459458746130599, 0.06773001516160071, -0.022141084020064108, 0.059815928764400825, -0.016210256769536427, 0.17787493076683861, -0.039737148013303976, 0.042713276677466529, 0.18929106687483541, 0.070305141356599529, 0.028057244031751812, 0.2304134553699749, 0.13794637459551326, 0.018793334203836057, 0.020034922890811501, 0.15987464683607144, 0.015176666067171732, 0.11286644643342073, 0.005835670980008003, 0.092168907773185094, 0.15385625301732808, 0.32087001638301577, 0.011409546613661632, -0.024413469273352865, -0.18662585098933726, -0.015408605969448432, -0.21076814951534406, 0.012154886618881509, -0.099477831885494514, 0.072817330892583687, -0.24300273201744538, -0.16464668407226041, 0.063359375138019425, -0.3065568459044401, -0.13527208754896183, -0.23395802492585899, -0.092404429100537852, -0.15574827127250312, 0.13516547554025621, -0.061088066823013216, 0.035495464403133593, -0.10275817972638178, 0.085868809699510121, -0.051958590937360945, 0.18511228465771609, -0.026973779927699851, -0.012939538474676743, 0.098418283356194416, 0.096965805901451638, -0.092048150719688221, -0.17238994678970063, 0.086652520873287314, -0.17162528968629254, -0.13552471757319293, -0.46570093752717823, -0.41624921045708102, -0.048824603914211492, -0.78279883043202014, 0.76157735124125969, -0.3102157791999533, -0.14240206404784878, -0.19982593095353568, -0.10450769966845133, -0.71589408841230107, 0.024400838432428788, -0.06462631211319253, -0.39981194817622046, -0.37180660894043688, 0.064156956024140122, -0.12445582692557947, -0.3626100860375614, 0.21653754927573812, -0.19866512624178662, -0.24313611386648729, -0.19025356551405137, -0.82061585373393231, -0.58416906614332331, 1.0904701603013545, -0.53590208376123738, 0.23327403317965043, -0.35145929922597591, -0.17182358677562906, -0.0014446701547575448, -0.14269561412002635, -0.10388416565989168, -0.040074021760658773, -0.10433520459384187, -0.20948470678015815, -0.042167651779704572, 0.013391644095784215, -0.24280547846742284, 0.021373816876009644, -0.25132617423314851, 0.16843232869664793, -0.011786116053130957, 0.072251833291855666, -0.19961628501931955, -0.078428828152441968, -0.12943313663276471;
  var e_p;
  periods 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 121, 122, 123, 124, 125, 126, 127, 128, 129, 130, 131, 132, 133, 134, 135, 136, 137, 138, 139, 140, 141, 142, 143, 144, 145, 146, 147, 148, 149, 150, 151, 152, 153, 154, 155, 156, 157, 158, 159, 160, 161, 162, 163, 164, 165, 166, 167, 168, 169, 170, 171, 172, 173, 174, 175, 176, 177, 178, 179, 180, 181, 182, 183, 184, 185;
  values -0.16736378372074273, -0.060498903857961701, 0.088566363633917747, 0.23094432041132501, 0.058031926499030925, -0.21811103108802599, -0.32830618576792125, 0.20810821530280632, -0.0076403049313265668, -0.34167458890605573, -0.075712536728211252, -0.0080387862778368967, 0.18179814476681522, -0.063646230966255296, -0.1485441222545604, -0.064489687704996537, 0.34794206660071419, -0.22338871112972764, 0.075858042184409988, -0.074227008545066434, 0.14311360858725328, -0.060638603609884781, 0.23652934679009269, -0.090355469663262092, -0.15469877686404393, 0.052074771373443143, 0.13531069346510577, -0.22216582423188264, 0.29081335832046579, 0.18962349252053892, -0.18219446916847695, -0.063524529161104723, 0.043083499763209777, -0.2063907690511366, 0.19805684199117307, -0.034181809407488301, -0.075940706334386959, -0.14514598056223704, -0.027825342088613522, 0.13161475781316054, -0.16411237243516083, 0.098414788955803009, -0.026278102078734267, -0.11204007875240027, 0.10043455659626051, 0.078985406081475695, -0.094726134861378097, -0.081264454068947611, -0.088614756449268597, -0.049205638446914925, -0.06468208081707813, -0.080385925406819422, -0.032422116165270284, 0.0029944046333735259, -0.0008963314640172118, -0.039017270501166337, -0.082674299046988364, -0.10966862428341914, 0.1291023714445966, 0.14285411946509111, -0.075110708775395787, 0.067388940783165846, 0.10797260359052588, 0.010688623212670027, -0.058456358706815287, 0.082462891743149219, -0.01800989797787169, -0.00083243393640665712, -0.030108920754363503, 0.052901897065335997, -0.20586134009353621, 0.0047716963922173478, -0.10687612224512028, -0.23667919711899241, 0.029648619831824465, -0.16101093013557527, 0.10395553587731529, 0.0010260475999152206, 0.092518029999773432, 0.062642268670135268, -0.050898481557763726, 0.050216276894156704, 0.00594693345161376, 0.19188245599990661, -0.12089715654956726, 0.079702888189314272, 0.02035164206466954, 0.15710042772851376, -0.067739794079592838, 0.051598187187307493, -0.049135253120134274, -0.050069235982712609, 0.099519132355671724, 0.048191512366098553, -0.30251880256693386, 0.059345627526493722, -0.11885710901833384, -0.25547192770279142, 0.0015560788133610946, -0.023437051921169464, -0.026868963564124389, -0.011743635819598492, 0.11976798322629233, -0.051350937510967247, -0.010896194782590449, -0.25168318203220663, -0.096831147323210076, -0.11780267024948353, 0.0069742535343365261, -0.059367599359495017, 0.17041386501055364, -0.093553564210074755, 0.052732773509158164, 0.14429785624358538, -0.055011020744949866, 0.023146432616370071, 0.20459664244484008, -0.096764847008636051, -0.0027728505947485407, -0.070393921892039107, -0.040201109754788078, 0.14183715468533944, -0.00057537000582946079, -0.12431055773029541, 0.091273105847635191, 0.01243563965154912, 0.088963084795369615, 0.035237912198534865, 0.012798235585352686, -0.091942790114690448, 0.11237318714044474, 0.052178046520756388, -0.13963155683739761, -0.026339026552860866, -0.025193657795756937, 0.058718853998636113, -0.029593697805065343, -0.06608887447507357, 0.080787795554528363, 0.25815298264373665, 0.26120880452724454, 0.17212973960733485, -0.48952309105414415, -0.1567030718985164, -0.086690412988159438, 0.20601501464438424, 0.1578239153014287, 0.11059249385026802, 0.1069258525870338, -0.013544654668766377, 0.16120533386231536, 0.086897810965830977, 0.049599645774149173, -0.045375476413174229, -0.13433368556923728, 0.14901340638756275, -0.26916280201331161, 0.19558665801348515, 0.065198199174615987, 0.14079105849023432, 0.010025084537364136, 0.013750170138367207, 0.0049064897382663899, -0.14832526045886635, 0.023017847507031491, -0.34155250129530257, 0.41439516201042542, -0.1698821943758162, -0.14646729350232626, 0.0092762011915991198, 0.075987855676437302, -0.028946867561525466, 0.0086867332447134148, 0.04601025459848157, -0.056424992091888594, -0.08368046120993218, 0.094332101951057803, -0.050785533036059954, 0.17472736261173569, -0.17669834605850199, 0.094816159748751794, -0.16777308440798702, 0.17184028241335184, 0.0053344447972795495, -0.10041993987094686;
  var e_w;
  periods 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 121, 122, 123, 124, 125, 126, 127, 128, 129, 130, 131, 132, 133, 134, 135, 136, 137, 138, 139, 140, 141, 142, 143, 144, 145, 146, 147, 148, 149, 150, 151, 152, 153, 154, 155, 156, 157, 158, 159, 160, 161, 162, 163, 164, 165, 166, 167, 168, 169, 170, 171, 172, 173, 174, 175, 176, 177, 178, 179, 180, 181, 182, 183, 184, 185;
  values 0.027972883885475953, 0.39206531191188354, 0.39050189308683975, 0.67404554575307007, 0.4642707569577767, 0.42658809942250298, -0.13124711317739202, 0.34871714726672209, 0.13671897392204607, -0.044338054486389361, 0.4640682563535336, 0.28038796025274076, 0.38034875320541672, -0.029116622321711274, 0.22534142010059144, 0.30749984484565507, 0.45074144672671385, 0.1596335858473015, -0.17666021572962792, 0.21480899488466978, 0.52220363336665043, 0.30155990438563468, 0.30006619610749191, -0.11731775081919674, 0.37160922998539536, 0.48248096340911711, 0.98129726073198076, -0.13112614604785744, 0.30642919430710358, 0.51134408111152652, 0.13238528494887389, 0.57774979475050769, 0.19448695802599864, 0.68857017995379577, 0.22270701732945256, 0.10760083697961362, 0.12322714887942383, -0.048750739181023892, 0.02502163733982829, -0.31684704728747243, 0.031271838794653249, 0.32841595058114009, -0.25504741671732151, 0.096736949755197713, -0.09484186597692508, -0.11255017964007386, -0.13808556334632369, -0.010700890460745054, 0.29178593246618634, 0.016754030471237955, 0.24785883922186938, 0.093793548113080591, -0.0477407366178444, -0.297620279917089, -0.17339174891561795, 0.097102871932319465, -0.060203243407108073, 0.069397526236563312, -0.053344825274364419, -0.20782324727637774, -0.38534583954558044, -0.47236410075945817, -0.22728041066457941, -0.086729678408100599, -0.048188649104153568, 0.21651391167757428, 0.062808201302883726, -0.18777386582113242, -0.11109999111934059, 0.044244149166422199, 0.097354588654018623, 0.064540477521576059, -0.036650726688353084, 0.18857694479694606, -0.13462639686368674, -0.23452447192912562, -0.255635295651573, -0.65198107289875962, 0.17064741709744163, -0.55426841329903453, -0.23335489824426878, -0.7206981032903006, -0.065695787538609343, -0.43155174392541457, -0.41568474299124353, -0.2304165570255034, -0.39108846259932967, -0.2779241597690652, -0.3943633451847689, -0.20012255720679065, -0.45910471102053169, -0.43008191205232671, -0.31525530643416921, -0.30810189724746223, -0.41974996308313867, -0.29277289743932133, -0.01665200703108553, -0.25421974111421919, -0.35078123194273342, -0.13386334936644018, -0.60761320711917677, -0.0002327166695428654, -0.57887043176403574, -0.38452295236508327, -0.064343887277345857, 0.62729851787701685, -0.94672942203443011, 0.077198576596427426, -0.58917089108007636, 0.43351755107239082, -0.36625566813304561, -0.48284699338996273, -0.054844536405391671, -0.174208792925966, -0.17903852853075922, -0.22236828746577492, -0.26911505169845285, -0.28537662063717778, 0.4044858200084806, -0.23729177881589425, -0.096132865058756664, -0.73266022939210773, 0.34785810229717251, -0.22769582243279629, -0.5018299932803878, -0.27344094621043175, -0.24822401602493654, -0.27354662390890339, -0.40912307621922583, 0.21487099427707063, -0.61684530109476721, -0.44412310394045429, 0.47407815080405113, 0.13202204922512617, -0.83525109964404542, -0.11811964448461666, -0.13630376433375804, 0.034087157524660502, -0.70162303903817413, 0.36970843764501554, 1.2379015757694327, -1.1261418527017186, 0.91264464477005491, -0.3748171131058089, -0.30127696415333072, -0.20541524052701479, 0.27662292141226502, -0.16362043453031436, -0.10121878848546174, 0.53753848664571324, -0.78513207252264849, 0.28760037929247617, -0.57361970417598496, 0.72713404768187295, -0.43540615276523509, -0.22786854878396545, 0.76275395534505652, -1.1805682398010044, 0.47972764460447181, -0.48579313628538073, -0.12011749424503451, 0.49855814761041056, -0.986646499338242, -0.3221626942336307, 0.32358849102964887, -0.019579019773906674, 0.28172114920298919, -0.63786054313704776, -0.222456089461296, -0.3302612756843552, -0.06735918149566876, -0.327757113947104, 0.073546851066364896, -0.24228733458248258, -0.12495415809081703, -0.067151507404873356, -0.0057664367540593347, -0.51304212192150978, -0.31516597421492931, 0.00025100941184461305, -0.33096261712770603, 0.41103900620177147, -0.41314499873339294, -0.47778116651737373, -0.11181464686744373;
  var e_lk;
  periods 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 121, 122, 123, 124, 125, 126, 127, 128, 129, 130, 131, 132, 133, 134, 135, 136, 137, 138, 139, 140, 141, 142, 143, 144, 145, 146, 147, 148, 149, 150, 151, 152, 153, 154, 155, 156, 157, 158, 159, 160, 161, 162, 163, 164, 165, 166, 167, 168, 169, 170, 171, 172, 173, 174, 175, 176, 177, 178, 179, 180, 181, 182, 183, 184, 185;
  values 0.95208278459207207, 0.23186615206745148, 0.611724661994829, 0.53350957342747685, -0.17683368391225537, 0.18244337965263491, -0.34597491466059832, -0.4738138263751529, -0.12345445659064276, -0.50933974371433544, -0.41670886176273553, 0.38180713732798366, 0.074191243297250672, -0.13686435881689543, -0.30386832664687125, -0.14917293179993724, -0.047110000544817093, 0.33386398598064482, 0.069267776126525432, -0.41822386892213015, -0.29021823238896383, 0.42778756209620361, 0.11395079671844832, 0.3564947575310074, 0.94291456800153139, 0.19384364582541624, -0.76953577053445865, 0.75709603383316781, -0.14159223264397744, -0.2718810509836922, 0.18396431534410898, -0.8863528257149127, 0.36968236211843603, 0.5245181535953547, -0.16890386710124838, 0.51391181095833749, 0.19232346606845394, -0.89881207399615826, 0.016576893392668421, 0.26242538115436648, -0.75357605716203091, -0.47758866432773639, 0.65187002548364337, -0.54440579880665674, 0.69250338077268092, 0.21667821914878849, 0.095685444772187753, 0.13624467908523819, -0.19526156508925308, 0.46353442482162494, -0.44400664609373558, 0.068838416524405421, 0.18017933311654086, -0.12860314059563069, -0.15928306984019611, -0.37284259858008095, 0.20930088887773832, 0.28300761855116152, -0.20556286736461035, 0.5590504767759259, 0.15869552309512278, 0.42388190522100139, 0.2648291281989168, -0.13853825824098365, 0.06542882312789583, -0.31265936054979254, 0.10205989389550935, -0.25212832535669938, 0.28260174767687812, -0.61775801749280024, 0.84539931374008737, -0.77776416075306709, 0.5689229826922354, 0.31327391253277415, 0.026566376431049938, 0.26876951347836603, 0.0056446256103973415, -0.724165895096885, -0.043854856499876312, 0.37342930640807748, -0.23971609338821895, -0.24924843014262574, 0.095844600016362441, 0.042489358028792321, -0.13053312061129854, 0.23419490743023896, 0.35757249278813003, -0.028769310514640236, -0.14601238438144892, 0.2501560733973156, 0.047762581585731809, 0.00086562457646216463, 0.2308595395357802, -0.055404302473610785, -0.10422693022792671, 0.0082833233068911345, 0.69300789559741693, -0.50821976213325648, 0.74034975497558397, 0.53502063437924341, -0.25358512508571629, 0.033656849154168153, 0.12373785756155856, 0.0075094530822263673, 0.2214566485123706, 0.56852238268335731, 0.044106479324478823, 0.52467357692245442, 0.79924914067868635, -0.80449265068561937, -0.72067572084044418, -0.28006229849988462, -0.37726146550810902, -0.50046690872532218, 0.19783683480596584, 0.7894828086355079, -0.21270476100865143, -0.78459682727700097, -0.57347077737907637, -0.62988016896246435, -0.42290664014663865, 0.2179759062770496, -0.092202599976100183, 0.62548135579644559, -0.61962535218949022, 0.17214146667790103, 0.95694118268803297, 0.14471956780084821, 0.13781976503564036, -0.14237400456240304, -0.1533494964647425, 0.11224860501596549, -0.22365822410138314, 0.12496488157505256, -0.3460150996775273, 1.5396550064934911, 1.1383707188094825, 0.43542546061080167, 1.0781738999459207, -0.1186057946400438, 1.8910557708003068, -1.3286841506332767, -0.88927719749271583, -2.6846999045614686, 0.51310852887818681, -1.0838836203592845, 0.70982792481640944, 0.16181250675433476, -0.4731865810953384, 0.42500848195657093, -0.4582237469591558, 1.7583507233702893, -1.4680243491446612, -0.255987635807498, -0.23441001408301274, -0.079240236299417469, -0.33061734865146003, -0.25320468781082145, -0.13800986640601137, -0.37444838454191315, 0.68227943750944697, -0.62659276739157321, 0.1358056806684276, 0.42621459714980831, 0.49571521989145301, -0.70889209577050905, 0.12927206817047157, 1.0482892267189974, -0.16100728847294679, 0.33274219065327354, -0.96734594174434196, -0.078369083078776505, -0.1476092808993536, -0.30106595505762629, 0.020434904618728832, 0.27525675912350106, -0.21418985381449787, -0.044293896877709814, 0.011767905221318219, 0.68823494974897426, 0.41139390099753076, -0.37997626117180866, 0.0078677795832085388, 0.27997365683183956, -0.25038115869567101;
  var e_qe_b;
  periods 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 121, 122, 123, 124, 125, 126, 127, 128, 129, 130, 131, 132, 133, 134, 135, 136, 137, 138, 139, 140, 141, 142, 143, 144, 145, 146, 147, 148, 149, 150, 151, 152, 153, 154, 155, 156, 157, 158, 159, 160, 161, 162, 163, 164, 165, 166, 167, 168, 169, 170, 171, 172, 173, 174, 175, 176, 177, 178, 179, 180, 181, 182, 183, 184, 185;
  values -0.17078505055438062, -0.064853995478562312, 0.19436104525279407, -0.25333887717858011, 0.53184847133944957, -0.27950588820201416, -0.33086637104976557, 0.07883408352084581, 0.28583409429414175, 0.065295872256925555, -0.20550462412650308, -0.0087353901237359772, -0.013134931041198429, -0.13897202742417195, 0.18156468538761275, 0.083920589225032663, -0.13649824255565343, 0.33353581631364698, -0.19052592704454213, -0.083984186520939558, -0.18020159010239656, 0.11449814721695346, -0.030185833121079933, 0.16099056844424464, -0.023283105537697163, 0.062350288410975598, -0.27904074865046086, 0.084968521634307029, 0.020696291397216265, 0.036640569951344092, 0.091257035832273112, -0.10722874014036547, 0.11782974091740751, -0.17891507856159605, 0.22632640513295693, 0.11415128587625165, -0.24550773372067308, 0.21972357153335914, -0.016573983254850721, -0.33321779428236609, 0.0037257012808959772, 0.15992683764154531, -0.088231232788907599, -0.041710106307616963, 0.08680270300821738, 0.07853377182834255, 0.088254575291396728, -0.10769022405104918, -0.044768284537755824, 0.066109261501799826, -0.040783807552582617, -0.13884514959110428, 0.032020395435043897, 0.21865075194395223, 0.023284551633428359, -0.34233184924507071, -0.082462378538582765, 0.075826068900409799, 0.16698554131572185, 0.15539505181305613, 0.070689613952730559, -0.1916147073006694, -0.010913729136930461, 0.089372493559834926, 0.05183212228911354, -0.11278799645213834, -0.008730859271519658, 0.0066995134256349889, -0.23167654477695504, 0.094076598993668908, 0.19440366346517066, 0.080889193869436785, -0.31312249597200892, 0.095955945223712244, -0.080422014682886872, 0.082315879971597436, -0.086045980634740046, 0.14300246704097092, -0.046760193554566815, 0.17463464142383142, -0.02416638575466552, 0.035745823989854396, -0.12345195473299533, -0.10980894155210576, 0.17870134775429034, 0.0038409132631470671, 0.045880059510827888, -0.050515333042252031, -0.036264753645144913, 0.040830124621428272, -0.18152332146023384, -0.2289507559792669, 0.42425414249409771, -0.031073640485938862, -0.24125750467181462, 0.14632790160577497, 0.0027268224056907408, 0.18035373536993668, -0.061402342320091091, -0.13124477697989714, -0.010420968841075962, -0.062695037789659389, 0.28640784485321341, -0.064024920336676852, -0.19032397204190318, -0.062989568494036766, -0.049657049921396204, 0.095830011567749923, 0.12550428908898478, -0.14835603899564839, 0.1077618616330569, 0.052284924998233819, -0.067362878396652878, 0.084569811704066133, -0.081785683856342092, 0.12738842862701216, 0.013609539470103255, -0.20595736876389048, -0.052916759809474141, -0.05708300170869466, 0.29921465731913649, -0.023336379443916633, -0.058296952791427548, 0.20551830712936195, -0.010098793648417819, -0.37191350338641244, -0.08949397808467896, 0.24492852169808332, 0.055685415094412667, -0.22072165190880672, 0.038321977851044201, 0.16781853071949845, -0.01129294771526718, -0.26409565059953855, 0.29978857820918481, -0.021235277187632844, -0.066159622322813125, -0.15832365307904808, 0.48380127614082058, 0.11965304445798015, 0.38211362582143749, -0.12156652550492782, 0.058777591876951661, 0.23263841928753543, 0.64937003707405394, -0.73642398578363033, -0.28953824591456923, -0.19535796794559701, 0.89943865532297373, 0.55275861137457472, 0.070245997301122062, 0.27717593496223958, -0.6058164650870157, 0.34085167152889895, 0.29200504508451675, 0.31694220033888698, 0.065158906106452932, -0.13065634338567941, 0.37675546025729173, 0.188410680660651, 0.34331981912868864, -0.31361993442124231, -0.27880638419816245, 0.068519818109494812, -0.3756346330814842, -0.18167684348761887, 0.3112483710898068, -0.011247238130676419, -0.13533632099975332, -0.010116927609515877, 0.065776900270669431, 0.091276998100033452, -0.0064386147589433323, 0.1389456647996585, -0.014338173132525578, -0.18449462305735076, 0.08760111196847177, -0.11498386692269269, 0.094101650657745547, 0.033614746446523881, -0.17760956137302442, -0.025332668108074809, 0.1944743276921789, 0.28172394441364002, 0.0037696857163208148;
  var e_qe_k;
  periods 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 121, 122, 123, 124, 125, 126, 127, 128, 129, 130, 131, 132, 133, 134, 135, 136, 137, 138, 139, 140, 141, 142, 143, 144, 145, 146, 147, 148, 149, 150, 151, 152, 153, 154, 155, 156, 157, 158, 159, 160, 161, 162, 163, 164, 165, 166, 167, 168, 169, 170, 171, 172, 173, 174, 175, 176, 177, 178, 179, 180, 181, 182, 183, 184, 185;
  values 0.2572500311385037, -0.1820785694202047, 0.12967695295146198, -0.080326629102684455, -0.090689344997070376, 0.20186084580291791, -0.061885370186317359, -0.13887489302991565, 0.21290483070486307, -0.13861429245379106, -0.23137239991685302, 0.49682820972959096, -0.13312931372362677, -0.0017742996154670742, -0.17838953807143695, -0.085630861895205371, 0.13936761851646617, 0.20126461736852036, 0.0083026893729208143, -0.43027585669192481, 0.20503721944175951, 0.13956557165771402, 0.019098024007501622, -0.00048161025965271788, -0.077037461853542918, -0.070026813104817329, 0.11447609538840856, -0.20899606575489671, 0.12838939240185718, 0.069522176583570433, 0.006483768789983863, -0.29582233405070213, 0.080998457528724199, 0.18543948411530345, -0.051912021161417209, 0.1971750267317921, -0.031939996433390197, -0.20736229482705204, -0.040489183699606884, 0.092903435489936681, 0.10207854379164442, -0.27181225293799155, 0.22721386319535208, -0.21700640727987705, 0.21463834240294194, -0.02625679243784055, 0.12327720959325619, -0.07867207289527392, 0.049736326071658794, -0.020119487527253323, -0.14219958449820894, -0.076481639749921532, 0.26212800263833302, -0.11273945793189336, -0.018044699817844595, -0.10556305571776589, 0.03169617021304362, 0.14205338227754657, 0.13252915389831715, -0.29931110044448028, 0.080131651549174523, 0.1886572491073322, -0.19334204934535981, 0.16987259200522725, 0.030042816565714094, -0.2555610292421775, 0.050068091248712837, 0.11311356339560287, -0.20959770254161461, 0.060381879000263268, 0.10462212518823796, 0.0016649012179585023, 0.042184804387145856, 0.065496128053811623, -0.13445043718475913, 0.058256313223073307, -0.30623267213154681, 0.23339313257924069, 0.015912069936559647, 0.050116583921565337, -0.02120489610019723, -0.079765051533066067, 0.16492273474456709, 0.0095394276349895744, -0.2216067689121908, 0.12712016251436556, -0.11689686447578759, 0.15715414777531017, -0.044873233304197867, 0.081577171067401588, -0.12588430517644389, 0.022752155349623625, -0.018574738737217773, 0.14853384200482173, 0.037043917828604292, -0.075381478317236655, -0.3138955056714528, 0.029076654294242135, 0.41030814493391432, -0.23582436957708205, 0.30281876486425852, -0.39863405819181869, 0.13655554653203991, -0.10342063091795115, 0.31699016952880049, -0.14587734927483273, -0.050798328671196456, -0.14844636180367132, 0.073739800350900164, 0.2549884691776107, -0.22742617594567663, 0.10808502257304409, -0.13699399535028706, 0.0019574998334690604, 0.10018041944433759, -0.076500307570030984, -0.075940881774875749, -0.081518298351144949, 0.13590915703815309, 0.10115398628689001, -0.032922201816147183, -0.15429837653684239, 0.25520942770123839, 0.043379379158458325, -0.15455163709325734, 0.031306063711603736, -0.0023100811936411798, -0.18822578329102663, 0.077315810118207387, 0.19435937975715672, -0.21035015997270268, 0.13649401595058716, 0.05581891820346991, -0.063607652420569913, -0.20061122949093904, 0.35665420658069841, -0.11504627588540338, -0.1966473693633706, -0.098377739990464647, 0.19256860007495913, 0.20707594371139479, 0.7593227200358923, 0.70767186071322374, 0.73599178928141895, 0.38301291871540794, -0.071867388185534856, -0.32794783436533698, -0.57424081642621949, -0.68240789042560657, 0.12790231099099494, -0.297408156119425, 0.3389138318054149, -0.25840473901885108, 0.70478303636326678, -0.13816857272987576, -0.25406000155063874, 0.94322097112525149, 0.039012522040701117, 0.26793672812777308, 0.24211858141888473, 0.16030011994371335, -0.1429507016222743, 0.56147155490162204, -0.37458375260948895, 0.11096165296447444, -0.07046092773988806, -0.33889054321464662, 0.43225904193879566, 0.12973487848784229, -0.17723681158922372, 0.2611580747115807, 0.02238022245389585, 0.060738396202508177, -0.0073492847561971043, 0.040106436208684842, 0.087130555664699974, 0.021486868837622027, -0.011925353205321934, 0.032180882042997211, -0.076917418614028732, -0.020656319914199257, -0.084085207095370693, 0.28122613609760905, 0.0044144462598214992, -0.22941991337306231;
  var e_cbl;
  periods 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 121, 122, 123, 124, 125, 126, 127, 128, 129, 130, 131, 132, 133, 134, 135, 136, 137, 138, 139, 140, 141, 142, 143, 144, 145, 146, 147, 148, 149, 150, 151, 152, 153, 154, 155, 156, 157, 158, 159, 160, 161, 162, 163, 164, 165, 166, 167, 168, 169, 170, 171, 172, 173, 174, 175, 176, 177, 178, 179, 180, 181, 182, 183, 184, 185;
  values -0.066130649756833748, -0.016184361423275694, -0.022467897534435267, 0.11214553126779497, -0.08117786474562988, 0.10274278145856944, -0.042649786827735306, -0.044782909119758567, -0.028930480782965586, 0.033587083688635333, -0.038553440910483107, -0.066069354941823838, 0.12482163180693877, -0.078009874449742125, -0.068127814906653969, 0.1686663697136444, -0.054352381138368377, -0.069274905573609741, 0.05368231125466958, 0.016250775960897839, -0.024985589803145639, -0.066596792420589315, 0.080009595547307993, 0.0066617723885610278, 0.022064106291046062, -0.065369984139237419, -0.0068471787443563758, 0.020571651798426637, 0.037098877112781585, -0.060601613864095426, 0.14740650002368588, -0.064183946926399865, -0.014284182738960444, -0.030019871737369933, 0.03740542370365571, -0.046866339654961564, 0.00046105226568348627, 0.046585648084724637, 0.011371761266131236, -0.018163044772156939, 0.0058729422456802053, 0.055626847766424715, 0.021519715789972558, -0.082091081848440647, 0.037720963686162699, -0.0013828949709317898, -0.051306292469496251, -0.010040205300114145, 0.06494346762489013, -0.055837768993779145, -0.01187188510793958, 0.1141606773113495, 0.0084958903060383152, -0.074730207745351121, -0.027663936420995277, -0.0085797567369710042, 0.12754711065566535, -0.03168067175123887, -0.077979239744212281, 0.060867020327498265, -0.083150574236663943, 0.010718400616853708, -0.033505427117076582, 0.026024897607498265, 0.14984155869360161, -0.085152088792320751, -0.027435204466865742, -0.026859147548894315, 0.11334614425957462, -0.079061201732816944, -0.079240381257053488, 0.02375792328823639, 0.039993714662270877, -0.061108742398255922, 0.17743171012974981, -0.10629833544720677, -0.028957363310562482, -0.016504066378250446, 0.0084711025490803674, 0.0017302533392599729, 0.046524496588395595, -0.036431897620047157, -0.042816626800246928, -0.037077504661702239, 0.067736072603239675, -0.080127303793280105, 0.049294375520529503, 0.026896883261635682, 0.0051782451434707558, -0.019327831853697703, -0.062460597621714825, 0.039085446874672296, 0.060890656321677776, -0.029096124673111318, -0.086272363130459925, 0.10820579324344114, -0.081979122622760664, 0.04932088816851693, 0.099761821163851683, -0.19515189850012235, 0.048383637791323056, 0.019708484046518048, 0.02665509881017971, 0.059854125784930143, -0.05905136891768243, 0.064253890516658682, -0.11619400123068493, 0.032972482226420262, -0.026062598158974427, -0.0015207369652065277, 0.018259180435442113, 0.00531871929063158, 0.079295227468214186, 0.019312449052622395, -0.03123572269167996, -0.10757997451047513, 0.13756235225367699, -0.047659327666691828, -0.031032186244769944, 0.057540954637649987, -0.03710051312048146, -0.049604693137050855, 0.007315018642977027, 0.10163079014424815, 0.021629877628939854, 0.0058212716133235086, 0.070853266438864096, -0.13126505541919539, -0.02525991385837539, 0.063805054362212857, 0.039368595947779889, 0.023834065618957907, 0.024456402446804068, -0.11964400436367632, 0.046635022827518698, 0.021837091866707306, -0.073541843953432093, 0.43282782393048724, 0.92434890738724518, 0.70073044882747615, 6.7040643330747969, 0.40929362490122417, 0.17107588119800787, -1.0979442072463304, -0.50014731512108646, -0.48227219133959198, -0.029116937684342398, -0.015266950271722937, -0.22397045899591664, -0.018669096527175254, 0.11733505628141983, -0.052515410624288217, 0.029477445213453263, 0.54103032808778939, -0.30564718290510512, 0.11526768987636118, 0.0046728151104848212, -0.019886347118989674, 0.05361177337748408, -0.088342424586640031, 0.045514769873881679, -0.063734217864491835, 0.10073863174333554, -0.055142958217002089, 0.035593447467917504, 0.16846078254144578, -0.22892572106128048, -0.011047109098510033, -0.019289836148182738, 0.037235718578482915, -0.0054686384012071357, 0.060828709478410341, 0.012684723381340661, -0.13579565191036599, 0.057565403251466911, -0.038834022072442485, -0.0072533070720342237, 0.12048279114145355, -0.10143827541782589, 0.032431132555323067, 0.018867378989231347, -0.058439631553222904, -0.037104882121309059, 0.052817609906144515, 0.033162510681189805;
end;

occbin_setup;
occbin_solver(simul_periods=185, simul_check_ahead_periods=64);
