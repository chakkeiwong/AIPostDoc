# BGS D400 Appendix L Hybrid Jump-Companion Plan

Date: 2026-07-04 HKT

## Objective

Continue from D399. D399 localized the D398 BK sign flip to one new lagged
variable, `bm(-1)`, introduced by the dynamic borrower budget:

```text
static budget: 51 states, 52 stable roots
dynamic budget with bm(-1): 52 states, 51 stable roots
```

D400 tests source-led hybrid closures that preserve the source-required
borrower-debt lag but add or retime one private-loan forward/jump companion at a
time. The target is a bounded pydsge setup pass or a precise statement that the
remaining companion is not recoverable from the printed Appendix L equations.

## Evidence Contract

Question: Can a single source-led private-loan jump/timing companion reconcile
the dynamic borrower-debt state with pydsge BK determinacy?

Baseline/comparator: D398 static one-root-short candidate and dynamic
one-root-opposite candidate, with D399 incidence audit.

Primary criterion: either:

1. a package-local hybrid variant passes bounded pydsge setup; or
2. a closure matrix identifies which jump-companion families were exhausted and
   which source/code evidence is missing.

Veto diagnostics:

- baseline comparator fails;
- source YAML/data are edited;
- parameter tuning is used to move roots;
- setup pass is promoted to likelihood/posterior/exact Appendix L/final BGS
  evidence.

Explanatory diagnostics: hybrid variant matrix, parse/setup table with BK gaps,
and source-companion rationale table.

Nonclaims: D400 cannot establish exact Appendix L replication, likelihood
validity, posterior convergence, Table L/Figure L.21 replication, paper error,
or final committee submission.

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| Keep `bm(-1)` in borrower budget | D399 and Appendix L.1 | source text has lagged debt service | may require unprinted author timing | compare one companion at a time | source-led hypothesis |
| Add one forward/jump companion | D399 sign flip | one extra state likely needs one extra unstable/jump counterpart | wrong companion may overfit BK | closure matrix with nonclaims | hypothesis |
| Candidate companions: `qp(+1)`, `rp(+1)`, `nu_p(+1)`, `bbp(+1)` | Appendix L price relation, L.14/L.21, L.7/L.8 | these are the private-loan forward objects printed or implied by Appendix L | pydsge syntax/timing may reject some | bounded parse/setup | source-led hypotheses |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: starts from D398/D399 bracketing evidence. |
| proxy promotion | PASS: setup pass only nominates mechanics seed. |
| hidden assumptions | PASS: each companion has a source anchor. |
| parameter fiddling | PASS: no parameter/prior value changes. |
| artifact irrelevance | PASS: parse/setup table directly answers the companion question. |

Audit verdict:

```text
D400_PLAN_AUDIT_PASS_APPENDIX_L_HYBRID_COMPANION
```

## Work Order

1. Copy D398 static/dynamic bracketing variants.
2. Generate hybrid variants preserving the dynamic borrower budget and changing
   one private-loan companion timing at a time.
3. Run bounded pydsge parser/setup diagnostics.
4. Write D400 result and next-node recommendation.

## Allowed

- Package-local YAML/data copies and scripts.
- Bounded pydsge parser/setup diagnostics.
- Source/YAML equation inspection.

## Forbidden

- Source YAML/data/model edits.
- Parameter search, optimizer, posterior, MCMC, counterfactuals, or unbounded
  runtime.
- Exact Appendix L, published-result replication, paper-error, or final BGS
  truth claims.
