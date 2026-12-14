# BGS D67 Pydsge-Dynare Matching Update Plan

Date: 2026-06-22

Protocol:

```text
SUPERVISED_TIMED_WORKER_EXECUTION_PROTOCOL
```

Parent phase: D66 final finite-family report.

Package:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d67_pydsge_dynare_matching_update_2026_06_22/
```

## Objective

Update the D56D pydsge-Dynare matching harness for the current D63 and D64
finite-family candidates. The purpose is to determine whether D63/D64 improve
or preserve the known matching status:

- observable/data columns match;
- estimated-parameter surfaces differ because D63/D64 are restricted families;
- likelihood/posterior equivalence remains blocked unless parafunc-derived
  parameter recomputation semantics are resolved.

D67 is a bounded metadata/source/code matching phase. It is not a posterior,
MCMC, likelihood-ranking, or counterfactual phase.

## Evidence Contract

| field | contract |
| --- | --- |
| scientific/engineering question | For the current D63/D64 candidate families, what pydsge-Dynare alignment can honestly be claimed? |
| exact baseline/comparator | D56D matching harness, D63 candidate family, D64 candidate family, pydsge YAML/data artifacts |
| primary pass criterion | Matching report with source artifact hashes, observable/data mapping, estimated-parameter mapping, fixed/active restrictions, and parafunc blocker status |
| veto diagnostics | claiming likelihood/posterior equivalence from metadata matching; hiding restricted-family parameter differences; using source edits; running posterior/MCMC |
| explanatory diagnostics | YAML observables, Dynare `varobs`, data columns/row counts, estimated params, fixed candidate restrictions, derived parafunc quantities |
| not concluded if pass | pydsge-Dynare likelihood equivalence, posterior validity, convergence, final BGS truth, shock/counterfactual readiness |
| preserving artifact | D67 package with matching tables, report, gap ledger, close record |

## Skeptical Plan Audit

| risk | verdict |
| --- | --- |
| wrong baseline | PASS: D67 uses D56D as the matching baseline and D63/D64 as current candidates |
| proxy metric as final proof | PASS: metadata matching is explicitly not posterior equivalence |
| missing stop condition | PASS: stop after matching report/close record |
| unfair comparison | PASS: D63/D64 are restricted-family candidates, not compared as full 54-parameter surfaces |
| hidden assumptions | PASS_WITH_RISK: pydsge source artifacts may be older D48/D55 artifacts; report must state this |
| stale context | PASS: D65/D66 identify matching as a live non-certificate |
| artifact would not answer question | PASS: mapping tables directly answer current alignment status |

Verdict:

```text
PASS_TO_EXECUTE_D67_BOUND_MATCHING_UPDATE
```

## Execution Ladder

| step | action | close condition |
| --- | --- | --- |
| D67-A | build read-only matching harness for D63/D64 | script writes mapping JSON/TSV tables |
| D67-B | run harness | command exits 0 and reports pass/block statuses |
| D67-C | write matching report and gap ledger | senior-PI-readable, no overclaims |
| D67-D | update master program | D67 closed as pass-with-limits or blocked |

## Forbidden

- source YAML/data/model edits;
- optimizer/mode/posterior runtime;
- unbounded posterior/MCMC;
- shock extraction/counterfactuals;
- pydsge-Dynare equivalence claim without strict likelihood/matrix gate;
- final BGS truth claim.
