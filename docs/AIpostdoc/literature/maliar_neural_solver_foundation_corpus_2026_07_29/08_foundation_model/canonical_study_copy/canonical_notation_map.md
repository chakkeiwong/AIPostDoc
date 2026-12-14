# Canonical Notation Map

| Symbol | Meaning in Maliar et al. | Source anchor | Local counterpart/status |
| --- | --- | --- | --- |
| (m_t) | Exogenous state | Definition 2.1, (1) | `states` contains model-specific state coordinates; exact mapping is model dependent |
| (s_t) | Endogenous state | Definition 2.1, (2) | `states` in `_residuals_tf`; aligned at interface level |
| (x_t) | Choice/control | Definition 2.1, (3) | NN policy outputs in `_policy_output`; structural row maps may change the output object |
| (\epsilon_t) | Innovation/shock | Definition 2.1, (1) | `eps1`, `eps2`; independent-draw requirement is explicit in code structure but not yet certified statistically |
| (\varphi(\cdot;\theta)) | Parametric decision rule | Definition 2.2 | Parameter-conditioned NN; local `theta_norm`/`psi` representation extends the input |
| (V) | Value function | Definition 2.3/2.8 | Not generally learned by the SmallNK residual path; value-space objects also appear in local pretraining/diagnostic paths |
| (f_j) | Euler residual integrand | Definition 2.5, (9) | `R1`, `R2` columns in `_residuals_tf`; source-to-code semantic mapping remains model-specific |
| (v_j) | Equation weights | Definition 2.6 | Fixed weights or learned `log_var` in generic `train`; learned balancing is a local extension |
| (\Xi(\theta)) | Theoretical expectation objective | Definitions 2.6--2.10 | `L_per_eq` and `aio` in generic training; finite minibatch diagnostic only |
| AiO | Composite expectation construction | (8), (11), (12) | `reduce_mean(R1 * R2, axis=0)`; scope-limited structural alignment |
| FB | Fischer--Burmeister complementarity map | (25), Section 4.4 | Present in archived notebook and local extension note; not part of current SmallNK two-equation residual |
| (\theta) | Network coefficients in paper | Algorithm 1 | Structural model parameters and NN trainables are separate in `dsge_hmc`; do not conflate them |
| (\psi) | None in canonical paper | N/A | Local covariance-whitened parameter coordinate; extension requiring target-specific validation |
| (g_x,G_{xx},g_{ss}) | None in canonical paper | N/A | Local coefficient extraction outputs for the filter/HMC bridge; downstream target, not original paper target |

