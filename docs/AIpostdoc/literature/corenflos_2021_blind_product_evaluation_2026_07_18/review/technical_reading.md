# Technical Reading

## Target and method

Corenflos et al. define a state-space model with latent Markov state and
observation likelihood in Eq. (1), then replace multinomial resampling in a
particle filter by a differentiable ensemble transform based on
entropy-regularized optimal transport. Algorithm 1 (paper text extract,
lines 73-100) orders resampling before proposal propagation at the next time
step. Section 2.2 (lines 240-276) defines the weighted and uniform empirical
measures and the barycentric transport. Algorithm 3 (lines 317-340) computes a
transport matrix with Sinkhorn potentials and returns uniformly weighted
transported particles.

The retained TensorFlow implementation follows the same high-level state
transition: `SMC.update` computes the resampling criterion, applies the
resampler, then calls `propose_and_weight` (`filterflow/smc.py:49-64`). The
regularized transform computes a transport matrix from particles and log
weights (`filterflow/resampling/differentiable/biased.py:59-81`) and applies a
barycentric matrix multiplication (`filterflow/resampling/differentiable/biased.py:11-29`).

## Mathematical scope

The paper explicitly distinguishes standard PF likelihood unbiasedness from
DPF. DET preserves the resampling identity only for affine test functions
(paper text extract lines 347-369), and the authors state that DPF gives a
biased likelihood so the finite-epsilon expected log estimate is not
guaranteed to be a valid ELBO (lines 445-455). The supplement's Proposition 4.1
derivation (supplement lines 25-118) also shows that ignoring resampling terms
converges to a filtering-score expression rather than Fisher's smoothing-score
identity except in special cases.

Quantitative convergence is narrower than the package API: the paper says the
consistency result is analyzed for the bootstrap proposal `q=f` (paper lines
430-443), under Assumptions B.1-B.4 (supplement lines 192-208). The code exposes
general proposal, transition, and observation modules, but that API breadth is
not evidence that Proposition 4.2/4.3 applies to every proposal or model.

## Implementation audit

The Sinkhorn code has explicit fixed-point iterations and an epsilon schedule
(`regularized_transport/sinkhorn.py:50-122`). Its batched stop condition uses
`tf.reduce_all(continue_)` (`:64-66`), which ends the whole batch loop when any
batch member is converged; active members can therefore exit before their own
threshold is met. This is a source-level defect, not a runtime observation.

The state container advertises additional recurrent variables
(`filterflow/base.py:109-119`). However `apply_transport_matrix` computes the
additional transported value from `state.particles` rather than the additional
variable and never passes `additional_variables` to `attr.evolve`
(`resampling/differentiable/biased.py:21-29`). The public VRNN branch marks
`rnn_state` as an additional state variable (`filterflow/models/vrnn.py:15-20`)
and the training flag defaults `additional_variables_are_state=True`
(`scripts/train_vrnn.py:709-717`), so the recurrent state is not actually
transported by the DET path.

The custom gradient clips the incoming adjoint `d_transport` to [-1,1] before
calling `tf.gradients` (`regularized_transport/plan.py:77-83`). This changes the
vector-Jacobian product for losses whose upstream adjoint exceeds that range;
it is not the derivative of the forward transport map for those losses. The
training script additionally clips optimizer gradients to [-500,500]
(`scripts/train_vrnn.py:551-565`), which is a training heuristic and not a
paper theorem or an unbiased-gradient guarantee.

The covariance-corrected path is separately implemented through a Riccati
solver (`corrected.py:26-77`, `ricatti/solver.py:345-375`) and has unit tests for
covariance matching and local autodiff (`tests/resampling/differentiable/ricatti/test_solver.py:98-125`).
Those tests do not cover the recurrent-state path, batched early stopping, or
the end-to-end VRNN experiment.

## Experiments and evidence limits

The paper reports linear-Gaussian, proposal-learning, VRNN, and robot
localization experiments. The supplement gives reported settings such as
`N=32`, epsilon `0.5`, ESS threshold `N/2`, and test evaluation with `N=500`
(supplement lines 689-721). The retained public-branch record says the VRNN
code expects `data/piano_data/jsb.pkl`, that this data file is absent from the
retained branch, and that imports are not fully represented in requirements
(`public_branch_access_record.md:18-24`). No result files, checkpoints, datasets,
or exact experiment manifests are retained in the supplied corpus.

The reported tables and claims are therefore source-supported as claims made by
the paper, not independently reproduced results. The review treats RMSE, ESS,
ELBO, and MSE differences as descriptive until a paired, controlled rerun with
the required data, dependencies, seeds, and artifacts is completed.

