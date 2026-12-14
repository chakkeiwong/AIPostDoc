# BGS D292 Appendix I--L Public Route Freshness Closure Plan

Date: 2026-07-02

## Objective

Close the Appendix I--L same-object robustness lane as far as the public
source route allows. D274 already classified Appendix I--L as source-route
blocked because the captured public package contained only the baseline YAML,
baseline scripts, and baseline output references. D292 asks whether that
classification remains current after a fresh bounded public GitHub contents
capture.

Endpoint:

```text
D292_APPENDIX_I_L_PUBLIC_ROUTE_BLOCKER_REAFFIRMED
D292_APPENDIX_I_L_PUBLIC_ROUTE_CHANGED_REOPENING_REQUIRED
D292_APPENDIX_I_L_PUBLIC_ROUTE_FRESHNESS_BLOCKED
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Has the public `gboehl/projectlib/qe_bgs` route changed in a way that supplies Appendix I--L same-object model/output artifacts? |
| baseline/comparator | D274 source-route certificate, D274 GitHub code/output listing snapshots, official Appendix I--L route matrix. |
| primary criterion | Reaffirm blocker if fresh public listings still contain only the baseline code route and no same-object I--L model/output package. Reopen if the fresh public route contains variant-specific I--L YAML/scripts/output artifacts. |
| veto diagnostics | Missing network capture; ambiguous API response; treating public absence as proof no private materials exist; treating baseline scripts/sampler as I--L same-object replication. |
| explanatory diagnostics | File names, SHA or status changes relative to D274, output-directory status, route matrix preservation. |
| not concluded | No paper-error claim, no claim of unreproducible in principle, no claim no private artifacts exist, no new runtime replication. |
| artifact | D292 package under the foundation corpus with fresh snapshots, comparison table, closure certificate, and report patch if status changes or needs clearer wording. |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D292 compares against D274, the current accepted source-route certificate. |
| proxy promotion | PASS: public route freshness can certify only available-source route status, not scientific truth. |
| stale context | PASS: D292 exists specifically to refresh the 2026-07-01 public route capture. |
| hidden assumption | PASS: absence from public GitHub is not treated as absence from private author materials. |
| command irrelevance | PASS: the two GitHub contents API calls directly answer whether the same public route changed. |
| stop condition | PASS: stop after fresh capture comparison and certificate; runtime/model authoring is forbidden. |

Audit verdict:

```text
D292_PLAN_AUDIT_PASS_APPENDIX_I_L_PUBLIC_ROUTE_FRESHNESS
```

## Work Order

1. Create a D292 package directory.
2. Capture fresh GitHub contents API responses for `qe_bgs/code` and `qe_bgs/output`.
3. Compare fresh listings to D274 snapshots.
4. Write a route freshness result, certificate, and gap ledger update.
5. Patch the report only if the fresh result changes or clarifies the Appendix I--L boundary.

## Forbidden

- New pydsge, Dynare, sampler, optimizer, MCMC, or counterfactual runtime.
- Source YAML/data/model edits.
- Broad clone when contents API rows suffice.
- Paper-error claim or private-material absence claim.
