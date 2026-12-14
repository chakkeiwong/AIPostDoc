# D85 Normalized Replay Diff

## H2_total_incentive_zero
```diff
--- D76 positive replay normalized
+++ D84 H2_total_incentive_zero replay normalized
@@ -26,7 +26,7 @@
 theta = 0.823; // D64 active-row start assignment for d64i_integrated_candidate_mh40
 mat = 0.975;
 r_c = 0.04;
-lamb_cbl = 0.149; // D75 fixed-low lamb_cbl sensitivity for d75d_joint_phiy_lev_pac_theta_lcbl_fixed0149
+lamb_cbl = 0; // DXX: H2_total_incentive_zero
 elb_level = 0.05;
 B_Y = 3.152;
 LEV = 1.298515716540152; // D75 active-row start for d75d_joint_phiy_lev_pac_theta_lcbl_fixed0149
@@ -127,7 +127,7 @@
 LAMB_K = (NU_K*KB_Y+NU_B*QB*BB_Y+NU_N*N_Y)/(KB_Y+(RB-R)/(RK-R)*QB*BB_Y);
 lamb_b = (RB-R)/(RK-R)*LAMB_K;
 MU = NU_K/(LAMB_K-NU_K);
-NU_CBL = betabar*theta*rho_cbl*(MU*lamb_cbl+OM*R)/(1-betabar*theta*rho_cbl*(1+MU));
+NU_CBL = 0; // DXX: zero liquidity shadow value parameter
 x_bar = -(PI/((beta)*(gamma)^(-sig_c))-1)*100 + elb_level;
 Y = (L_K*K_Y)^(-1)*L;
 C = C_Y*Y;
@@ -186,7 +186,7 @@
 #DYN_LAMB_K = (DYN_NU_K*DYN_KB_Y+DYN_NU_B*DYN_QB*DYN_BB_Y+DYN_NU_N*DYN_N_Y)/(DYN_KB_Y+(DYN_RB-DYN_R)/(DYN_RK-DYN_R)*DYN_QB*DYN_BB_Y);
 #DYN_lamb_b = (DYN_RB-DYN_R)/(DYN_RK-DYN_R)*DYN_LAMB_K;
 #DYN_MU = DYN_NU_K/(DYN_LAMB_K-DYN_NU_K);
-#DYN_NU_CBL = DYN_betabar*theta*rho_cbl*(DYN_MU*lamb_cbl+DYN_OM*DYN_R)/(1-DYN_betabar*theta*rho_cbl*(1+DYN_MU));
+#DYN_NU_CBL = 0; // DXX: zero model-local CBL shadow value
 #DYN_x_bar = -(DYN_PI/((DYN_beta)*(DYN_gamma)^(-sig_c))-1)*100 + elb_level;
 #DYN_Y = (DYN_L_K*DYN_K_Y)^(-1)*L;
 #DYN_C = DYN_C_Y*DYN_Y;
@@ -577,4 +577,4 @@
 mean_l,0.0,-10,10,NORMAL_PDF,0.0,2.0;
 end;
 varobs GDP Cons Inv Lab Infl Wage FFR CB_Bonds_10Y CBL CB_Loans GZSpread;
-estimation(mode_file='MODE_STEM', datafile='DATA_FILE', first_obs=1, nobs=187, mode_compute=0, mh_replic=0, mh_nblocks=1, mh_drop=0, mh_jscale=0.05, cova_compute=1, lik_init=1, prefilter=0, sub_draws=0, nodisplay, nograph, nodiagnostic);
+estimation(mode_file='REPLAY_NAME_mode', datafile='DATA_FILE', first_obs=1, nobs=187, mode_compute=0, mh_replic=0, mh_nblocks=1, mh_drop=0, mh_jscale=0.05, cova_compute=1, lik_init=1, prefilter=0, sub_draws=0, nodisplay, nograph, nodiagnostic);
```

