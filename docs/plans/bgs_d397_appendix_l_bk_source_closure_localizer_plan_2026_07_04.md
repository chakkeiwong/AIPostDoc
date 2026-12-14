# BGS D397 Appendix L BK Source-Closure Localizer Plan

Date: 2026-07-04 HKT

## Objective

Continue from D396 without treating a phase-local BK blocker as overall BGS
completion or as a senior-PI intervention point. D396 showed that the baseline
model still passes pydsge setup, while the package-local Appendix L borrower
approximation variants fail determinacy with one or two more stable roots than
states:

```text
D396 replay: 51 states, 52 stable roots
D396 static borrower budget: 50 states, 52 stable roots
D396 price-timing variants: 49 states, 50 stable roots
```

D397 localizes the remaining mismatch to a source-led closure choice in the
borrower/private-loan add-on: borrower budget timing, private-loan price/return
timing, private-loan bank shadow value, market-clearing/leverage closure, or
observable-spread definition.

## Evidence Contract

Question: Can a bounded package-local source-closure diagnostic identify an
Appendix L variant that passes pydsge parse/setup, or narrow the BK mismatch to
specific source-led closure rows that require a new model node?

Baseline/comparator: D396 baseline setup pass and D396 V1/V2/V3 BK failures.

Primary criterion: one of the following must be produced:

1. a package-local Appendix L closure variant that passes bounded pydsge setup;
2. a localization matrix showing which source-led closure edits move the
   state/stable-root gap and which rows remain unresolved.

Veto diagnostics:

- baseline comparator fails in the same runtime;
- source YAML/data are edited instead of package-local copies;
- changes are parameter fiddles rather than equation/timing/closure hypotheses;
- a parse/setup pass is promoted to likelihood, posterior, exact Appendix L,
  paper-error, or final BGS evidence.

Explanatory diagnostics:

- Appendix L source-equation anchor table;
- variant matrix with changed rows;
- bounded parse/setup table with state/stable-root gaps;
- next-node blocker card when no setup pass exists.

Nonclaims: D397 cannot establish exact Appendix L replication, likelihood
validity, posterior convergence, Table L/Figure L.21 replication, paper error,
or final committee submission.

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| Continue from D396 V1/V2/V3 | D396 result | preserves the localized BK evidence instead of restarting | may inherit a bad D394 approximation | rerun baseline plus D396 comparators first | reviewed baseline |
| Treat one-extra-stable-root as closure/timing evidence | D396 BK counts | timing edits changed both state and root counts consistently | pydsge state counting may hide a parser convention | inspect variables with leads/lags and changed rows | hypothesis |
| Test dropping/replacing private-loan shadow row | D396 V4 syntax-only attempt and GK-style bank FOCs | extra asset return may need a companion arbitrage/portfolio equation rather than a duplicated `mu` row | could remove a real Appendix L feature | balanced variants only; no source claim | source-led hypothesis |
| Test BAA as definition not structural state | BGS data includes BAA; D394 used `excess_return_p` | observable definition can add forward-looking spread terms | may dodge the intended private-loan spread | setup only; mark as measurement diagnostic | hypothesis |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D397 begins with D396 baseline and V1/V2/V3 comparators. |
| proxy metric promoted | PASS: pydsge setup is only a mechanics gate. |
| missing stop condition | PASS: stop only after setup pass nomination or localized blocker matrix. |
| hidden assumptions | PASS: every variant must cite a closure family and changed row. |
| stale context | PASS: uses D396 state/stable-root counts as starting evidence. |
| artifact irrelevance | PASS: generated tables directly answer the BK closure question. |

Audit verdict:

```text
D397_PLAN_AUDIT_PASS_APPENDIX_L_BK_SOURCE_CLOSURE
```

## Work Order

1. Copy D396 baseline and V1/V2/V3 variants into D397 local inputs.
2. Inspect source/YAML equation families and record a compact closure anchor
   table.
3. Generate balanced, source-led closure variants:
   - private-loan shadow-value alternatives;
   - private-loan return timing alternatives;
   - leverage/market-clearing alternatives;
   - observable-spread definition alternatives.
4. Run bounded pydsge parse/setup diagnostics using the established pydsge
   compatibility shims.
5. Write a D397 phase result, localization matrix, and next-node card.
6. If a safe next branch remains, continue; do not treat D397 close as overall
   project completion.

## Allowed

- Package-local YAML/data copies and scripts.
- Bounded pydsge parser/setup diagnostics.
- Source/YAML equation inspection.
- Local node cards and result/readout artifacts.

## Forbidden

- Source YAML/data/model edits.
- Blind parameter search, optimizer, posterior, MCMC, counterfactuals, or
  unbounded runtime.
- Exact Appendix L, published-result replication, paper-error, or final BGS
  truth claims.
- Treating D397 result as overall BGS goal completion.
