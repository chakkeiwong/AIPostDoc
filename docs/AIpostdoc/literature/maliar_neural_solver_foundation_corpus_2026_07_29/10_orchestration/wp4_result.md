# WP4 Result: AiO Estimator-Equivalence Gate

Date: 2026-07-29

Status: `PASSED_TARGET_EQUIVALENCE_DIAGNOSTIC`

## Decision Table

| Decision | Primary criterion | Veto status | Main uncertainty | Next justified action | Non-claim |
| --- | --- | --- | --- | --- | --- |
| Accept the local two-draw product as a viable estimator for the scoped fixed-network squared conditional expected residual | All 16 state/equation cells, the unweighted aggregate objective, and the analytic linear-Gaussian fixture passed the family-wise 1% MCSE screen | Clear: all residuals finite; CPU-only TensorFlow reported no visible GPUs; independent streams and sample counts recorded | One untrained Small NK residual surface; estimator plumbing can still share a residual implementation error; LHS row dependence and state design are not solved | Complete bounded backward/forward source closure, then write a fixed-parameter `NeuralNKSolver` baseline contract with explicit assumptions and policy-compliant diagnostics | No training quality, economic solution accuracy, derivative validity, filtering, HMC, method ranking, default readiness, or literature completeness |

## Run Evidence

- JSON: `10_orchestration/aio_estimator_equivalence_result.json`
- Markdown: `10_orchestration/aio_estimator_equivalence_result.md`
- Command: `LD_PRELOAD=/home/chakwong/miniconda3/envs/tfgpu/lib/liblapacke.so CUDA_VISIBLE_DEVICES=-1 MPLCONFIGDIR=/tmp/maliar-mpl /home/chakwong/miniconda3/envs/tfgpu/bin/python scripts/run_maliar_aio_estimator_equivalence.py`
- Seed: `20260729`; states: `8`; blocks: `96`; draws per block: `512`.
- `state_failures=0`; maximum state-cell `|z|=2.8411`, family threshold `3.4370`.
- Aggregate difference: `8.7127e-07`, MCSE `2.4641e-06`, `|z|=0.3536`.
- Same-draw control is reported separately and is materially different, as the
  second-moment identity predicts.
- Analytic fixture: 6/6 checks passed.

## Scientific Interpretation

The claimed target is the product estimator for a squared conditional expected
residual. The quantity computed by the runner is exactly that scoped target on
the tested fixed network, conditional states, and fixed structural parameters.
The nested reference uses independent shock streams and independently forms
two sample means before multiplying. The equality is supported numerically for
this diagnostic, not proved for every local objective term.

MathDevMCP's independent code audit remains `scope_limited_match`: structural
visibility is not semantic proof. In particular, Fischer--Burmeister terms,
learned weights, derivative penalties, antithetic draws, and parameter sampling
remain separate obligations.

## Inference Status

| Evidence class | Status |
| --- | --- |
| Hard veto screen | Passed |
| Statistically supported ranking | None; this is target equivalence, not a comparison |
| Descriptive-only differences | Same-draw second moment and finite-batch variance |
| Default readiness | Not evaluated |
| Next evidence needed | Source closure, fixed-parameter baseline training contract, held-out independent reference, and downstream solution checks |

## Red Team

Strongest alternative explanation: both implementations could share a residual
algebra error. The analytic fixture rules out a generic estimator-plumbing error
but not a model-specific residual error. The next baseline must compare against
an independent perturbation/Dynare reference and fresh nested-MC residual checks.

The `dsge_hmc` source tree was dirty at commit
`66a2bdfa75e4ed563817d4fc9802cd9448b8788e`; this is recorded in the run
manifest and prevents treating the imported implementation as a clean release
baseline.
