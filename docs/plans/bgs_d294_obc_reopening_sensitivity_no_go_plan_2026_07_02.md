# BGS D294 OBC Reopening Sensitivity And No-Go Plan

Date: 2026-07-02

## Objective

Close or harden the D293 exact-OBC / accepted-approximation blocker. D294 asks
whether the post-D286 OBC veto can be reopened by a source-faithful local
reinterpretation already visible in the evidence, or whether the committee
report should carry a stronger no-go statement.

Endpoint:

```text
D294_OBC_GATE_REOPENED_BY_EXISTING_SOURCE_BACKED_EVIDENCE
D294_OBC_GATE_REMAINS_BLOCKED_WITH_STRONGER_NO_GO
D294_OBC_REOPENING_RUNTIME_BLOCKED
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Does existing D153/D160/D161/D217/D229/D263/D286/D290 evidence contain a legitimate local route to accepted exact-OBC or accepted approximation status? |
| baseline/comparator | D286 active-lambda fresh extraction OBC events and D290 boundary certificate. |
| primary pass criterion | Either zero official-mask no-exact-candidate events under a source-backed timing/search reinterpretation already supported by local code evidence, or a quantitative approximation-error bound that is small relative to the stated headline QE/CBL effect-size claim under a predeclared ratio rule. |
| veto diagnostics | Any remaining official-mask zero-exact candidate events on the selected active-lambda surface; material best-violation scores; material source-vs-stronger path deltas; approximation-error ratio lacks a denominator, exceeds the threshold, or depends on a post-hoc standard. |
| explanatory diagnostics | Event counts by mask, horizon, violation family, date, and tolerance bucket; headline-neighborhood overlap; path-delta summaries; reopening-condition status. |
| not concluded | No paper-error claim, no final BGS truth, no structural QE/CBL validation, no accepted OBC approximation if exactness or the approximation ratio fails. |
| artifact | D294 package with plan, sensitivity/no-go script, gate matrix, phase result, gap ledger, and optional report patch. |

## Approximation-Bound Rule

D294 may only promote an approximation if it can compute or cite:

```text
max_abs_approximation_error_at_headline_objects
/
max_abs_reported_headline_effect
<= 0.05
```

for the relevant headline QE/CBL effect objects, with all objects mapped to the
same date/window/observable units. If the denominator or object alignment is
missing, the approximation gate remains blocked. Smaller OBC violations alone
do not pass this rule.

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D294 starts from D286 fresh active-lambda extraction and D290, not old stale-surface evidence. |
| proxy promotion | PASS: finite paths, smaller best violations, and author-output replay are explanatory only unless the exact or approximation-bound criterion passes. |
| missing stop condition | PASS: close only when gate reopens or when every existing local reopening route fails with exact row-level evidence. |
| unfair comparison | PASS: baseline sampler or stored author output cannot substitute for same-object official-mask exactness. |
| hidden assumption | PASS: the 5 percent approximation ratio is a conservative predeclared rule, not a paper claim; failure to compute the ratio blocks rather than promotes. |
| stale context | PASS: D292 and D293 already separate Appendix I--L and report-boundary blockers; D294 targets only OBC/approximation. |
| artifact irrelevance | PASS: required artifacts must state gate status, not just list prior files. |

Audit verdict:

```text
D294_PLAN_AUDIT_PASS_OBC_REOPENING_SENSITIVITY_NO_GO
```

## Work Order

1. Read D286 event, summary, and path-delta tables plus D290 reopening rows.
2. Summarize official-mask failures by mask, horizon, family, date, and
   tolerance bucket.
3. Test whether stronger search horizons, existing timing windows, or
   nonbaseline masks contain any row-level exact reopening route.
4. Test whether existing path-delta and headline-effect evidence is sufficient
   for the approximation-bound rule.
5. Write a D294 gate matrix and no-go/reopening result.
6. Patch the committee report only if D294 changes or clarifies the reader-
   facing OBC blocker.

## Allowed

- Package-local read-only aggregation of D153/D160/D161/D217/D229/D263/D286/D290
  evidence.
- Bounded diagnostic scripts that read existing TSV/JSON artifacts.
- Report text patch if it materially improves the committee-facing blocker.

## Forbidden

- Source YAML/data/model edits.
- New unbounded OBC search, posterior, MCMC, or optimizer runs.
- Promoting finite paths or stored outputs to structural validation.
- Paper-error claims.
- Final replication claims.
