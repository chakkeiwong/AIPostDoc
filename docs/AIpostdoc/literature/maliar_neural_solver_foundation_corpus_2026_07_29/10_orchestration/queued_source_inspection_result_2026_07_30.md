# Maliar Queue Source-Inspection Result

Date: 2026-07-30
Status: `PARTIAL_WITH_TECHNICAL_DIRECT_COMPARATOR_AND_HMC_TARGET_BOUND`

## Outcome

The bounded exact-source pass converted two nominations into technically
inspected sources. Kase, Melosi, and Rottner (2022) is a neural solver and
downstream estimation method. Azinovic, Gaegauf, and Scheidegger's DEQN is a
direct neural-solver comparator with a public author-linked code repository.
Frenzel remains a newer direct solver nomination but lacks accessible technical
text in this pass. Shiono is unresolved and Scheidegger's 2026 script is a
survey/tutorial nomination.

The downstream inference gate is now source-grounded by the existing Corenflos
et al. (2021) technical/code audit and a new technical reading of Alenlov,
Doucet, and Lindsten (2019). Corenflos supplies a differentiable filtering
candidate but documents finite-epsilon bias and implementation gaps. PM-HMC
requires a nonnegative unbiased likelihood estimator and differentiable
auxiliary parameterization for target-preserving inference.

## Evidence Contract

| Item | Result |
| --- | --- |
| Question | Which queued papers are actual neural solvers, downstream estimation methods, surveys, or unresolved metadata rows? |
| Comparator | Maliar, Maliar, and Winant (2021), technically read primary source |
| Pass criterion | Exact identity plus technical full-text inspection of method, objective, equations, diagnostics, and DSGE role |
| Veto | Metadata-only classification promoted to technical relevance; HTTP failure treated as paper absence; likelihood approximation called exact |
| Explanatory only | API concepts, citations, search hits, reported runtimes, and abstract language |
| Non-conclusion | No method ranking, improvement-family selection, default change, `dsge_hmc` edit, or posterior/HMC claim |

## Classification

| Paper | Classification | Evidence status |
| --- | --- | --- |
| Kase, Melosi, Rottner (2022) | neural policy solver plus parameter-conditioned solution map, residual-screen surrogate, particle-filter likelihood surrogate, and RWMH estimation | technical full text inspected |
| Azinovic, Gaegauf, Scheidegger (2022 journal; 2019 working-paper/code snapshot) | direct unsupervised neural equilibrium solver with simulation-refresh training, explicit Euler/KKT residuals, and constraint-aware outputs | working-paper technical text and author-linked repository inspected; journal PDF blocked |
| Frenzel, Ferrari Minesso (2026 metadata; earlier campaign reported 2024) | direct neural DSGE solver nomination | metadata/abstract only; SSRN HTTP 403 |
| Shiono (2021) | likely variational-Bayesian estimation architecture | identity/title only; SSRN HTTP 403 |
| Scheidegger (2026) | survey/tutorial | metadata/abstract only; SSRN HTTP 403 |

## Scientific Verdict

Kase supplies source support for four improvement hypotheses: parameter
conditioning, simulation-refreshed state coverage, residual-based validity
screening, and downstream likelihood amortization. The latter two alter or
screen the downstream computation and therefore require stronger gates than a
training-loss comparison. A learned likelihood is different from the exact
particle-filter likelihood; a learned residual cutoff can confuse model
inadmissibility with solver failure and can alter posterior support.

DEQN independently supports simulation-refresh coverage, relative Euler-error
diagnostics, explicit Euler/KKT residuals, and constraint-aware output
activations. These overlap with Kase on state coverage and constraints but do
not supply a likelihood or HMC construction. Corenflos supplies a
differentiable-filter hypothesis whose finite-entropy likelihood is biased and
whose audited public code has material batch, recurrent-state, and gradient
gaps. PM-HMC supplies the target boundary: exact marginal inference requires a
nonnegative unbiased likelihood estimator and a differentiable auxiliary
parameterization. Consequently, a deterministic learned likelihood defines an
approximate posterior unless a separate target-preservation argument is proved.

## Decision Table

| Decision | Primary criterion status | Veto diagnostic status | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| Retain Kase as downstream comparator | passed | no source veto | local target/code mapping absent | map candidate mechanisms into a future evidence plan | method superiority |
| Select a direct solver comparator | passed for DEQN with version boundary | no source veto for working-paper/code snapshot; journal-version identity remains bounded | journal changes and local target mapping unknown | use DEQN as source-grounded comparator and retain Frenzel as newer nomination | method ranking or superiority |
| Begin `dsge_hmc` implementation | failed closed | implementation authority absent; exact target contract not yet met | downstream HMC target is source-grounded but no local estimator satisfies it | seek authority for `docs/plans/maliar_target_specific_comparison_plan_2026_07_30.md` before implementation | implementation authorization |

## Post-Run Red Team

The strongest alternative explanation is that Kase's simulated posterior
recovery reflects its controlled data-generating process and finite parameter
box rather than robust downstream validity. A result that would overturn the
current classification is technical text showing that the likelihood network
is not used as the posterior likelihood, or that parameter conditioning does
not solve the equilibrium residual system described here. The weakest evidence
is the role assigned to Shiono because only identity and title were available.

No commit, merge, push, package install, GPU run, training, filtering, HMC,
posterior experiment, publication action, or `dsge_hmc` edit was performed.
