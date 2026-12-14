# BGS D307 Appendix L Borrower-Model Source Preflight Plan

Date: 2026-07-02

## Objective

Close or sharpen the remaining Appendix I--L seed gap after D305 and D306 by
performing a source-led Appendix L borrower-household model preflight.

D307 does not try to invent a borrower-household model by blind YAML editing.
It first inventories the official Appendix L equations L.1--L.23, maps the
equations to the captured benchmark YAML/code blocks, and decides whether the
source and code evidence is sufficient for a legitimate package-local
executable seed. If not, D307 writes a no-run constructibility certificate with
the exact missing model, calibration, observable, and posterior contracts.

Endpoint:

```text
D307_APPENDIX_L_EXECUTABLE_SEED_NOMINATED
D307_APPENDIX_L_NO_RUN_CONSTRUCTIBILITY_CERTIFICATE
D307_APPENDIX_L_SOURCE_PREFLIGHT_BLOCKED
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Does Appendix L contain enough source detail, when combined with the captured benchmark YAML, to build a legitimate package-local borrower-household executable seed, or is the correct next artifact a no-run source/code gap certificate? |
| baseline/comparator | Official RES appendix text, especially Appendix L lines 1790--2162 and equations L.1--L.23; captured `bgs_rnk_exo.yaml`; D304 constructibility matrix; D293 final gate matrix after D306. |
| primary criterion | Every Appendix L equation family must be inventoried and mapped to benchmark YAML additions/replacements, with missing states, controls, parameters, steady-state objects, observables, shocks, priors, and data columns explicitly named. |
| pass to runtime criterion | Runtime is nominated only if the inventory yields a closed linearized equation set, a steady-state/parafunc contract, observable/data contract, prior/test-vector contract, and a bounded parse/setup command. |
| no-run criterion | If any of those contracts remain source-omitted or underdetermined, D307 must not author a pseudo-model. It writes a source-led no-run certificate and exact next derivation/model-authoring steps. |
| veto diagnostics | Treating Table L.8 posterior rows as executable equations; reusing the benchmark YAML without private-loan states; ignoring the aggregate consumption/labor split across patient/impatient households; inventing steady states for private loans without source provenance; treating parse success as Appendix L posterior or figure replication. |
| explanatory diagnostics | Equation inventory, source-to-code delta matrix, missing-contract ledger, prior/table parameter map, public-code absence status, and candidate runtime/no-run verdict. |
| not concluded | No Appendix L posterior, Table L.8 replication, Figures L.16--L.17 replication, structural QE effect-size validation, paper-error claim, private-material absence claim, or final full-BGS replication. |
| artifact | D307 package with source equation inventory, code-delta matrix, missing-contract ledger, result JSON, phase result, senior-PI readout, and optional executable-seed nomination only if gates pass. |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| Treat Appendix L as model-authoring scale | Official Appendix L adds borrower households, private loans, new bank asset, `chi`, and `ppremium` | Prevents mistaking it for a sample-window variant like J/K | Work may stop at no-run certificate rather than code | Inventory L.1--L.23 and compare to YAML variables/equations | reviewed source default |
| Use captured benchmark YAML as comparator | Public author code route and D304 | It is the closest executable object available | Benchmark variable names may not map one-to-one to Appendix L notation | Source-to-code delta matrix with exact missing states/parameters | baseline comparator |
| Do not run pydsge unless contracts close | Scientific policy and Appendix L scale | Avoids fake executable progress | Could defer a build that is possible with more algebra | Missing-contract ledger must say which contracts block runtime | reviewed safety default |
| Table L.8 parameters inform priors, not equations | Official table | Table rows identify `chi`, `ppremium`, and posterior targets | Mistaking posterior table as model derivation | Separate parameter-prior rows from equation rows | reviewed source default |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: starts from official Appendix L and captured benchmark YAML, not from old failed candidate trees. |
| proxy promotion | PASS: equation inventory and code-delta rows cannot certify runtime or posterior replication. |
| hidden assumptions | PASS: runtime is gated on closed equations, steady state, observables, priors, and data. |
| stale context | PASS: uses D293 after D306; I/J/K seed progress is not transferred to L. |
| artifact irrelevance | PASS: outputs directly target the Appendix L model-build blocker. |
| stop condition | PASS: stop with executable-seed nomination only if contracts close; otherwise write no-run constructibility certificate. |

Audit verdict:

```text
D307_PLAN_AUDIT_PASS_APPENDIX_L_SOURCE_PREFLIGHT
```

## Work Order

1. Extract Appendix L source anchors L.1--L.23, Table L.8, and Figures L.16--L.17 from the official appendix text.
2. Inventory each equation family: impatient-household budget/FOCs, private-loan return, aggregate household split, bank balance sheet/net worth/value/incentive block, private-loan FOCs, continuation-value equations, and parameter/table anchors.
3. Parse the captured benchmark YAML enough to classify current variables, equations, parameters, priors, observables, and data columns.
4. Write source-to-code delta and missing-contract ledgers.
5. Decide whether runtime can be nominated; if not, write the no-run certificate.
6. Patch D293/report only if the Appendix L gate language materially changes.

## Allowed

- Package-local source/code inspection scripts.
- Package-local inventory/certificate files.
- Bounded parsing of YAML/text/data.
- Report/gate patches if material.

## Forbidden

- Source YAML/data/model edits.
- Blind borrower-model YAML authoring without a closed source/code contract.
- MCMC, posterior sampling, unbounded optimization, counterfactuals, or figure replication.
- Final BGS truth, paper-error, Appendix L posterior/table/figure, or structural QE effect-size claims.
