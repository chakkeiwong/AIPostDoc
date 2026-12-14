# BGS D384 Ridge-Aware Bounded Posterior Protocol Plan

Date: 2026-07-03 HKT

## Objective

Turn the D383 preposterior nonidentification certificate into an executable
ridge-aware bounded posterior protocol. D384 must define the ridge coordinate,
pre-sampler gates, veto diagnostics, and nonclaims required before any later
posterior runtime can be scientifically meaningful.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can we specify a bounded posterior protocol that explicitly monitors the theta/sig_i/sig_r ridge, rather than running ordinary MCMC into an unresolved identification direction? |
| baseline | D383 nonidentification certificate; D296 parity; D299 two-dimensional winners; D301 holdout transfer; D302 actual-data ridge alignment. |
| primary criterion | A protocol is usable only if it names a ridge coordinate, pre-sampler pass/fail gates, runtime veto diagnostics, and exact nonclaims. |
| veto diagnostics | Missing ridge coordinate; no profile-conditional diagnostics; ordinary MCMC proposed as sufficient; posterior convergence claimed without ridge diagnostics; clean known-DGP recovery claim despite D298-D302. |
| explanatory diagnostics | Synthetic ridge basis, actual-data alignment, edge/boundary rate, prior-vs-likelihood decomposition, holdout transfer. |
| not concluded | No publication-grade posterior convergence, no final surface authority, no exact OBC/effect-size validation, no full BGS completion. |
| artifacts | D384 package under `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d384_ridge_aware_bounded_posterior_protocol_2026_07_03/`. |

## Skeptical Plan Audit

| risk | response |
| --- | --- |
| ordinary sampler drift | PASS: D384 is protocol design and bounded evidence aggregation only; no MCMC. |
| proxy promotion | PASS: D296 parity and D301 holdout transfer are prerequisites, not posterior validation. |
| missing final-state relevance | PASS: protocol gates directly address the posterior/synthetic blocker left open in the committee report. |
| too vague to execute | PASS: D384 must produce gate matrices and a concrete protocol document. |
| false completion | PASS: D384 may enable a future bounded runtime but cannot close the overall BGS goal. |

Verdict:

```text
D384_PLAN_AUDIT_PASS_RIDGE_AWARE_PROTOCOL_DESIGN
```

## Work Order

1. Create D384 package directory.
2. Compute synthetic ridge basis from D299 two-dimensional winners.
3. Compare D301 holdout direction and D302 actual-data winners to the basis.
4. Write pre-sampler gate matrix and runtime veto contract.
5. Write ridge-aware bounded posterior protocol and phase result.

## Closure

Allowed D384 closure:

```text
D384_RIDGE_AWARE_BOUNDED_POSTERIOR_PROTOCOL_READY_WITH_NONCLAIMS
```

Forbidden closure:

```text
POSTERIOR_CONVERGENCE_CLAIM
```
