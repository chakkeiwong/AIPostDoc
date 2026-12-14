# BGS D65 Candidate-Family Report And `lamb_cbl` Decision Plan

Date: 2026-06-22

Protocol:

```text
SUPERVISED_TIMED_WORKER_EXECUTION_PROTOCOL
```

Parent phase: D64 remaining active support debug.

Package:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d65_candidate_family_report_lamb_cbl_decision_2026_06_22/
```

## Objective

Compare the two finite/PD and bounded-mechanics-passing BGS candidate families
from D63 and D64 in a senior-PI-readable report, and decide whether the next
legitimate frontier is:

1. source-backed `lamb_cbl` identification/measurement repair; or
2. an honest finite-family/non-identifiability report that keeps `lamb_cbl`
   fixed and states the remaining nonclaims.

D65 is not a broad runtime phase. It is a decision/report phase needed because
D64 narrowed the remaining hard blocker to `lamb_cbl` and joint identification
conflicts.

## Starting Evidence

| candidate | active dimensions | fixed dimensions | evidence |
| --- | --- | --- | --- |
| D63 | `phi_y`, `LEV` | `lamb_cbl`, `pac`, `theta`, `zeta_w`, `rho_i`, `rho_w`, `rho_z` | finite/PD and bounded 40-draw mechanics |
| D64 | `pac`, `theta` | `phi_y`, `LEV`, `lamb_cbl`, `zeta_w`, `rho_i`, `rho_w`, `rho_z` | finite/PD and bounded 40-draw mechanics |

D64 found active `lamb_cbl` remains blocked: the low-support active probe
collapsed to approximately zero and produced a full nonfinite `lamb_cbl`
Hessian row/column.

## Evidence Contract

| field | contract |
| --- | --- |
| scientific/engineering question | Given D63 and D64, should the project continue runtime debugging or report finite candidate families with an explicit CBL non-identification blocker? |
| exact baseline/comparator | D63 and D64 candidate families, their mode/mechanics artifacts, and BGS source/code evidence for `lambda_CBL` |
| primary pass criterion | A senior-PI-readable candidate-family report plus a `lamb_cbl` decision record that identifies the next legitimate action and forbids unsupported runtime |
| veto diagnostics | blind `lamb_cbl` runtime without new source/code/math rationale; claiming final BGS truth; treating 40-draw mechanics as posterior validity; ignoring D63/D64 family tradeoff |
| explanatory diagnostics | source equation role, zero-effect limit, observable/data support, prior/posterior table evidence, D64 Hessian boundary evidence |
| not concluded if pass | posterior convergence, pydsge-Dynare equivalence, final BGS truth, shock/counterfactual readiness, QE headline |
| preserving artifact | D65 package with source audit, candidate-family report, decision record, senior-PI readout, and master-program update |

## Skeptical Plan Audit

| risk | verdict |
| --- | --- |
| wrong baseline | PASS: D65 starts from D63 and D64, the current finite/mechanics candidates |
| proxy metric as final proof | PASS_WITH_LIMITS: finite/PD and 40-draw mechanics are code-candidate evidence only |
| missing stop condition | PASS: stop after report plus decision record; do not enter runtime unless new source-backed action exists |
| unfair comparison | PASS: compare candidate families by active/fixed dimensions and evidence gates, not by unsupported posterior ranking |
| hidden assumptions | PASS_WITH_RISK: `lamb_cbl` may be weakly identified or zero-effect; D65 must record this instead of treating it as a numerical nuisance |
| stale context | PASS: D63/D64 reports and BGS source text/YAML are inspected |
| artifact would not answer question | PASS: a report/decision record directly addresses the D65 frontier |

Verdict:

```text
PASS_TO_EXECUTE_D65_REPORT_AND_LAMB_CBL_DECISION
```

## Execution Ladder

| step | action | close condition |
| --- | --- | --- |
| D65-A | source/code/data audit for `lambda_CBL` role and identifiability | audit note states what source proves, what code implements, and what runtime showed |
| D65-B | candidate-family comparison report | D63/D64 compared in one senior-PI-readable artifact |
| D65-C | decision record | recommends finite-family report or exact source-backed `lamb_cbl` next node |
| D65-D | master-program update | D65 closed with exact nonclaims and D66 next frontier if needed |

## Forbidden

- source YAML/data/model edits;
- blind `lamb_cbl` runtime;
- unbounded posterior/MCMC;
- shock extraction/counterfactuals;
- final BGS truth claims;
- pydsge-Dynare equivalence claims without a matching harness;
- overall-goal completion unless final code/doc gates pass.
