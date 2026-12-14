# Source--LaTeX--Code Alignment Matrix

Status: `FOUNDATION_ROLE_ALIGNMENT_COMPLETE_EXECUTABLE_PREPARATION_PENDING`

This matrix is an evidence map. `aligned` means the source object and local
structural path have the same apparent role after inspection; it is not a
semantic proof. `not_checked` means the relevant target or independent
diagnostic has not yet been evaluated.

| Source object | Source anchor | Local artifact | Alignment | Evidence and limitation |
| --- | --- | --- | --- | --- |
| Markov dynamic model and stationary decision rule | Definition 2.1--2.2, (1)--(4) | `ConditionedNeuralSolver` interface and model-specific `_residuals_tf` | analogous | Same state/control/residual decomposition; local parameter conditioning is extra |
| Lifetime reward objective | Definition 2.3--2.4, (5)--(8) | No current SmallNK primary training path identified | not_checked | Current target is primarily Euler residual based |
| Euler residual expected condition | Definition 2.5--2.6, (9)--(10) | `ConditionedNeuralNKSolver._residuals_tf`, `_base_solver.py:646` | aligned at residual-interface level | Semantic equation mapping remains model-specific and non-certifying |
| AiO two-draw product | (11)--(12), Definition 2.7 | `_nk.py:386-424`; generic `_base_solver.py:1354-1361` | aligned structurally | MathDevMCP returns `scope_limited_match`; independence and full target still require review |
| Weighted equation sum | Definition 2.6, (10) | Fixed weights or learned `log_var`, `_base_solver.py:1357-1364` | local extension | Learned balancing changes the optimization path and needs ablation evidence |
| Fischer--Burmeister complementarity | (24)--(25), Section 4 | Archived notebook cell 11; local risky-debt note; not current SmallNK residual | source-supported, target-specific | Must not be conflated with current NK equations |
| Random state sampling | Section 3.2 and Algorithm 1 | `_build_probe_grid`, state sampling in model solvers | analogous | Local LHS/Sobol choices and domain rules are implementation hypotheses |
| ADAM/stochastic-gradient update | Algorithm 1, (19) | `_nk.py` training step; `_base_solver.py` train methods | aligned | Local XLA, clipping, schedules, and regularizers are extra |
| Fresh-sample accuracy assessment | Algorithm 1 Step 3 | held-out AiO evaluation in `_base_solver.py:1373-1485` | analogous | Held-out AiO is still a proxy until downstream checks pass |
| Parameter-conditioned family | Not in canonical 2021 target as a downstream HMC component | `_setup_posterior`, `_sample_theta`, `_policy_output` | local extension | Posterior-derived sampling and covariance whitening require target-specific leakage audit |
| Perturbation warm start | N/A in canonical paper | `pretrain`, `_perturbation_output_tf_structural` | local extension | Value-space pretraining is explicitly not coefficient-native |
| Sobolev/gradient penalties | N/A in canonical paper | `train_sobolev`, `_grad_penalties` | local extension | Penalty targets derivatives of residuals/policy; equality to HMC gradient quality is not established |
| Coefficient extraction for filter/HMC | N/A in canonical paper | `solve_regression`, `_build_model_solution` | downstream bridge | Must be validated against independent derivatives and likelihood/filter behavior |
| Consumption-saving shock identity | Section 4 shock definitions and equations (20)--(23) | Notebook Cells 21 and 24 | wrong at AiO call site | Permanent and transitory innovation arguments are reversed at the call site; correct and regression-test before reproduction |
| Official Galí/Dynare NK family | Galí (2015), Chapter 3; official Dynare `gali_2015.mod` at commit `03c0610f...` | Local `SmallNKCanonical` and `SmallNKModel` | related reduction, not exact implementation | Local natural-rate, natural-output, shock, and Taylor-rule objects differ; use only as local downstream benchmark |
| DEQN analytical accuracy reference | DEQN working paper analytical example; author code at commit `6b34fad6...` | No local adapter | source/code available, not executed | Analytical saving rule makes this the direct policy-accuracy control after Maliar reproduction |

## Current Gate

The source and code evidence supports a role-separated benchmark ladder. The
Maliar consumption-saving example controls method fidelity, the DEQN
analytical example controls direct neural policy accuracy, and local SmallNK
tests downstream relevance only after both earlier stages. No stable
source-faithful executable foundation exists yet, so material training and
candidate promotion remain closed. The next numerical preparation must correct
the notebook shock-order defect and construct an independent high-precision
residual evaluator before training.
