# Corenflos et al. (2021) Technical Reading Notes

Source anchors refer to `04_text_extracts/corenflos21a_layout.txt` and
`04_text_extracts/corenflos21a_supplement_layout.txt`.

## Target and algorithms

The paper defines a standard particle filter in Algorithm 1 (main text lines
73-100). It uses a proposal `q_phi`, importance weights, a normalized
likelihood increment, and multinomial resampling. The ordinary PF likelihood
estimate is unbiased on the likelihood scale, while the log estimate is used
in the PF-ELBO discussion (main text lines 103-122, 179-197).

The ensemble transform uses an optimal transport coupling between equally
weighted proposal particles and weighted filtering particles (main text lines
240-275). The entropy-regularized cost is Equation (9), the dual potentials are
Equation (11), and the transport matrix is Equation (12) (lines 298-313).
Algorithm 2 uses damped Sinkhorn potential updates. Algorithm 3 constructs the
differentiable ensemble transform (DET) by applying the transport matrix to
the particles (lines 317-345). The stated cost is `O(N^2)` for the DET, not the
`O(N^3 log N)` linear-program route for unregularized OT.

The DPF replaces Algorithm 1 resampling with DET, samples through a
reparameterization route, and fixes the random seed when discussing a
differentiable map of parameters (main text lines 347-362). DET only preserves
Equation (2) for affine test functions, so it is not an unbiased general
resampling operation. The paper explicitly warns that the DPF likelihood is
biased and that its expected log likelihood is not guaranteed to be a true
ELBO (main text lines 445-455).

The paper says its public repository contains both PyTorch and TensorFlow code
and code for the experiments (main lines 465-468). The inspected release tag has
TensorFlow code; untagged public branches contain VRNN code and a historical
pinned environment. No inspected public branch contains the advertised PyTorch
or robot implementation, and the VRNN data files are absent. Thus the public
source supports the LGSSM/transport audit but not a full-paper execution claim.

## Theory and assumptions

Proposition 4.1 states the asymptotic bias of gradients that ignore resampling
terms. The supplement derives the result through the ELBO gradient decomposition
(supplement lines 3-118). The source distinguishes filtering from smoothing
distributions; their equality is a special condition, not a generic identity.

Proposition 4.2 bounds the DET approximation for bounded 1-Lipschitz test
functions and includes empirical Wasserstein errors and an entropy term
`2 epsilon log N` (main text lines 381-426; supplement Appendix C). The bound
therefore does not certify equality of likelihoods or gradients at finite `N`
and finite epsilon.

Proposition 4.3 gives consistency under Assumptions B.1-B.4 (main text lines
428-467; supplement lines 192-208 and Appendix D). The assumptions include a
compact state space, Wasserstein mixing, bounded importance weights, and a
unique globally Lipschitz optimal transport map. The paper itself notes the
dimension dependence, possible growth in sequence length, and that choosing
`epsilon_N = o(1/log N)` is part of the asymptotic bound. These conditions are
not shown by a finite Section 5.1 table.

The flagship Section 5.1 Gaussian model also does not satisfy the stated
assumptions literally: its state space is unbounded `R^2`, contradicting B.1,
and the Gaussian observation likelihood approaches zero, contradicting B.3's
strict lower bound. Proposition 4.3 is therefore not a direct theorem for that
experiment. This is a theory-to-experiment scope gap, not evidence that the
finite experiment must fail.

## Section 5.1 target

The paper's displayed model is a two-dimensional LGSSM with diagonal transition
`diag(theta_1, theta_2)`, transition covariance `0.5 I_2`, and observation
covariance `0.1 I_2` (main lines 471-480; supplement Equation (42), lines
648-655). It simulates `T=150` observations at true theta `(0.5, 0.5)` and
evaluates theta values `(0.25,0.25)`, `(0.5,0.5)`, and `(0.75,0.75)`.

Table 1 uses `N=25` and 100 Monte Carlo realizations for the PF and DPF at
epsilon `0.25`, `0.5`, and `0.75` (main lines 482-515). Its scalar is the
per-time log-likelihood error relative to the exact Kalman likelihood. The
printed table is a stochastic summary, not a deterministic fixture. The
supplement's Figure 1 uses the same model with `N=25`; its estimator-training
experiment uses 50 datasets, 100 gradient steps, DPF `N=25`, PF `N=500`, and
reports Table 4 RMSE values (supplement lines 655-687).

The paper uses words such as "outperforms" and "significantly outperforms" for
several empirical results, but the inspected tables report means/standard
deviations or RMSEs without a predeclared uncertainty comparison supporting a
method ranking. These results can show large descriptive differences in the
reported experiments; they do not by themselves provide a statistically
supported universal ranking. The paper also states that epsilon was not
fine-tuned (main lines 656-659), so no optimal-epsilon claim is supported.
Likewise, Table 1's claim that PF/DPF differences are negligible is descriptive:
no equivalence margin, paired uncertainty interval, or test of the difference
is provided.

## What the source does not establish

- A finite epsilon DPF estimate is exactly unbiased.
- A finite particle table proves the asymptotic propositions.
- Printed Table 1 values identify the author runtime or random streams.
- The covariance discrepancy between the prose and code is resolved.
- A finite gradient is a correct gradient; its target and derivative path must
  be independently checked.
