# BGS D129 W55 Branch Decision Recommendation Plan

Date: 2026-06-27

## Objective

D129 converts W55 from a passive pending gate into a decision-ready
recommendation. It should advise which branch a junior PI recommends after the
D127/D128 validated restricted endpoint, and what evidence would be needed to
choose a different branch.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Given the validated restricted endpoint, which W55 branch should be recommended as the next senior-PI decision? |
| baseline | D127 final restricted report plus D128 package validation. |
| comparators | Accept restricted endpoint; run strong posterior protocol; reopen active `lamb_cbl`; define shock/counterfactual gate. |
| primary criterion | Recommendation must minimize unsupported claim expansion while maximizing usable final report value. |
| veto | recommending new runtime without a claim-class reason, treating restricted endpoint as unique BGS truth, or hiding active-CBL/full-54 blockers. |
| not concluded | No new model truth, no active-CBL repair, no shock/counterfactual readiness. |
| artifact | D129 branch decision memo and master-program row. |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| drift into new runtime | D129 is read/write decision memo only; no MCMC, Dynare, or shock runtime. |
| too timid/small | It gives an explicit junior-PI recommendation rather than asking the PI to solve the decision from scratch. |
| overclaim | It preserves D127/D128 nonclaims and distinguishes claim classes. |
| hidden missing evidence | It cites the validated D128 package and names what each alternative branch would need. |

Audit verdict:

```text
D129_PLAN_AUDITED_W55_DECISION_RECOMMENDATION_NO_NEW_RUNTIME
```

## Required Work

1. Create D129 package directory.
2. Write branch decision matrix.
3. Write junior-PI recommendation.
4. Patch master program.

## Close Conditions

```text
D129_W55_RECOMMEND_ACCEPT_RESTRICTED_ENDPOINT_WITH_OPTIONAL_FUTURE_BRANCHES
D129_W55_RECOMMEND_STRONG_POSTERIOR_PROTOCOL
D129_W55_RECOMMEND_ACTIVE_CBL_OR_SHOCK_GATE
```
