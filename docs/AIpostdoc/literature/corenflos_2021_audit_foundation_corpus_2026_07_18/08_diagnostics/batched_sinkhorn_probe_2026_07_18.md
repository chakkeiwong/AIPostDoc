# Batched Sinkhorn Invariance Probe

Decision: `confirmed_batch_membership_changes_transport_output`

## Evidence contract

Question: does pristine FilterFlow return the same member-wise transport when
identical inputs are evaluated in one batch and one member at a time?

Baseline: eight independent single-member calls. Candidate: one eight-member
call. The pass criterion is numerical equality up to float32 roundoff. Marginal
residuals are veto diagnostics. No claim about paper Table 1, method quality,
or gradient correctness follows from this probe.

## Manifest

| Field | Value |
|---|---|
| Source | pristine `v0.9.0-beta`, commit `5d8300ba247c4c17e1a301a22560c24fd0670bfe` |
| DynareMCP commit | `8501da0fa1e233101f547ceffeade82705e2c7dd` |
| Python | 3.11.15 |
| TensorFlow | 2.19.1 |
| CPU/GPU | `CUDA_VISIBLE_DEVICES=-1`; CPU-only intent; TensorFlow emitted CUDA plugin messages and a failed `cuInit`, with no usable GPU |
| Random seed | 20260718 |
| Shape | batch 8, particles 25, dimension 2 |
| Sinkhorn | epsilon 0.25, scaling 0.9, threshold `1e-3`, max iterations 100 |
| Wall time | about 6.5 seconds including imports |
| Command | `CUDA_VISIBLE_DEVICES=-1 PYTHONDONTWRITEBYTECODE=1 MPLCONFIGDIR=/tmp/mpl-corenflos-audit PYTHONPATH=/tmp/filterflow_author_5d8300ba python3 08_diagnostics/probe_filterflow_batched_sinkhorn.py` (with the corpus path prepended) |
| Structured result | `08_diagnostics/batched_sinkhorn_probe_2026_07_18.json` |

## Result

Per-member maximum absolute transport differences were:

`[0.0130181, 0.0584527, 0.00240722, 0.0124701, 0.0355257, 7.45e-08, 0.0171427, 0.00556523]`.

The maximum was `0.0584527`, far beyond float32 roundoff. Worst row-marginal
residual was `0.115802` in the batched call and `0.0133457` in individual
calls. Column residuals were below `1.2e-6` in both routes.

## Interpretation

The transport result depends materially on unrelated batch members. This is
consistent with `sinkhorn_loop` stopping on `reduce_all(continue_)`: once one
member no longer needs continuation, all members exit. The probe confirms the
implementation defect without establishing the exact effect on paper Table 1.
The next valid repair test is heterogeneous-batch equality after changing the
loop to any-member continuation with per-member masking.
