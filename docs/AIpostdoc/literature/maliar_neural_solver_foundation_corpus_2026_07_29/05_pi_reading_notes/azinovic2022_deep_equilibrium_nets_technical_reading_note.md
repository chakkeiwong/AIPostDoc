# Azinovic, Gaegauf, Scheidegger (2022): Deep Equilibrium Nets

Date: 2026-07-30

## Source And Access

Canonical identity: *Deep Equilibrium Nets*, International Economic Review,
63(4), 1471-1525, DOI `10.1111/iere.12575`. The publisher PDF returned HTTP
403 in the bounded pass. A public author-linked repository,
`https://github.com/sischei/DeepEquilibriumNets`, contains a 2019 working-paper
PDF, README, analytic example, benchmark scripts, continuum-of-agents scripts,
and trained weights. The working-paper PDF is stored at
`02_citation_closure/source_attempts/queued_20260730/deep_equilibrium_nets_working_paper.pdf`
with SHA-256
`dcc0fd48ec8dfe47fe7f1dd84103cfedca06bb39a494bcacaa5d43e31adc84cb`.
The local text extract has SHA-256
`5c1aa8082c7360fe53e6fc32b5d7c9be7d834f057f50bd9608b9d5cc396def6f`.

The repository is author-linked through the README author list and source
links, but the working-paper/code snapshot is not asserted to be byte-identical
to the published journal artifact.

## Solver Object

The method directly approximates all recursive equilibrium functions with one
densely connected neural network. The network is trained unsupervised: the
loss is constructed from the model's equilibrium conditions evaluated at
simulated states, not from precomputed solution labels.

For the benchmark overlapping-generations model, equations (25)-(30) define
Euler and KKT conditions after replacing the true equilibrium functions by the
network. Equations (31)-(38) construct a mean squared residual loss, with
relative Euler errors and KKT slackness penalties. Non-negativity constraints
are appended to the loss unless the output activation enforces them.

The training loop alternates:

1. simulate an episode from an economically feasible state using the current
   network;
2. split the simulated states into mini-batches;
3. take stochastic-gradient updates on the equilibrium residual loss; and
4. start the next episode from the prior endpoint.

This focuses training on the approximated ergodic set. The paper also allows
direct state sampling when a desired domain is known. Algorithm 1 records the
episode, epoch, mini-batch, tolerance, and iteration controls.

The benchmark architecture uses 312 inputs, two 1,000-unit ReLU hidden layers,
and softplus outputs for savings and KKT multipliers. These settings were chosen
by numerical experimentation, not by a general theorem. The paper reports
relative Euler and KKT errors on fresh long simulations as the main accuracy
diagnostics.

## Relation To Maliar et al. (2021)

DEQN and Maliar et al. both train neural functions directly on equilibrium
residuals with simulation-based state coverage. DEQN's distinctive elements
are a single network for all equilibrium functions, explicit KKT penalties and
constraint-aware output activations, and episode refresh from the learned
ergodic path. Maliar's AiO formulation and stochastic expectation construction
remain a different target and implementation route.

The comparison therefore supports candidate mechanisms, not a ranking:

| Mechanism | DEQN evidence | Local implication |
| --- | --- | --- |
| Simulation-refresh state coverage | Equations (31)-(38), Section 4.2.3, Algorithm 1 | Candidate distribution-mismatch repair; requires held-out/redrawn states |
| Explicit KKT residuals | Equations (26)-(28), (33), (35), (38) | Candidate constraint/regime repair; requires exact local complementarity target |
| Constraint-preserving output activations | Softplus outputs in benchmark architecture | Candidate positivity enforcement; can bias near-boundary gradients and needs boundary checks |
| Relative Euler error | Equations (36)-(38) | Candidate scale-stable diagnostic; not sufficient for downstream likelihood/HMC |
| One network for all equilibrium functions | Equation (24) and benchmark code | Capacity/conditioning hypothesis, not a universally superior architecture |

## Evidence And Claim Boundaries

The working-paper experiments report descriptive residual and economic-response
accuracy. The code README exposes trained weights and runnable examples, but the
repository requires legacy TensorFlow 1/2 environments and was not executed in
this pass. No claim is made that its weights reproduce the journal tables, that
DEQN is superior to Maliar's AiO method, or that either solver is valid inside
HMC without a separate likelihood/filter target audit.

DEQN changes the residual parameterization and constraint treatment; it does
not supply a differentiable unbiased likelihood estimator. Its solver role is
therefore upstream of the Corenflos/PM-HMC target boundary.

## Verdict

DEQN is a technically inspected direct neural-solver comparator for the Maliar
survey. It supports two improvement hypotheses worth target-specific testing:
simulation-refresh state coverage and explicit constraint/KKT handling. It
does not by itself select an improvement family, establish downstream HMC
validity, or authorize `dsge_hmc` edits.
