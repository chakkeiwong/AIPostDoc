# D52 Declared Package-Local Variant Diffs

Source YAML is not edited. Activated variants are non-benchmark diagnostics.

## L68-A benchmark

```diff
--- /home/chakwong/python/DynareMCP/docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d48_policy_qe_cbl_validation_after_d47_2026_06_19/local_inputs/bgs_rnk_exo_l68b_benchmark_copy.yaml
+++ /home/chakwong/python/DynareMCP/docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d48_policy_qe_cbl_validation_after_d47_2026_06_19/local_inputs/bgs_rnk_exo_l68a_benchmark_variant.yaml
@@ -65,7 +65,7 @@
     # l.o.m. net worth
     ~ n*N_Y = theta/gamma*(RK*KB_Y*rk +(RK-R)*KB_Y*(q(-1) + kb(-1)) + RB*QB*BB_Y*rb + (RB-R)*QB*BB_Y*(qb(-1) + bb(-1)) + (R-RCBL)/Y*cbl(-1) - R*D_Y*rd(-1)+ n(-1)*R*N_Y) + nn*N_N
     # net worth of new bankers
-    ~ nn*N_N = omega/gamma*(KB_Y*(q(-1)+k(-1)) + QB*BB_Y*(qb(-1)+b(-1)))
+    ~ nn*N_N = omega/gamma*(KB_Y*(q(-1)+kb(-1)) + QB*BB_Y*(qb(-1)+bb(-1)))
     
     ## fiscal equations
     # government budget constraint
```

## L68-B activated

```diff
--- /home/chakwong/python/DynareMCP/docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d48_policy_qe_cbl_validation_after_d47_2026_06_19/local_inputs/bgs_rnk_exo_l68b_benchmark_copy.yaml
+++ /home/chakwong/python/DynareMCP/docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d48_policy_qe_cbl_validation_after_d47_2026_06_19/local_inputs/bgs_rnk_exo_l68b_activated_phi05.yaml
@@ -259,8 +259,8 @@
     phi_y   : 0.125
     phi_dy  : 0.125
     phi_sprd  : 0.
-    phi_qeb : 0.
-    phi_qek : 0.
+    phi_qeb : 0.5
+    phi_qek : 0.5
 
     rho     : 0.8
     rho_z   : 0.7
```

## L68-A activated

```diff
--- /home/chakwong/python/DynareMCP/docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d48_policy_qe_cbl_validation_after_d47_2026_06_19/local_inputs/bgs_rnk_exo_l68b_benchmark_copy.yaml
+++ /home/chakwong/python/DynareMCP/docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d48_policy_qe_cbl_validation_after_d47_2026_06_19/local_inputs/bgs_rnk_exo_l68a_activated_phi05.yaml
@@ -65,7 +65,7 @@
     # l.o.m. net worth
     ~ n*N_Y = theta/gamma*(RK*KB_Y*rk +(RK-R)*KB_Y*(q(-1) + kb(-1)) + RB*QB*BB_Y*rb + (RB-R)*QB*BB_Y*(qb(-1) + bb(-1)) + (R-RCBL)/Y*cbl(-1) - R*D_Y*rd(-1)+ n(-1)*R*N_Y) + nn*N_N
     # net worth of new bankers
-    ~ nn*N_N = omega/gamma*(KB_Y*(q(-1)+k(-1)) + QB*BB_Y*(qb(-1)+b(-1)))
+    ~ nn*N_N = omega/gamma*(KB_Y*(q(-1)+kb(-1)) + QB*BB_Y*(qb(-1)+bb(-1)))
     
     ## fiscal equations
     # government budget constraint
@@ -259,8 +259,8 @@
     phi_y   : 0.125
     phi_dy  : 0.125
     phi_sprd  : 0.
-    phi_qeb : 0.
-    phi_qek : 0.
+    phi_qeb : 0.5
+    phi_qek : 0.5
 
     rho     : 0.8
     rho_z   : 0.7
```

D52 primary runtime uses benchmark lanes only; activated variants are excluded from the sampler rung.
