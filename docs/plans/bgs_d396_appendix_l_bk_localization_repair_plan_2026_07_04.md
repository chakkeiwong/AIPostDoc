# BGS D396 Appendix L BK Localization And Repair Plan

Date: 2026-07-04 HKT

## Phase Objective

D396 follows the D395 pydsge setup failure for Appendix L Node 001:

```text
B-K condition not satisfied: 51 states but 52 Evs inside the unit circle.
```

D396 localizes the failure to a small set of source-led borrower/private-loan
closure and timing choices, generates package-local repaired variants, and runs
bounded pydsge parse/setup diagnostics. It does not run MCMC, posterior
sampling, counterfactuals, or unbounded optimization.

Endpoint:

```text
D396_APPENDIX_L_REPAIRED_NODE_SETUP_READY_FOR_BOUNDED_LOGLIKE
D396_APPENDIX_L_BK_REPAIR_SPACE_EXHAUSTED_CURRENT_NODES
D396_APPENDIX_L_BASELINE_OR_ENVIRONMENT_REGRESSED
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the D395 BK mismatch be repaired by source-led timing/closure changes to the D394 Appendix L approximation seed? |
| baseline/comparator | D394 baseline copy, D394 Node 001 seed, D395 parse/setup result, official Appendix L L.1--L.23. |
| primary criterion | A repaired variant passes pydsge parse, data load, and setup under the same historical environment while preserving explicit approximation labels and source anchors. |
| veto diagnostics | Baseline setup regression; pydsge import/shim failure; repair that drops Appendix L’s borrower/private-loan mechanism entirely; repair that treats an approximation as exact; posterior/MCMC. |
| explanatory diagnostics | Variant table, exact row deltas, parse/setup status, BK/error classification, and D397 recommendation. |
| not concluded | No likelihood validity unless D397 runs bounded loglike; no posterior, Table L/Figure L.21 replication, exact Appendix L implementation, paper-error, or final BGS completion. |
| artifact | D396 package with local variant YAMLs, variant delta table, parse/setup table, result JSON, phase result, node card, and senior-PI readout. |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| First suspect borrower budget/stock row | D394 inserted `bm = bm(-1)+cm-wh-lm`; Appendix L L.1 is a budget constraint, not a stock law | Replacing an invented stock law with a scaled budget is source-led | Scaled budget may use imperfect steady shares | Variant `source_budget_scaled` with explicit nonclaim | reviewed repair hypothesis |
| Test BAA measurement lead separately | D394 uses `excess_return_p = rp(+1)-rd`, analogous to benchmark spreads | Measurement timing can affect BK even if model core parses | Current spread may be less source-consistent for an observable | `current_measurement` variants | hypothesis |
| Do not alter source/core parameters first | BK mismatch is dimensional/timing, not fit | Parameter tweaks could mask closure problems | Might miss determinacy sensitivity | Repair timing/closure before parameter sensitivity | reviewed default |
| Use historical pydsge shims | D395 baseline passed with shims | Same runtime context isolates model changes | Environment drift | Baseline rerun first | reviewed runtime default |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D396 reruns D394 baseline comparator before variant interpretation. |
| proxy promotion | PASS: setup pass only authorizes D397 bounded loglike, not validity. |
| hidden assumptions | PASS: each variant records exact row-level delta and approximation boundary. |
| stale context | PASS: starts from D395 BK error and D394 seed. |
| artifact irrelevance | PASS: variants directly target the BK/timing failure. |
| stop condition | PASS: stop after a repaired setup candidate is nominated or current repair space is exhausted. |

Audit verdict:

```text
D396_PLAN_AUDIT_PASS_BK_LOCALIZATION_REPAIR
```

## Work Order

1. Generate D396 package-local variants from D394 Node 001:
   - current node replay;
   - source-scaled borrower budget replacing the crude debt law;
   - current-period BAA measurement timing;
   - source budget plus current-period measurement;
   - shadow-value current-timing diagnostic;
   - private-loan market-clearing lag diagnostic.
2. Rerun baseline comparator and each variant through bounded pydsge
   parse/data/setup.
3. Classify errors and identify any setup-pass nominee.
4. Write result, node card, senior-PI readout, and master-program patch.

## Forbidden

- Source YAML/data/model edits.
- MCMC, posterior sampling, counterfactuals, shock extraction, or unbounded
  optimization.
- Exact Appendix L, author-equivalent, paper-error, or final BGS truth claims.
