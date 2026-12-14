# BayesFilter Read-Only Inventory

The files below were inspected in place and were not modified. Hashes bind the
retained evidence to the inspected state.

| Artifact | Role | SHA-256 |
|---|---|---|
| `/home/chakwong/python/BayesFilter/.localsource/filterflow/BAYESFILTER_FLOAT64_REFERENCE.md` | declares patched, float64, non-pristine FilterFlow reference | `f6a707f775f286b7b8e515c3b5a50239562ffd052d8016576d0b588e67e669c8` |
| `/home/chakwong/python/BayesFilter/experiments/dpf_implementation/filters/bootstrap_pf.py` | clean-room NumPy bootstrap PF | `137a5ab5f08b7d06cf4bc72f99f43fd20909c3fc6c749286ebf46cdb07424ccb` |
| `/home/chakwong/python/BayesFilter/experiments/dpf_implementation/filters/dpf_ot.py` | finite-Sinkhorn NumPy DPF | `4615e56e01932bf08705481493cc991c0b54d989dc0be1997967a5658b26d37b` |
| `/home/chakwong/python/BayesFilter/experiments/dpf_implementation/fixtures/lgssm.py` | BayesFilter LGSSM fixture | `0384c2013fa5e0620ab69c072938fdedffe54d06435c4b0d9ea00a7fd41f0872` |
| `/home/chakwong/python/BayesFilter/experiments/dpf_implementation/tf_tfp/runners/run_filterflow_full_comparison_tf.py` | patched FilterFlow comparison orchestrator | `0f47e44d949fd4ff2ae3cd70820d104c19c9b5f4cbe90c56361625c888820b04` |
| `/home/chakwong/python/BayesFilter/experiments/dpf_implementation/reports/outputs/dpf_filterflow_full_comparison_2026-05-31.json` | consolidated comparison result | `57e2e539794243d9500df072fce4f08b24a29f4e2ecb8d41542baa921e6d225c` |
| `/home/chakwong/python/BayesFilter/experiments/dpf_implementation/reports/dpf-filterflow-full-comparison-2026-05-31.md` | human-readable comparison result | `69bf60e7b838e25dc212ac6511a2f3e899fd7b37621e1d4e53e4354fa4c2a891` |

Durable copies of the two structured results and the human-readable full
comparison are under `evidence/`. Their three-file manifest is
`evidence/SHA256SUMS`, SHA-256
`d9b30e659bd961825225a271f9d9e2446ccaaa47d8941e2b4a20f9066e6e6500`.

BayesFilter's local FilterFlow directory has no independent Git metadata; its
`git -C` identity resolves through the parent repository. A comparison against
that tree is therefore a comparison against a local patch set, not upstream
author code.

## Compared objects

The BayesFilter NumPy DPF uses `numpy.random.default_rng`, systematic PF
resampling, finite fixed-target Sinkhorn iterations, and float64 arrays. The
matched TF/TFP runner additionally mirrors the patched FilterFlow annealed
transport schedule. Neither route is automatically the paper's exact object.
The retained report records exact Kalman alignment, PF and annealed-transport
compatibility within the patched reference's Monte Carlo bands, and a severe
unreconciled smoothness-gradient magnitude discrepancy.

The audit subsequently found that both the patched external FilterFlow
`sinkhorn.py` and BayesFilter's `_filterflow_style_potentials` use the same
incorrect all-member continuation rule (`reduce_all(continue_mask)`). The
external file is byte-identical to pristine upstream. The retained DPF
compatibility is therefore shared-defect equivalence and cannot validate the
intended independently converged batched transport.
