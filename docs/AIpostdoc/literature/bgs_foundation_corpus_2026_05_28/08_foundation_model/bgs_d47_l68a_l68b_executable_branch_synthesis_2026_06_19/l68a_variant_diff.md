# D47 L68-A Package-Local YAML Variant Diff

Source YAML is not edited. The variant replaces exactly the new-bankers net worth row.

```diff
--- /home/chakwong/python/DynareMCP/docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d47_l68a_l68b_executable_branch_synthesis_2026_06_19/local_inputs/bgs_rnk_exo_l68b_official_copy.yaml
+++ /home/chakwong/python/DynareMCP/docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d47_l68a_l68b_executable_branch_synthesis_2026_06_19/local_inputs/bgs_rnk_exo_l68a_variant.yaml
@@ -65,7 +65,7 @@
     # l.o.m. net worth
     ~ n*N_Y = theta/gamma*(RK*KB_Y*rk +(RK-R)*KB_Y*(q(-1) + kb(-1)) + RB*QB*BB_Y*rb + (RB-R)*QB*BB_Y*(qb(-1) + bb(-1)) + (R-RCBL)/Y*cbl(-1) - R*D_Y*rd(-1)+ n(-1)*R*N_Y) + nn*N_N
     # net worth of new bankers
-    ~ nn*N_N = omega/gamma*(KB_Y*(q(-1)+k(-1)) + QB*BB_Y*(qb(-1)+b(-1)))
+    ~ nn*N_N = omega/gamma*(KB_Y*(q(-1)+kb(-1)) + QB*BB_Y*(qb(-1)+bb(-1)))
     
     ## fiscal equations
     # government budget constraint
```
