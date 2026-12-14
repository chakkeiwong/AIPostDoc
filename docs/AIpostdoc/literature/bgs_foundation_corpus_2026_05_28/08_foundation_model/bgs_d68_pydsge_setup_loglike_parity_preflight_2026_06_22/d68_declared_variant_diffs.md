# D68 Declared Package-Local Variant Diffs

Source YAML/data are not edited. D68 variants start from the L68-A corrected net-worth row and then impose D63/D64 restricted estimation surfaces.

## D63

```diff
--- docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources/bgs_rnk_exo.yaml
+++ docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d68_pydsge_setup_loglike_parity_preflight_2026_06_22/local_inputs/bgs_rnk_exo_l68a_d63_restricted.yaml
@@ -65,7 +65,7 @@
     # l.o.m. net worth
     ~ n*N_Y = theta/gamma*(RK*KB_Y*rk +(RK-R)*KB_Y*(q(-1) + kb(-1)) + RB*QB*BB_Y*rb + (RB-R)*QB*BB_Y*(qb(-1) + bb(-1)) + (R-RCBL)/Y*cbl(-1) - R*D_Y*rd(-1)+ n(-1)*R*N_Y) + nn*N_N
     # net worth of new bankers
-    ~ nn*N_N = omega/gamma*(KB_Y*(q(-1)+k(-1)) + QB*BB_Y*(qb(-1)+b(-1)))
+    ~ nn*N_N = omega/gamma*(KB_Y*(q(-1)+kb(-1)) + QB*BB_Y*(qb(-1)+bb(-1)))
     
     ## fiscal equations
     # government budget constraint
@@ -232,7 +232,7 @@
     B_Y     : 3.152 # public debt-to-GDP ratio: 1998Q1-2007Q4
 
     ## Some means later to be estimated
-    LEV : 2.00 # average leverage 1998Q1 - 2007Q4
+    LEV : 2 # average leverage 1998Q1 - 2007Q4
     mean_spread : 0.5739 # GZspread average: 1998Q1-2007Q4 
     mean_term_spread : 0.1975 # 10y-2y Treasury spread: average: 1998Q1-2007Q4
     trend : 0.4123 # represents the trend dY from 1998Q1 to 2007Q4
@@ -322,7 +322,6 @@
     i_w     : [beta,0.5,0.15]
     alpha   : [normal,0.3,0.05]
     zeta_p  : [beta,0.5,0.10]
-    zeta_w  : [beta,0.5,0.1]
     Phi_p   : [normal,1.25,0.125]
     psi     : [beta,0.5,0.15]
 
@@ -333,11 +332,7 @@
     rho     : [beta,0.75,0.10]
 
     rho_r   : [beta,0.5,0.20]
-    rho_g   : [beta,0.5,0.20]
-    rho_i   : [beta,0.5,0.20]
-    rho_z   : [beta,0.5,0.20]
     rho_p   : [beta,0.5,0.20]
-    rho_w   : [beta,0.5,0.20]
     rho_u   : [beta,0.5,0.20]
     rho_lk  : [beta,0.5,0.20]
 
@@ -348,7 +343,6 @@
     rootk2  : [beta, 0.5, 0.2 ]
     mu_p    : [beta,0.5,0.2]
     mu_w    : [beta,0.5,0.2]
-    rho_gz  : [normal,0.5,0.25]
 
     ## specifying inv_gamma in terms of (mean, std)
     sig_g    : [inv_gamma,0.1,.25]
@@ -364,13 +358,8 @@
     sig_qe_k : [inv_gamma,0.1,.25]
 
     kap_tau : [gamma,0.3,0.1]
-    pac     : [gamma,2.0,4.0]
     LEV     : [normal,3.0,1.]
-    theta   : [beta,0.95,0.05]
-    lamb_cbl: [gamma,3.0,3.0]
-
-    mean_term_spread : [gamma,0.5,0.1]
-    mean_spread      : [normal,0.5,0.1]
+
     trend            : [normal,0.44,0.05] # Kulish et al. (2017)
     mean_Pi          : [gamma,0.625,0.1]
     mean_l           : [normal,0.0,2.0]
```

## D64

