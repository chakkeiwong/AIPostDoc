# Kase, Melosi, Rottner (2022): Technical Reading Note

Date: 2026-07-30

## Source And Access

Source: `02_citation_closure/source_attempts/queued_20260730/kase_econstor.pdf`,
DOI `10.21033/wp-2022-26`, Federal Reserve Bank of Chicago Working Paper
WP 2022-26. The 56-page PDF was retrieved from the EconStor record exposed by
OpenAlex. PDF SHA-256:
`6f0b3614e0048c6167bed0690eace0294a19d2f45f62bc202c04fced0198ec17`.

The technical reading below uses the model, method, proofs of concept,
estimation, residual-error appendix, and algorithm appendices. It is a source
note, not a claim that the method is correct or transferable to the local
`dsge_hmc` implementation.

## Research Object

The paper asks how to solve and estimate fully nonlinear HANK models with
aggregate and idiosyncratic risk, borrowing limits, and a zero lower bound.
Its target is a policy-function solution and a fast parameter-to-likelihood
map over a bounded parameter region. The method is therefore both a neural
solver and a downstream estimation accelerator.

The model is represented as a transition equation (1), policy functions (2),
and equilibrium residual system (3). Parameters to estimate are split from
calibrated parameters in (4). Estimated parameters are added as pseudo-state
inputs. Equations (12)-(14) use separate individual and aggregate networks,
mapping states and pseudo-states to controls.

## Solver Mechanism

1. Draw states from a stochastic solution domain and parameter values from a
   bounded parameter box (15).
2. Evaluate expectations with Monte Carlo draws and antithetic variates.
3. Train individual and aggregate policy networks on weighted squared Euler,
   transition, market-clearing, Phillips-curve, and constraint residuals.
4. Simulate each batch for `T_sim` periods and use the simulated endpoints to
   refresh the training domain.
5. Validate the mean simulated residual over the parameter space. Appendix B
   fits a second neural network to the residual map and uses a cutoff to reject
   high-residual parameter regions.

For the nonlinear HANK application, the authors report 205 state variables,
12 pseudo-state parameters, 206 residual equations, 200,000 training
iterations, batch size 100, and 100 expectation draws. These are paper
settings, not reviewed defaults for another model.

The Fischer-Burmeister residual in Appendix C encodes complementary slackness
for the borrowing constraint. This is a useful constrained-training pattern,
but the local constraint and variable convention must be derived before reuse.

## Downstream Estimation Mechanism

The measurement equation is (16), and the particle filter produces the
likelihood in (17). The paper then defines an unknown particle-filter map in
(18) and trains a separate likelihood network in (19) on thousands of
parameter/particle-filter pairs. The likelihood network is split into training
and testing samples and is used for fast random-walk Metropolis-Hastings
estimation.

The paper's reported HANK exercise uses 15,000 particle-filter likelihoods,
75/25 training/validation, 10,000 likelihood-network iterations, and one
million post-burn-in RWMH draws. The small nonlinear RANK/ZLB exercise compares
the neural route against a conventional global solution plus particle filter.
The reported comparison is a useful validation design because it checks
posterior recovery against a conventional route, but the paper's claim remains
conditional on the simulated data-generating process and its finite diagnostics.

## What This Supports For Maliar And `dsge_hmc`

| Candidate idea | Source support | Local interpretation |
| --- | --- | --- |
| Parameter-conditioned policy network | Explicit in equations (4), (12)-(15) | Candidate for amortized solution maps; requires target-specific capacity and held-out-parameter checks |
| Simulation-refresh training domain | Explicit in Section 2.2 and Appendix C | Candidate for reducing state-distribution mismatch; requires redrawn-state and tail diagnostics |
| Antithetic Monte Carlo expectations | Explicit in Section 2.2 | Candidate integration-variance arm; must preserve the conditional expectation target |
| Residual-error map and cutoff | Explicit in Appendix B | Candidate validity screen; cannot silently redefine posterior support or equate high residual with model nonexistence |
| Likelihood neural network | Explicit in Section 2.3 and Appendix D | Downstream approximation, not the exact particle-filter likelihood; requires posterior-fidelity and held-out likelihood checks |
| Fischer-Burmeister constraint residual | Explicit in Appendix C | Candidate constrained/regime-switching formulation; requires local derivation and boundary diagnostics |

## Target And Claim Boundaries

The policy network is trained on equilibrium residuals, while the likelihood
network approximates a particle-filter output. These are different computed
objects. A low policy residual does not establish an accurate likelihood or
posterior; a low likelihood-network validation loss does not establish exact
filter equivalence. The learned residual cutoff may discard a region because
of true nonexistence, a numerical/training failure, or an insufficiently
weighted residual. Those explanations must be separated in any local test.

The paper's analytic NK proof of concept and simulated RANK comparison are
engineering and target-validity evidence, not evidence of superiority over
Maliar et al. (2021), nor evidence for HMC validity. No result here selects a
default or authorizes changes to `dsge_hmc`.

## Required Local Follow-Up

Before using this paper to select an improvement family, the project needs:

- a source-aligned mapping from Maliar's AiO residual to the local target;
- a held-out parameter/state grid and fresh simulation residual evaluation;
- direct likelihood evaluation versus any likelihood network on the same
  parameter points;
- posterior or HMC diagnostics using the exact downstream computation; and
- a decision table separating solver validity, likelihood approximation, and
  inference validity.

## Verdict

`Kase et al. (2022)` is a technically inspected downstream comparator and a
source-grounded candidate for parameter conditioning, simulation-refresh
sampling, residual screening, and likelihood amortization. It is not a direct
AiO replacement, and no improvement family is promoted from this note alone.
