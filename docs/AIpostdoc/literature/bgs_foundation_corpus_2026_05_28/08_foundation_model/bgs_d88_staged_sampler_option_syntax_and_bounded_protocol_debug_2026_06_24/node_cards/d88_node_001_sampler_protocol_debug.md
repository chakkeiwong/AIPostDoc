# D88 Node 001: Staged Sampler Protocol Debug

Verdict: `D88_FINITE_BUT_POSTERIOR_GEOMETRY_REMAINS_BLOCKED`.

Stage A0 tested package-local sampler-option parser support. Stage A
ran runtime only for sampler families that passed syntax on both H2 and
H3. Stage B ran bounded diagnostics only for families that passed Stage
A. This node is diagnostic only.

## Stage A0 Syntax Summary

| family | variant | H2 parse | H3 parse |
| --- | --- | --- | --- |
| rwmh_student | rwmh_student_manual_quoted | True | True |
| rwmh_student | rwmh_student_manual_bare_keys | False | False |
| tarb | tarb_manual_quoted | True | True |
| tarb | tarb_default_opt | True | True |
| rotated_slice | rotated_slice_manual_quoted | True | True |
| rotated_slice | rotated_slice_manual_bare_keys | False | False |
| imh_student | imh_student_manual_quoted | True | True |
| rwmh_normal_4block | rwmh_normal_4block | True | True |

## Stage A Summary

| family | variant | H2 pass | H3 pass |
| --- | --- | --- | --- |
| rwmh_student | rwmh_student_manual_quoted | True | True |
| rwmh_student | rwmh_student_manual_bare_keys | False | False |
| tarb | tarb_manual_quoted | False | False |
| tarb | tarb_default_opt | False | False |
| rotated_slice | rotated_slice_manual_quoted | False | True |
| rotated_slice | rotated_slice_manual_bare_keys | False | False |
| imh_student | imh_student_manual_quoted | True | True |
| rwmh_normal_4block | rwmh_normal_4block | True | True |

## Stage B Summary

| family | candidate | finite | raw Rhat | raw >1.1 | whitened Rhat | whitened >1.1 | pass |
| --- | --- | --- | ---: | ---: | ---: | ---: | --- |
| rwmh_student | H2_total_incentive_zero | True | 2.0026408501632837 | 40 | 1.7177293323883036 | 13 | False |
| rwmh_student | H3_full_bank_dynamics_zero | True | 2.6308202897262416 | 35 | 1.4325271668913302 | 15 | False |
| imh_student | H2_total_incentive_zero | True | 4.492092780628823 | 45 | 2.7508788331649914 | 23 | False |
| imh_student | H3_full_bank_dynamics_zero | True | 4.490372719204579 | 45 | 4.02918946369831 | 16 | False |
| rwmh_normal_4block | H2_total_incentive_zero | True | 2.6306597493989865 | 43 | 1.6480423735408953 | 12 | False |
| rwmh_normal_4block | H3_full_bank_dynamics_zero | True | 1.6938357229915026 | 42 | 1.5253118274740138 | 13 | False |

Nonclaims: no posterior validity, no H2/H3 model choice, no economic
comparison, no shock/counterfactual readiness, no final BGS truth, and no
overall project completion follows from D88 unless the declared gates pass.