## H3_full_bank_dynamics_zero
```diff
--- D76 positive replay normalized
+++ D84 H3_full_bank_dynamics_zero replay normalized
@@ -26,7 +26,7 @@
 theta = 0.823; // D64 active-row start assignment for d64i_integrated_candidate_mh40
 mat = 0.975;
 r_c = 0.04;
-lamb_cbl = 0.149; // D75 fixed-low lamb_cbl sensitivity for d75d_joint_phiy_lev_pac_theta_lcbl_fixed0149
+lamb_cbl = 0; // DXX: H3_full_bank_dynamics_zero
 elb_level = 0.05;
 B_Y = 3.152;
 LEV = 1.298515716540152; // D75 active-row start for d75d_joint_phiy_lev_pac_theta_lcbl_fixed0149
@@ -127,7 +127,7 @@
 LAMB_K = (NU_K*KB_Y+NU_B*QB*BB_Y+NU_N*N_Y)/(KB_Y+(RB-R)/(RK-R)*QB*BB_Y);
 lamb_b = (RB-R)/(RK-R)*LAMB_K;
 MU = NU_K/(LAMB_K-NU_K);
-NU_CBL = betabar*theta*rho_cbl*(MU*lamb_cbl+OM*R)/(1-betabar*theta*rho_cbl*(1+MU));
+NU_CBL = 0; // DXX: zero liquidity shadow value parameter
 x_bar = -(PI/((beta)*(gamma)^(-sig_c))-1)*100 + elb_level;
 Y = (L_K*K_Y)^(-1)*L;
 C = C_Y*Y;
@@ -186,7 +186,7 @@
 #DYN_LAMB_K = (DYN_NU_K*DYN_KB_Y+DYN_NU_B*DYN_QB*DYN_BB_Y+DYN_NU_N*DYN_N_Y)/(DYN_KB_Y+(DYN_RB-DYN_R)/(DYN_RK-DYN_R)*DYN_QB*DYN_BB_Y);
 #DYN_lamb_b = (DYN_RB-DYN_R)/(DYN_RK-DYN_R)*DYN_LAMB_K;
 #DYN_MU = DYN_NU_K/(DYN_LAMB_K-DYN_NU_K);
-#DYN_NU_CBL = DYN_betabar*theta*rho_cbl*(DYN_MU*lamb_cbl+DYN_OM*DYN_R)/(1-DYN_betabar*theta*rho_cbl*(1+DYN_MU));
+#DYN_NU_CBL = 0; // DXX: zero model-local CBL shadow value
 #DYN_x_bar = -(DYN_PI/((DYN_beta)*(DYN_gamma)^(-sig_c))-1)*100 + elb_level;
 #DYN_Y = (DYN_L_K*DYN_K_Y)^(-1)*L;
 #DYN_C = DYN_C_Y*DYN_Y;
@@ -269,7 +269,7 @@
 [name='NRP-016 old-bank net worth CBL_EXECUTABLE_CONVENTION_FLAG YAML-L66']
 n*DYN_N_Y = theta/DYN_gamma*(DYN_RK*DYN_KB_Y*rk +(DYN_RK-DYN_R)*DYN_KB_Y*(q(-1)+kb(-1))
 + DYN_RB*DYN_QB*DYN_BB_Y*rb + (DYN_RB-DYN_R)*DYN_QB*DYN_BB_Y*(qb(-1)+bb(-1))
-+ (DYN_R-DYN_RCBL)/DYN_Y*cbl(-1) - DYN_R*DYN_D_Y*rd(-1) + n(-1)*DYN_R*DYN_N_Y) + nn*DYN_N_N;
++ 0*cbl(-1) - DYN_R*DYN_D_Y*rd(-1) + n(-1)*DYN_R*DYN_N_Y) + nn*DYN_N_N;
 [name='NRP-017A L68-A_BANK_HELD_KB_BB new-bankers net worth source-favored']
 nn*DYN_N_N = DYN_omega/DYN_gamma*(DYN_KB_Y*(q(-1)+kb(-1)) + DYN_QB*DYN_BB_Y*(qb(-1)+bb(-1)));
 [name='NRP-018 government budget constraint YAML-L72']
@@ -577,4 +577,4 @@
 mean_l,0.0,-10,10,NORMAL_PDF,0.0,2.0;
 end;
 varobs GDP Cons Inv Lab Infl Wage FFR CB_Bonds_10Y CBL CB_Loans GZSpread;
-estimation(mode_file='MODE_STEM', datafile='DATA_FILE', first_obs=1, nobs=187, mode_compute=0, mh_replic=0, mh_nblocks=1, mh_drop=0, mh_jscale=0.05, cova_compute=1, lik_init=1, prefilter=0, sub_draws=0, nodisplay, nograph, nodiagnostic);
+estimation(mode_file='REPLAY_NAME_mode', datafile='DATA_FILE', first_obs=1, nobs=187, mode_compute=0, mh_replic=0, mh_nblocks=1, mh_drop=0, mh_jscale=0.05, cova_compute=1, lik_init=1, prefilter=0, sub_draws=0, nodisplay, nograph, nodiagnostic);
```
