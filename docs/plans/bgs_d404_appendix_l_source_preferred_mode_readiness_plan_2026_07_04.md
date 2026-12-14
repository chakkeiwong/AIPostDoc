# BGS D404 Appendix L Source-Preferred Mode/Readiness Plan

Date: 2026-07-04 HKT

## Objective

Continue from D403. D403 passed bounded robustness for the D402 source-preferred
Appendix L candidate `d401_v2_forward_rp_qp`. D404 runs a bounded
mode/readiness construction diagnostic around the candidate's prior-mean vector.

The objective is not to estimate the model. The objective is to decide whether
the selected candidate has enough local posterior-kernel regularity to justify a
later reviewed mode or sampler plan, or whether the next work must be local
mode-candidate repair.

## Evidence Contract

Question: Is the source-preferred Appendix L candidate locally regular enough
around the prior-mean vector to nominate a bounded mode-construction frontier?

Baseline/comparator:

- Source-preferred candidate: D403 `d403_selected_d401_v2_forward_rp_qp.yaml`.
- D403 robustness tables for finite replay and perturbations.
- Baseline no-borrower and D402 timing witness are explanatory only.

Primary criterion: finite posterior-kernel components at the prior-mean vector
and finite one-sided local perturbations for all estimated parameters, with
special reporting for Appendix L parameters `ppremium` and `chi`.

Veto diagnostics:

- selected D403 YAML cannot be loaded;
- pydsge setup/data/observation covariance fails;
- prior vector is incomplete;
- base lprior/llike/lprob is nonfinite;
- all local perturbations fail for any Appendix L-specific estimated parameter;
- D404 result is described as posterior convergence, MCMC readiness, Table L.8
  replication, Figure L.16--L.17 replication, exact author code, paper error,
  or final BGS completion.

Explanatory diagnostics: full local perturbation table for all estimated
parameters, Appendix L parameter slice, best local direction, and list of any
failing dimensions.

Nonclaims: D404 cannot establish posterior convergence, exact Appendix L author
implementation, Table L.8 replication, Figure L.16--L.17 replication, paper
error, or final BGS committee submission.

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| Prior-mean vector as center | pydsge/D309 local-mode protocol | bounded and reproducible pre-mode center | may be far from posterior mode | record best local direction and nonclaim | baseline |
| Full one-sided perturbation scan | D309/D403 pattern | exposes local finite geometry before optimizer | not a mode search | finite-side rates only nominate next frontier | reviewed |
| No optimizer/MCMC | current authorization boundary | D404 is readiness construction only | may stop before mode improves | next D405 can propose bounded optimizer if justified | reviewed |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: starts from D403 selected YAML and robustness evidence. |
| proxy promotion | PASS: finite perturbation scan only nominates a next frontier. |
| hidden assumptions | PASS: prior mean is labeled baseline, not a mode. |
| artifact irrelevance | PASS: local posterior-kernel geometry directly decides pre-sampler readiness. |
| stale context | PASS: D402 source selection and D403 robustness are inherited. |

Audit verdict:

```text
D404_PLAN_AUDIT_PASS_APPENDIX_L_MODE_READINESS_CONSTRUCTION
```

## Work Order

1. Copy/read the D403 selected YAML and data.
2. Load pydsge with compatibility shims and build the prior-mean vector.
3. Evaluate base lprior, llike, and lprob.
4. Run bounded one-sided local perturbations for all estimated parameters.
5. Write full perturbation table, Appendix L slice, phase result, and next
   frontier.
6. Apply the no phase-final stop audit; continue if a safe D405 frontier is
   named and no true blocker exists.

## Allowed

- Package-local copies/scripts.
- Bounded pydsge setup and local posterior-kernel component diagnostics.
- No optimizer, posterior, MCMC, counterfactual, or source model edits.

## Forbidden

- Source YAML/data/model edits.
- Branch deletion or destructive cleanup.
- Unbounded posterior/MCMC/optimizer.
- Exact Appendix L, Table L.8, Figure L.16--L.17, paper-error, or final BGS
  truth claims.
