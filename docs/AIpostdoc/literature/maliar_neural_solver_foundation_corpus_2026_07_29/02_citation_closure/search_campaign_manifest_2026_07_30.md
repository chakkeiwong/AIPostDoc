# Maliar Survey Search Campaign Manifest

Date: 2026-07-30

Status: `PREFLIGHT_PASSED_PUBLIC_METADATA_SEARCH_READY`

Contract:
`../../literature_survey_contract_2026_07_30.json`

ResearchAssistant commit:
`9c0008f5c41b860cc958a23652aee54168248154`

ResearchAssistant runtime: version `0.1.0`, Python `3.11.15`.

## Evidence Contract

Question: identify the literature needed to explain, assess, and propose
improvements to the Maliar--Maliar--Winant method.

Comparator: the published paper, its complete bibliography, and already
captured technical sources. Metadata rank and provider agreement nominate
records only.

Pass criterion: each campaign returns a durable provider bundle, and every
retrieved record is subsequently assigned a source-grounded disposition.

Vetoes: provider response misclassified as empty, identity conflict silently
resolved, title or abstract used as technical support, cap omitted, or a
blocked full text treated as irrelevant.

Explanatory diagnostics: provider-local citation rank, venue, abstract match,
concept match, and record count.

The search does not establish completeness, correctness, centrality, or method
superiority.

## Provider Surface And Budget

Command: ResearchAssistant `survey seed-papers`.

Providers: bounded credential-free OpenAlex, Crossref, and Semantic Scholar
HTTPS routes implemented by the repaired ResearchAssistant campaign.

Google Scholar is unsupported as an automated public API. arXiv is used later
for exact source/version retrieval where an identifier is found.

Each campaign may select at most 50 metadata candidates. Provider caps and
rate limits must remain visible in provider observations. Output directories
are fresh and historical campaign bundles remain unchanged.

## Campaign A: Core Method And Foundations

Topic:

```text
deep learning residual methods for solving dynamic economic models
```

Required facets:

- Euler equation residual neural solver
- Bellman equation residual deep learning
- stochastic simulation projection dynamic economic models
- All-in-One expectation Monte Carlo
- high-dimensional heterogeneous-agent model reduction

Aliases:

- Maliar Maliar Winant
- deep learning dynamic economic models
- neural dynamic programming economics
- parameterized expectations

Exclusions:

- empirical forecasting only
- image or speech applications
- generic reinforcement learning without an economic model solution target

## Campaign B: Direct Competitors And Successors

Topic:

```text
neural network solvers for DSGE and dynamic equilibrium models
```

Required facets:

- Deep Equilibrium Nets
- neural DSGE solution
- economic equilibrium residual minimization
- parameter-conditioned policy functions
- heterogeneous-agent neural solver

Aliases:

- deep equilibrium network economics
- neural dynamic economic model solver
- neural policy approximation DSGE
- sequential deep neural DSGE solution

Exclusions:

- macroeconomic forecasting only
- reduced-form time-series neural networks
- variational Bayesian parameter estimation without a model-solution component

## Campaign C: Improvement Mechanisms

Topic:

```text
improving neural residual solvers for stochastic dynamic economic models
```

Required facets:

- nested expectation variance reduction with independent samples
- adaptive or simulation-refreshed state sampling
- occasionally binding constraints and complementarity
- derivative or Sobolev training for policy sensitivities
- multi-equation loss balancing
- neural model reduction for high-dimensional state spaces

Aliases:

- adaptive collocation dynamic programming
- physics-informed residual sampling
- stochastic compositional optimization
- complementarity neural networks economics
- derivative-informed neural approximation

Exclusions:

- generic optimizer papers without a residual-solver link
- PDE methods without a dynamic economic or expectation-residual connection
- supervised surrogate fitting without equilibrium conditions

## Campaign D: Evaluation And Downstream Boundaries

Topic:

```text
accuracy validation and estimation with neural solutions of dynamic economic models
```

Required facets:

- numerical error bounds dynamic economic models
- independent Euler residual or policy accuracy
- parameter-conditioned solution maps
- neural likelihood for nonlinear structural models
- differentiable particle filtering
- pseudo-marginal Hamiltonian Monte Carlo

Aliases:

- solution error dynamic stochastic models
- neural estimation heterogeneous-agent models
- differentiable state-space inference
- exact approximate likelihood HMC

Exclusions:

- generic HMC without a learned dynamic-model component
- generic filtering without relevance to learned structural models
- posterior sampling papers with no solver-validity implication

## Post-Search Disposition Rule

All candidates enter
`exhaustive_source_disposition_ledger_2026_07_30.md`. Duplicate identities are
fused but each provider observation remains preserved. A record cannot be
marked irrelevant merely because it ranks low or lacks open access. Potentially
relevant inaccessible sources are `BLOCKED_UNAVAILABLE`.

## Execution Note: Oversized Route Packet

The first Campaign A attempt combined the topic, five facets, and four aliases.
All live requests completed, but ResearchAssistant terminated with
`seed_provider_budget_exceeded: aggregate provider record budget is exceeded`.
The provider collector allows up to 20 records per response and a 420-record
aggregate, while the CLI accepts a route set capable of exceeding that limit.
It raises after collection rather than returning a capped bundle, so the
attempt produced no usable provider artifact.

This is a ResearchAssistant campaign-boundary defect, not evidence about the
literature or provider availability. The campaign is being split into fresh
packets with at most six query routes each, so their maximum requested record
count remains below the aggregate cap. The failed output root is preserved and
must not be interpreted as an empty result.