```diff
--- docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources/bgs_rnk_exo.yaml
+++ docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d68_pydsge_setup_loglike_parity_preflight_2026_06_22/local_inputs/bgs_rnk_exo_l68a_d64_restricted.yaml
@@ -65,7 +65,7 @@
     # l.o.m. net worth
     ~ n*N_Y = theta/gamma*(RK*KB_Y*rk +(RK-R)*KB_Y*(q(-1) + kb(-1)) + RB*QB*BB_Y*rb + (RB-R)*QB*BB_Y*(qb(-1) + bb(-1)) + (R-RCBL)/Y*cbl(-1) - R*D_Y*rd(-1)+ n(-1)*R*N_Y) + nn*N_N
     # net worth of new bankers
-    ~ nn*N_N = omega/gamma*(KB_Y*(q(-1)+k(-1)) + QB*BB_Y*(qb(-1)+b(-1)))
+    ~ nn*N_N = omega/gamma*(KB_Y*(q(-1)+kb(-1)) + QB*BB_Y*(qb(-1)+bb(-1)))
     
     ## fiscal equations
     # government budget constraint
@@ -224,7 +224,7 @@
     G_Y     : 0.18
     epsilon : 10
     kap_tau : 0.1 # feedback coefficient on debt in tax rule (Leeper(2017)- M_Regime)
-    theta   : 0.95
+    theta   : 0.823
     mat     : 0.975 # decay rate of consols (gov. bond, set to match 5 years average duration)
     r_c     : 0.04 # coupon on consols (gov.bonds)
     lamb_cbl  : 2
@@ -232,7 +232,7 @@
     B_Y     : 3.152 # public debt-to-GDP ratio: 1998Q1-2007Q4
 
     ## Some means later to be estimated
-    LEV : 2.00 # average leverage 1998Q1 - 2007Q4
+    LEV : 1.29851571654015 # average leverage 1998Q1 - 2007Q4
     mean_spread : 0.5739 # GZspread average: 1998Q1-2007Q4 
     mean_term_spread : 0.1975 # 10y-2y Treasury spread: average: 1998Q1-2007Q4
     trend : 0.4123 # represents the trend dY from 1998Q1 to 2007Q4
@@ -241,7 +241,7 @@
 
     ## Parameters to be estimated
     lamda   : 0.0
-    pac     : 1  # hhs portfolio adjustment costs (calibration by GK=1)
+    pac     : 0.572  # hhs portfolio adjustment costs (calibration by GK=1)
     L       : 0.33
     tpr_beta: 0.25
     alpha   : 0.1901
@@ -256,7 +256,7 @@
     i_p     : 0.4
     psi     : 0.8
     phi_pi  : 1.7
-    phi_y   : 0.125
+    phi_y   : 0.0178809893911514
     phi_dy  : 0.125
     phi_sprd  : 0.
     phi_qeb : 0.
@@ -322,22 +322,16 @@
     i_w     : [beta,0.5,0.15]
     alpha   : [normal,0.3,0.05]
     zeta_p  : [beta,0.5,0.10]
-    zeta_w  : [beta,0.5,0.1]
     Phi_p   : [normal,1.25,0.125]
     psi     : [beta,0.5,0.15]
 
     phi_pi  : [normal,1.5,0.25]
-    phi_y   : [normal,0.125,0.05]
     phi_dy  : [normal,0.125,0.05]
     phi_sprd: [normal,0.125,0.05]
     rho     : [beta,0.75,0.10]
 
     rho_r   : [beta,0.5,0.20]
-    rho_g   : [beta,0.5,0.20]
-    rho_i   : [beta,0.5,0.20]
-    rho_z   : [beta,0.5,0.20]
     rho_p   : [beta,0.5,0.20]
-    rho_w   : [beta,0.5,0.20]
     rho_u   : [beta,0.5,0.20]
     rho_lk  : [beta,0.5,0.20]
 
@@ -348,7 +342,6 @@
     rootk2  : [beta, 0.5, 0.2 ]
     mu_p    : [beta,0.5,0.2]
     mu_w    : [beta,0.5,0.2]
-    rho_gz  : [normal,0.5,0.25]
 
     ## specifying inv_gamma in terms of (mean, std)
     sig_g    : [inv_gamma,0.1,.25]
@@ -365,12 +358,8 @@
 
     kap_tau : [gamma,0.3,0.1]
     pac     : [gamma,2.0,4.0]
-    LEV     : [normal,3.0,1.]
     theta   : [beta,0.95,0.05]
-    lamb_cbl: [gamma,3.0,3.0]
-
-    mean_term_spread : [gamma,0.5,0.1]
-    mean_spread      : [normal,0.5,0.1]
+
     trend            : [normal,0.44,0.05] # Kulish et al. (2017)
     mean_Pi          : [gamma,0.625,0.1]
     mean_l           : [normal,0.0,2.0]
```
