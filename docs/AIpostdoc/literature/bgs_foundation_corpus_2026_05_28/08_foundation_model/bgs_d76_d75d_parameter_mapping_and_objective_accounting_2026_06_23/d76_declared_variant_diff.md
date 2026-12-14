# D76 Declared Package-Local Variant Diff

D76 starts from the source YAML, applies the L68-A row correction, and removes exactly the D75-D fixed/deferred rows from the prior.

```diff
--- docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources/bgs_rnk_exo.yaml
+++ docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d76_d75d_parameter_mapping_and_objective_accounting_2026_06_23/local_inputs/bgs_rnk_exo_l68a_d75d_restricted.yaml
@@ -65,7 +65,7 @@
     # l.o.m. net worth
     ~ n*N_Y = theta/gamma*(RK*KB_Y*rk +(RK-R)*KB_Y*(q(-1) + kb(-1)) + RB*QB*BB_Y*rb + (RB-R)*QB*BB_Y*(qb(-1) + bb(-1)) + (R-RCBL)/Y*cbl(-1) - R*D_Y*rd(-1)+ n(-1)*R*N_Y) + nn*N_N
     # net worth of new bankers
-    ~ nn*N_N = omega/gamma*(KB_Y*(q(-1)+k(-1)) + QB*BB_Y*(qb(-1)+b(-1)))
+    ~ nn*N_N = omega/gamma*(KB_Y*(q(-1)+kb(-1)) + QB*BB_Y*(qb(-1)+bb(-1)))
     
     ## fiscal equations
     # government budget constraint
@@ -227,7 +227,7 @@
     theta   : 0.95
     mat     : 0.975 # decay rate of consols (gov. bond, set to match 5 years average duration)
     r_c     : 0.04 # coupon on consols (gov.bonds)
-    lamb_cbl  : 2
+    lamb_cbl  : 0.149
     elb_level : .05
     B_Y     : 3.152 # public debt-to-GDP ratio: 1998Q1-2007Q4
 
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
@@ -367,10 +361,7 @@
     pac     : [gamma,2.0,4.0]
     LEV     : [normal,3.0,1.]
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
