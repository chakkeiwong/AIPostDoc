# BGS D395 Appendix L Bounded pydsge Parse/Setup Plan

Date: 2026-07-03 HKT

## Phase Objective

D395 runs bounded pydsge parser/setup diagnostics on the D394 baseline
comparator and D394 Appendix L approximation seed. It uses the historical
pydsge environment and the already established compatibility shims from D37/D39
/D47/D306. It does not run MCMC, posterior sampling, counterfactuals, or
unbounded optimization.

Endpoint:

```text
D395_APPENDIX_L_NODE001_PYDSGE_SETUP_READY_FOR_BOUNDED_LOGLIKE
D395_APPENDIX_L_NODE001_BLOCKED_AT_PARSE
D395_APPENDIX_L_NODE001_BLOCKED_AT_DATA_OR_SETUP
D395_APPENDIX_L_ENVIRONMENT_BLOCKED
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the D394 package-local Appendix L approximation seed be parsed, loaded with local data, and prepared for estimation under pydsge, compared to the baseline copy? |
| baseline/comparator | D394 package-local baseline YAML/data copy and D394 Node 001 approximation YAML/data copy. |
| primary criterion | Baseline must parse/setup, and Node 001 must parse/setup with declared observables and data columns. If Node 001 fails, D395 must localize failure class: syntax, variable/equation closure, parafunc/calibration, observable/data, or setup/linearization. |
| veto diagnostics | Environment import failure after known shims; baseline comparator failure; missing `BAASpread`; pydsge parser error; setup/linearization failure; any attempt to treat setup success as scientific validation. |
| explanatory diagnostics | Compatibility shim report, per-candidate parse/setup table, observable/data table, failure traceback tail, and D396 repair recommendation. |
| not concluded | No likelihood validity unless bounded loglike is explicitly run and passes later; no posterior, Table L/Figure L.21 replication, author equivalence, paper-error, or final BGS completion. |
| artifact | D395 package with run logs/tables/result JSON, phase result, node card, senior-PI readout, and master-program entry. |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| Use `/home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python` | D37-D43 and D319 historical pydsge lane | It is the recorded working BGS pydsge lane | Local package mismatch or cache issue | Import with D39/D47 compatibility shims and write shim report | reviewed runtime default |
| Use D39/D47 shims | Prior BGS pydsge evidence | Required for `grgrlib.core`, `mvn_logpdf`, numba cache, and SymPy assumptions | Shim may hide a real package issue | Baseline must parse/setup first | reviewed compatibility default |
| Start data at 1998Q1 | Captured current pydsge estimation script | Matches the local BGS baseline route used in current code | Appendix variants may use other windows | D395 is Node 001 mechanics only, not Appendix table replication | baseline comparator |
| No posterior/MCMC | D394 gate | Setup diagnostics only answer seed feasibility | Could delay posterior work | If setup passes, D396 may plan bounded loglike only | safety default |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: baseline copy is parsed/setup before Node 001. |
| proxy promotion | PASS: setup pass can authorize only D396 bounded loglike, not scientific validity. |
| hidden assumptions | PASS: env, shims, data window, and approximation status are recorded. |
| stale context | PASS: uses D394 artifacts and D392 `BAASpread` correction. |
| artifact irrelevance | PASS: outputs directly classify whether Node 001 can run. |
| stop condition | PASS: stop only after baseline/node status and D396 repair/run recommendation are recorded. |

Audit verdict:

```text
D395_PLAN_AUDIT_PASS_BOUNDED_PYDSGE_PARSE_SETUP
```

## Work Order

1. Create D395 package.
2. Run D395 script under the historical pydsge environment with cache dirs in
   `/tmp`.
3. Install compatibility shims in-process and record them.
4. Parse/setup baseline and Node 001 with the D394 data copy, start `1998Q1`.
5. Write classification tables and D396 recommendation.

## Forbidden

- Source YAML/data/model edits.
- MCMC, posterior sampling, counterfactuals, shock extraction, or unbounded
  optimization.
- Exact Appendix L, author-equivalent, paper-error, or final BGS claims.
