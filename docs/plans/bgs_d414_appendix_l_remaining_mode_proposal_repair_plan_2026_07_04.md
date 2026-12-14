# BGS D414 Appendix L Remaining Mode/Proposal Repair Plan

Date: 2026-07-04 HKT

## Objective

Continue after D413. D413 materially improved the Appendix L candidate
(`lprob -11192.52 -> -11005.59`) and removed the small-step nonfinite proposal
problem, but it still failed proposal readiness because the best scaled cloud
remained strongly uphill:

```text
best_scale = 0.1
finite_rate = 1.0
improving_rate = 0.47619047619047616
best_gain = 28.396699818120396
top offender = theta plus
```

D414 runs a second bounded, narrower mode/proposal repair pass from the D413
candidate using only D413 scaled-cloud offenders. It then retests diagonal
curvature and scaled proposal clouds. It cannot run sampler work unless the
proposal gate passes.

## Evidence Contract

Question: Can the D413 repaired Appendix L candidate be made locally
proposal-ready by continuing finite, bounded coordinate repairs along the
remaining D413 small-cloud uphill directions?

Baseline/comparator:

- D413 repaired candidate and D413 scaled proposal cloud.
- D412 proposal steps.

Primary criterion:

```text
candidate finite = true
diag_finite_rate >= 0.95
best_scaled_cloud_finite_rate >= 0.95
best_scaled_cloud_improving_rate < 0.25
best_scaled_cloud_best_gain < 1.0
```

Veto diagnostics:

- D413 artifacts missing;
- source YAML/data/model edits;
- unbounded optimizer, MCMC, posterior sampler, shock extraction, or
  counterfactual is invoked;
- coordinate repair is called a posterior mode;
- scaled proposal is called exact covariance;
- final BGS, Table L.8, Figure L.16--L.17, exact author-code, or paper-error
  claims are made.

Explanatory diagnostics: D413 small-cloud offender table, repair trace, post
candidate, post curvature table, post scaled clouds, route matrix, and stop
audit.

Nonclaims: D414 cannot establish posterior convergence, posterior mode,
posterior covariance, Appendix L replication, exact author code, paper error,
or final BGS committee submission.

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| D413 best-scale offenders | D413 cloud | focuses on finite remaining nonstationarity | may chase coordinate ascent | trace plus post-cloud veto | reviewed |
| two-pass bounded repair cap | D413 progress | enough to test whether frontier is still moving | could under-repair | nominate next bounded pass only if progress remains | diagnostic |
| sampler blocked until cloud pass | D412/D413 | avoids sampling around nonstationary center | may delay sampling | cloud pass criteria explicit | reviewed |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: starts from D413 repaired candidate, not D411 or older candidates. |
| proxy promotion | PASS: proposal cloud can nominate sampler smoke only. |
| missing stop conditions | PASS: deterministic bounded repair only; no sampler/optimizer. |
| hidden assumptions | PASS: coordinate repair and scale choice are explicit diagnostics. |
| artifact relevance | PASS: directly targets the D413 reason sampler work remains blocked. |

Audit verdict:

```text
D414_PLAN_AUDIT_PASS_REMAINING_MODE_PROPOSAL_REPAIR
```

## Work Order

1. Verify D413 candidate, D413 cloud, and D412 proposal artifacts.
2. Reload D413 candidate through D404 setup/evaluation path.
3. Select finite uphill rows from the D413 smallest-scale cloud, ordered by
   gain.
4. Run bounded coordinate repair with an acceptance cap.
5. Recompute diagonal curvature.
6. Retest scaled proposal clouds.
7. Write candidate/proposal artifacts, route matrix, stop audit, phase result,
   senior-PI readout, and node card.
8. If pass/weak-pass, patch D415 bounded sampler smoke. If still improving but
   blocked, nominate the next bounded source-backed mode/proposal repair. If no
   improvement remains, write a proposal blocker certificate.

## Allowed

- Package-local scripts and artifacts.
- Bounded deterministic posterior-kernel evaluations.
- Candidate JSON/NPZ under the D414 package.
- Next-subplan patch if D414 names a safe frontier.

## Forbidden

- Source YAML/data/model edits.
- Unbounded optimizer, pydsge `pmdm`, `cmaes`, MCMC, posterior sampling,
  counterfactuals, shock extraction, branch deletion, or destructive cleanup.
- Claims of certified posterior mode, posterior covariance, Appendix L table,
  Appendix L figure, exact author code, paper error, or final BGS completion.
