# BGS D401 Appendix L Finite-Mechanics Preflight Plan

Date: 2026-07-04 HKT

## Objective

Continue from D400. D400 nominated two package-local Appendix L mechanics
candidates that pass bounded pydsge setup:

```text
d400_v2_forward_rp_qp
d400_v5_forward_bbp
```

D401 checks whether those setup-passing variants are mechanically usable enough
for the next evidence stage: data loading, observation covariance construction,
finite log-likelihood or filter diagnostic at prior means, and bounded
simulation/solution metadata. This is not posterior estimation.

## Evidence Contract

Question: Do the D400 setup-passing Appendix L candidates produce finite,
bounded mechanics diagnostics on the BGS data under the same pydsge runtime?

Baseline/comparator: D400 baseline setup pass, D400 passing variants
`d400_v2_forward_rp_qp` and `d400_v5_forward_bbp`.

Primary criterion: at least one candidate must pass setup replay, data load,
observation covariance creation, and a finite bounded likelihood/filter
diagnostic. If no candidate passes, D401 must identify the first failing
mechanics layer.

Veto diagnostics:

- baseline setup fails;
- candidate setup no longer passes;
- observation covariance is non-finite or non-PD;
- finite likelihood/filter diagnostic throws or returns non-finite values;
- any result is promoted to posterior convergence, Table L/Figure L.21
  replication, exact Appendix L, or final BGS evidence.

Explanatory diagnostics: candidate status table, finite/loglike table,
traceback tails, and next-node recommendation.

Nonclaims: D401 cannot establish posterior convergence, author-code
equivalence, Table L/Figure L.21 replication, paper error, or final committee
submission.

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| Prior-mean mechanics only | D400 setup stage | smallest next gate after determinacy | prior mean may not be a good mode | nonclaim and next-node mode search only if finite | reviewed |
| Same pydsge shims as D400 | D395-D400 | keeps runtime comparable | shim could mask package issue | baseline replay in same run | reviewed |
| Observation covariance from existing harness | D396-D400 | consistent with prior BGS diagnostics | covariance regularization may hide measurement issue | record finite/PD status | reviewed |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D400 passing variants are the only candidates. |
| proxy promotion | PASS: finite mechanics is not posterior evidence. |
| hidden assumptions | PASS: prior-mean and covariance defaults are recorded. |
| unbounded run | PASS: no optimizer, MCMC, or long sampler. |
| artifact irrelevance | PASS: diagnostics directly answer whether setup pass is usable. |

Audit verdict:

```text
D401_PLAN_AUDIT_PASS_APPENDIX_L_FINITE_MECHANICS
```

## Work Order

1. Copy D400 baseline and passing candidates into D401 local inputs.
2. Replay setup for baseline and candidates.
3. Load BGS data with the established ELB adjustment.
4. Build observation covariance and check finite/PD.
5. Run the smallest available bounded likelihood/filter diagnostic at prior
   means.
6. Write D401 result and next-node recommendation.

## Allowed

- Package-local YAML/data copies and scripts.
- Bounded pydsge setup/filter/loglike diagnostics.
- No posterior/MCMC/optimizer/counterfactuals.

## Forbidden

- Source YAML/data/model edits.
- Parameter search, optimizer, posterior, MCMC, counterfactuals, or unbounded
  runtime.
- Exact Appendix L, published-result replication, paper-error, or final BGS
  truth claims.
