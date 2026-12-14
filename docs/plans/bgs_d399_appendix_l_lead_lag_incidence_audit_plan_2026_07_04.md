# BGS D399 Appendix L Lead-Lag Incidence Audit Plan

Date: 2026-07-04 HKT

## Objective

Continue from D398 without stopping at its phase-local blocker. D398 showed that
the Appendix L source-led closure problem now brackets the BK condition:

```text
static borrower budget family: 51 states, 52 stable roots
dynamic borrower budget family: 52 states, 51 stable roots
```

D399 audits lead-lag incidence and pydsge state classification for the
Appendix L variables `cm`, `lm`, `bm`, `bbp`, `qp`, `rp`, `nu_p`, and
`excess_return_p`. The objective is to identify the exact variable/equation
responsible for the one-root flip before authoring another repair variant.

## Evidence Contract

Question: Which Appendix L variable/equation changes state/jump classification
between the D397 static-budget one-root-short candidate and the D398 dynamic
budget one-root-opposite candidate?

Baseline/comparator:

- static comparator: D398 `d398_v0_d397_v1_replay`;
- dynamic comparator: D398 `d398_v1_dynamic_borrower_budget`;
- optional timing comparators: D398 V2/V3/V4/V5.

Primary criterion: write a lead-lag incidence table and a next-node
classification that names the candidate closure family to test next or states
that no safe source-backed repair remains.

Veto diagnostics:

- source YAML/data are edited;
- incidence audit silently mutates models;
- pydsge parse/setup pass is promoted to likelihood/posterior/final evidence;
- audit cannot distinguish static and dynamic variants.

Explanatory diagnostics: raw equation text inventory, variable lead-lag counts,
changed-row diff table, and BK gap summary.

Nonclaims: D399 cannot establish exact Appendix L replication, likelihood
validity, posterior convergence, Table L/Figure L.21 replication, paper error,
or final committee submission.

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| Audit before more variants | D398 result | D398 variants bracket BK and more blind variants would drift | incidence may not reveal eigenvalue mechanism | include changed-row diff and pydsge gap table | reviewed default |
| Focus on Appendix L variables | D394-D398 | BK changes came from borrower/private-loan rows | interaction with macro block may be missed | include all equations mentioning these variables | hypothesis |
| Use static text incidence plus pydsge parse status | local YAML and pydsge diagnostics | robust without internal fragile APIs | pydsge state classification may be more subtle | record limitation and next debug need | reviewed diagnostic |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: uses D398 static and dynamic bracketing variants. |
| proxy promotion | PASS: incidence audit does not certify model correctness. |
| hidden assumptions | PASS: assumptions are explicit and source-linked. |
| artifact irrelevance | PASS: incidence tables directly target the one-root flip. |
| stale context | PASS: starts from D398 result. |

Audit verdict:

```text
D399_PLAN_AUDIT_PASS_APPENDIX_L_INCIDENCE
```

## Work Order

1. Copy/read the D398 bracketing variants.
2. Extract all model equations involving Appendix L variables.
3. Count current, lag, and lead appearances by variable and by equation.
4. Compare changed rows between static and dynamic variants.
5. Combine incidence results with D398 BK gap table.
6. Write a D399 result and next-node recommendation.

## Allowed

- Read-only local YAML/text inspection.
- Package-local copied artifacts and scripts.
- Bounded pydsge parse/setup metadata reuse or quick parse checks.

## Forbidden

- Source YAML/data/model edits.
- New economic repair variants before the audit result.
- Optimizer, posterior, MCMC, counterfactuals, or unbounded runtime.
- Exact Appendix L, published-result replication, paper-error, or final BGS
  truth claims.
