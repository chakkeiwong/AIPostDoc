# BGS D398 Appendix L Single-Root Closure Plan

Date: 2026-07-04 HKT

## Objective

Continue from D397 without stopping at its phase-local blocker. D397 found that
source-led bank balance-sheet/net-worth closure improves the Appendix L
approximation from a two-root BK gap to a one-root BK gap:

```text
D397 replay: 50 states, 52 stable roots
D397 bank-stock closure family: 51 states, 52 stable roots
```

D398 targets the remaining single-root gap. The leading hypothesis is that the
D396 static borrower budget closed the period budget constraint but removed the
private-loan stock law needed by Appendix L.1/L.7/L.8. D398 therefore tests
balanced borrower-debt/private-loan stock closures, market-clearing timing
closures, and measurement-only variants using D397's best one-root candidates
as the baseline.

## Evidence Contract

Question: Can a source-led borrower-debt/private-loan stock closure convert the
D397 one-root BK gap into a bounded pydsge setup pass, or localize the remaining
single-root gap to a specific unresolved Appendix L closure?

Baseline/comparator: D397 `d397_v1_bank_stock_closure` and other one-root
candidates, plus the D397 baseline setup pass.

Primary criterion: either:

1. at least one package-local D398 variant passes bounded pydsge setup; or
2. a single-root blocker certificate identifies which source-led stock/market
   closure families were exhausted and which remain scientifically legitimate.

Veto diagnostics:

- baseline comparator fails in the same runtime;
- source YAML/data are edited instead of package-local copies;
- a variant changes estimated priors/parameter values merely to affect roots;
- a setup pass is treated as likelihood, posterior, exact Appendix L, paper
  error, or final BGS evidence.

Explanatory diagnostics: variant matrix, parse/setup table with BK gaps,
borrower-stock closure table, and next-node card.

Nonclaims: D398 cannot establish exact Appendix L replication, likelihood
validity, posterior convergence, Table L/Figure L.21 replication, paper error,
or final committee submission.

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| D397 bank-stock closure as baseline | D397 result | it is source-led and reduces the gap from two to one | may still include a flawed D394 borrower block | replay D397 V1 first | reviewed baseline |
| Test borrower debt as a stock law | Appendix L.1 has lagged debt service and current borrowing; D396 static row removed one state | plausible source reason for exactly one missing predetermined state | could duplicate a budget equation | balanced variants only | source-led hypothesis |
| Test private-loan market clearing `bbp=bm` timing | Appendix L distinguishes bank private-loan assets and borrower liabilities | timing choice affects whether `bbp` or `bm` carries the state | could overfit pydsge timing | state/root count table | source-led hypothesis |
| Keep priors fixed | anti-parameter-fiddling rule | BK closure should come from equations, not posterior defaults | may miss a parameter-dependent determinacy region | no parameter sweeps in D398 | reviewed constraint |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: starts from D397 one-root candidates and reruns baseline. |
| proxy metric promoted | PASS: setup pass only nominates a mechanics seed. |
| hidden assumption | PASS: every tested closure names a source equation family. |
| unfair comparison | PASS: all variants use same data/prior and differ only in local equations. |
| stale context | PASS: uses D397 state/stable-root table as starting evidence. |
| artifact irrelevance | PASS: generated diagnostics directly answer the single-root question. |

Audit verdict:

```text
D398_PLAN_AUDIT_PASS_APPENDIX_L_SINGLE_ROOT_CLOSURE
```

## Work Order

1. Copy D397 baseline and best one-root YAML variants into D398 local inputs.
2. Generate source-led balanced variants:
   - borrower stock law plus static budget;
   - lagged private-loan stock market-clearing;
   - borrower stock AR/stabilizer closure tied to Appendix L's debt disutility;
   - redundant static budget removal where a dynamic stock law supplies closure;
   - `bbp`/`bm` timing alternatives.
3. Run bounded pydsge parse/setup diagnostics with historical shims.
4. Write D398 phase result, blocker certificate or setup-pass nomination, and
   senior-PI readout.
5. Continue to the next safe node if the overall BGS committee goal remains
   open.

## Allowed

- Package-local YAML/data copies and scripts.
- Bounded pydsge parser/setup diagnostics.
- Source/YAML equation inspection.
- Local node cards and result/readout artifacts.

## Forbidden

- Source YAML/data/model edits.
- Blind parameter tuning, optimizer, posterior, MCMC, counterfactuals, or
  unbounded runtime.
- Exact Appendix L, published-result replication, paper-error, or final BGS
  truth claims.
- Treating D398 result as overall BGS goal completion.
