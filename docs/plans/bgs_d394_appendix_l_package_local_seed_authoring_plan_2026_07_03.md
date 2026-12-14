# BGS D394 Appendix L Package-Local Seed Authoring Plan

Date: 2026-07-03 HKT

## Phase Objective

D394 implements the first D393 Appendix L approximation node as package-local
model/data copies and runs only bounded static preflight checks. It does not run
MCMC, posterior sampling, policy counterfactuals, or any unbounded runtime.

The first node is:

```text
D393_NODE_001 minimal_borrower_baa_replace_small_stock
```

It is explicitly an approximation, not an author-equivalent Appendix L model.

Endpoint:

```text
D394_APPENDIX_L_APPROXIMATION_SEED_STATIC_PREFLIGHT_READY
D394_APPENDIX_L_APPROXIMATION_SEED_BLOCKED_AT_AUTHORING
D394_APPENDIX_L_APPROXIMATION_SEED_BLOCKED_AT_STATIC_PREFLIGHT
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can D393 Node 001 be represented as a package-local YAML/data seed with closed declared variables, equations, parafunc objects, observables, and priors enough to authorize a future bounded parse/setup run? |
| baseline/comparator | Captured `bgs_rnk_exo.yaml`, D391 source-led contracts, D392 data/observable correction, and D393 node matrix. |
| primary criterion | Generate package-local baseline and Appendix L approximation YAML/data copies plus a static preflight table: required variables present, equations count, observables/data columns, parafunc additions, and approximation nonclaims. |
| veto diagnostics | Editing source YAML/data; calling the node exact; missing `BAASpread` data column; variable/equation count mismatch; unbounded runtime; silent conversion of `GZSpread` to BAA without a node label. |
| explanatory diagnostics | YAML delta table, data column table, variable/equation/observable/preflight rows, and D395 run authorization or blocker. |
| not concluded | No pydsge parse/setup success unless D394 actually runs a bounded parser; no posterior, Table L, Figure L.21, author-code recovery, paper-error, or final BGS completion. |
| artifact | D394 package with local YAML/data copies, static preflight outputs, phase result, node card, and senior-PI readout. |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| Use one initial node only | D393 priority order | Keeps the branch falsifiable and debuggable | May miss a better node | D395 can expand only after Node 001 static/run preflight | reviewed default |
| Replace `GZSpread` with `BAASpread` | D393 Node 001 | Minimal way to honor Appendix L BAA statement without changing observable count | May be wrong if Appendix L augments instead | Preserve D393 Node 002 as later alternative | hypothesis |
| Use small private-loan stock share | D393 Node 001 | Conservative scale diagnostic after source omission | Stock choice may dominate mechanics | D393 sensitivity nodes remain pending | hypothesis |
| No runtime unless static gate passes | D393 preflight checklist | Prevents pseudo-model runtime | Could delay useful parse errors | Static gate records exact blockers | reviewed safety default |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: starts from captured baseline YAML/data and D393 Node 001. |
| proxy promotion | PASS: static authoring can authorize only D395 bounded parse/setup, not scientific validity. |
| hidden assumptions | PASS: stock, aggregation, BAA measurement, and stabilizer choices are visible in node metadata. |
| stale context | PASS: carries D392 `BAASpread` correction. |
| artifact irrelevance | PASS: local YAML/data and preflight rows are exactly what D395 needs. |
| stop condition | PASS: close with D395 authorization or exact static blocker. |

Audit verdict:

```text
D394_PLAN_AUDIT_PASS_PACKAGE_LOCAL_SEED_AUTHORING
```

## Work Order

1. Copy captured baseline YAML/data to D394 local inputs.
2. Generate a package-local Appendix L approximation YAML from the baseline.
3. Add D393 Node 001 metadata and conservative equation/observable/parafunc
   deltas.
4. Run static checks only: file existence, data column, declared variable names,
   observable wiring, equation count/variable count heuristic, and preflight
   blockers.
5. Write phase result, node card, senior-PI readout, and master-program entry.

## Forbidden

- Editing source YAML/data/model files.
- pydsge/Dynare runtime beyond static file/preflight inspection in this phase.
- MCMC, posterior sampling, counterfactuals, or figure replication.
- Exact Appendix L, author-equivalence, paper-error, or final BGS truth claims.
