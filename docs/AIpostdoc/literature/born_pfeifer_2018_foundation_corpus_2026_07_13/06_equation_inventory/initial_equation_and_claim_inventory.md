# Source Equation And Claim Inventory

Date: 2026-07-13

Status: `TABLE2_ROWS_DERIVED_COMPOSITE_DEFINITION_ROWS_DERIVED_RUNTIME_ROWS_OPEN`

| Source equation ID | Source location | Role | Code alignment | Derivation status | Evidence boundary |
| --- | --- | --- | --- | --- | --- |
| `BP-EQ-2.14` | WP51 eq. (2.14), pp. 5-6; Appendix A.1 | EHL Calvo wage-PC slope | `compute_Rotemberg_parameter.m:34`; welfare slope block | reconstructed and identity-tested | first-order mapping only |
| `BP-EQ-2.20` | WP51 eq. (2.20), p. 7; Appendix A.2 | Rotemberg wage-PC slope | mapping code lines 35-36; welfare `phi_w` branches | reconstructed and identity-tested | first-order mapping only |
| `BP-EQ-2.21` | WP51 eq. (2.21), pp. 7-8 | wage-bill share with/without fixed costs | mapping code lines 27-32 | both branches tested | baseline ambiguity logged |
| `BP-EQ-2.22` | WP51 eq. (2.22), p. 8 | slope equality | mapping code lines 34-36 | maximum residual `1.734723475976807e-18` | not nonlinear equivalence |
| `BP-EQ-2.23` | WP51 eq. (2.23), p. 8 | implied EHL Rotemberg cost | mapping code line 35 | all Table 2 EHL cells reproduced | printed precision only |
| `BP-EQ-3.5` | WP51 eq. (3.5), p. 12 | SGU Calvo wage-PC slope | `EHL_dummy=0` branch | insurance-factor ratio tested | indexing terms outside Table 2 suppressed as source does |
| `BP-EQ-3.7` | WP51 eq. (3.7), p. 12 | implied SGU Rotemberg cost | `EHL_dummy=0` branch | all Table 2 SGU cells reproduced | printed precision only |
| `GALI6-EQ-18` | Gali (2015), Ch. 6, printed p. 173 | price PC: `+lambda_p*w_gap` | current linear model lines 152-153 | signed coefficient inspected | textbook linear comparator |
| `GALI6-EQ-20` | Gali (2015), Ch. 6, printed p. 174 | wage PC: `-lambda_w*w_gap` | current linear model lines 154-155 | signed coefficient inspected | textbook linear comparator |
| `GALI6-EQ-36` | Gali (2015), Ch. 6, printed p. 187 | cross-weight composite PC | historical/pre-fix welfare lines 315/327 | cancellation derived and tested | does not alone settle nonlinear welfare target |
| `BP-CORR-EQ-5.6` | corrigendum p. 1 | same-slope composite definition | current welfare lines 325/337 | static mapping exact; Gali residual nonzero | source alignment, not correctness proof |
| `BP-CORR-EQ-5.6-PRIME` | corrigendum p. 1 | cross-weight definition labeled erroneous there | historical/pre-fix welfare lines 315/327 | static mapping exact; Gali residual zero | source disagreement retained |
| `BP-WELFARE-D` | supplement Appendix D | conditional/unconditional welfare comparison | order-2 model and consumption-equivalent helpers | targeted sections read | runtime and initial-condition audit pending |

All stable IDs resolve in the notation and derivation ledgers. This inventory
supports the Table 2 reconstruction and the static definition audit only. It
does not certify a complete foundation chapter, welfare runtime, or Table 4
replication.

