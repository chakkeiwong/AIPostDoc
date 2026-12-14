# Maliar AiO Estimator-Equivalence Diagnostic Result

Status: `PASSED_TARGET_EQUIVALENCE_DIAGNOSTIC`

## Decision

| Decision | Primary criterion | Veto status | Main uncertainty | Next action | Non-claim |
| --- | --- | --- | --- | --- | --- |
| Accept the local two-draw product as a viable estimator of the scoped fixed-network squared expected residual. | all 16 state-equation and aggregate-objective comparisons pass a family-wise 1% Monte Carlo screen, and the analytic fixture passes | clear | This verifies one fixed random network and SmallNK residual surface, not trained-solver or cross-model equivalence. | Write the WP4 fixed-parameter baseline experiment contract; keep training closed until that contract passes review. | No training quality, solver correctness, HMC validity, method ranking, or default readiness is established. |

## Aggregate Results

| Equation | AiO mean | Nested mean | Difference | MCSE | |z| | Pass | Same-draw mean |
| --- | ---: | ---: | ---: | ---: | ---: | --- | ---: |
| IS | 3.861787e-04 | 3.844575e-04 | 1.721194e-06 | 4.826477e-06 | 0.357 | yes | 2.541044e-03 |
| NKPC | 3.844304e-06 | 3.822949e-06 | 2.135512e-08 | 1.407006e-07 | 0.152 | yes | 8.595027e-05 |

## Aggregate Objective

The aggregate is the unweighted mean across tested states and residual equations.

| AiO mean | Nested mean | Difference | MCSE | |z| | Pass | Same-draw mean |
| ---: | ---: | ---: | ---: | ---: | --- | ---: |
| 1.950115e-04 | 1.941402e-04 | 8.712747e-07 | 2.464100e-06 | 0.354 | yes | 1.313497e-03 |

## Analytic Fixture

Linear-Gaussian estimator and same-draw-control checks: `passed`.

## Inference Status

| Evidence class | Status |
| --- | --- |
| Hard veto screen | clear |
| Statistically supported ranking | None; this is a target-equivalence diagnostic |
| Descriptive-only differences | Same-draw and variance differences are descriptive |
| Default readiness | Not evaluated |
| Next evidence needed | Write the WP4 fixed-parameter baseline experiment contract; keep training closed until that contract passes review. |

## Boundary

The diagnostic compares two Monte Carlo estimators on one fixed, untrained SmallNK neural residual surface. It does not validate neural optimization, economic solution accuracy, parameter derivatives, filtering, HMC, other models, Fischer--Burmeister terms, learned residual weights, or Sobolev penalties.

## Run Manifest

- Command: `LD_PRELOAD=/home/chakwong/miniconda3/envs/tfgpu/lib/liblapacke.so CUDA_VISIBLE_DEVICES=-1 MPLCONFIGDIR=/tmp/maliar-mpl /home/chakwong/miniconda3/envs/tfgpu/bin/python scripts/run_maliar_aio_estimator_equivalence.py`
- Python: `3.11.15`
- TensorFlow: `2.20.0-dev0+selfbuilt`
- CPU/GPU: `CPU-only; CUDA_VISIBLE_DEVICES=-1 set before TensorFlow import`
- Seed: `20260729`
- States: `8`
- Blocks: `96`
- Draws per block: `512`
- Wall time: `8.338` seconds
