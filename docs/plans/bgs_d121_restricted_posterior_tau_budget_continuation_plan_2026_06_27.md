# BGS D121 Restricted Posterior Tau-Budget Continuation Plan

Date: 2026-06-27

Protocol: `SUPERVISED_TIMED_WORKER_EXECUTION_PROTOCOL`

## Phase Objective

D121 continues from D119. D119 showed that the restricted fixed-low-`lamb_cbl`
posterior lane is finite, moving, acceptance-healthy, replicate-compatible, and
log-probability-neighborhood compatible, but it failed the predeclared
integrated-time report gate. D121 treats this as a posterior diagnostic
budget/mixing problem, not as source-model evidence.

The objective is to decide the next same-lane posterior action that can
materially advance final code/report readiness: extend the DIME budget, run a
bounded method-backed mixing probe, or honestly close the restricted posterior
lane as under-budgeted for the current meeting window.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Given D119's tau-budget failure and coherence passes, what bounded same-lane action can make the restricted fixed-low-`lamb_cbl` posterior diagnostic reportable? |
| baseline/comparator | D119 two independent `64 x 2048 x 45` DIME backends and D117/D118 diagnostic contract. |
| primary criterion | A D121 action is allowed only if it can plausibly change the tau/report decision: forecasted step budget reaches the `0.50` report threshold, or a method probe is explicitly aimed at reducing tau while preserving finite/movement, acceptance, replicate compatibility, and log-probability neighborhood checks. |
| veto diagnostics | source YAML/data/model edits, active `lamb_cbl` ordinary-main-lane restoration, unbounded MCMC, artifact overwrite ambiguity, old walker-wise R-hat promotion, or treating D121 as final BGS truth. |
| explanatory diagnostics | prefix/window tau evolution, worst-parameter tau identity, acceptance history, log-probability stability, watched-spread stability, forecasted runtime, and method-probe acceptance. |
| not concluded | No posterior validity, final BGS code/doc, active `lamb_cbl` repair, full-54 BGS truth, shock extraction, counterfactual readiness, QE/CBL headline replication, or unique BGS truth unless separate final gates pass. |
| preserving artifact | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d121_restricted_posterior_tau_budget_continuation_2026_06_27/` |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D121 starts from D119's completed backends and decision booleans. |
| proxy metric promoted | PASS: tau is the predeclared D119 report gate; it is still not proof of final posterior validity. |
| too-short rerun | PASS: D121 begins with a backend forecast before launching additional MCMC. |
| source-model drift | PASS: D119 gave no source-equation failure; D121 forbids source YAML/data/model edits. |
| active `lamb_cbl` overclaim | PASS: active `lamb_cbl` remains separate after D120. |
| missing stop condition | PASS: if the forecast says the needed budget is outside the remaining window, D121 closes as under-budgeted rather than running a doomed ladder. |

Audit verdict:

```text
D121_PLAN_AUDITED_TAU_BUDGET_CONTINUATION_WITH_FORECAST_GATE
```

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| fixed-low restricted lane | D118/D119 | only main lane currently source/method justified | overclaimed as full BGS | nonclaims in every artifact | reviewed baseline |
| D119 rough tau estimator | D117/D119 scripts | same estimator defines failed gate | noisy for short chains | prefix/window tau forecast | reviewed diagnostic |
| report threshold `nsteps/(50*tau) >= 0.50` | D119 evidence contract | predeclared restricted-report gate | may be conservative | D121 can report under-budgeted with limits | reviewed threshold |
| method repair only after forecast | D119 blocker type | avoids blind sampler branching | could miss a source bug | source/model edits remain forbidden unless new evidence appears | reviewed guard |

## Work Order

1. Create package-local D121 backend forecast script.
2. Run D121-A1: read D119 HDF backends and summarize prefix/window tau evolution,
   worst parameters, acceptance/log-probability stability, and step budget needed
   for reportable/strong thresholds.
3. If A1 nominates a fresh 8192-step run, launch D121-A2 as a package-local
   first fresh `64 x 8192` restricted-lane replicate. This is a serious runtime
   node, but by itself it is only a first long replicate; it cannot certify the
   two-replicate restricted report gate unless followed by a second independent
   long replicate or an accepted alternative evidence contract.
4. If A1 says the needed continuation is outside the window, close D121 as
   under-budgeted and write the exact next runtime budget needed.
5. If A1 identifies a method-specific bottleneck rather than simple length,
   run a small bounded method-backed mixing probe only if it has a stated
   mechanism for lowering tau and preserves D119 nonclaims.

## D121-A2 Fresh 8192 Replicate Contract

| field | contract |
| --- | --- |
| question | Does one fresh `64 x 8192` restricted fixed-low-`lamb_cbl` DIME replicate achieve the D119 reportable tau threshold while preserving D119 coherence gates? |
| baseline | D119 two `64 x 2048` replicates and D121-A1 forecast of maximum reportable total steps `7520`. |
| primary criterion | finite/moving, acceptance at least `0.05`, minimum `nsteps/(50*tau) >= 0.50`, and no severe log-probability pathology. |
| continuation criterion | If A2 passes, run a second independent `64 x 8192` replicate before any two-replicate restricted-candidate report gate claim. |
| veto | source edits, active `lamb_cbl` restoration, treating one long replicate as posterior validity, or overwriting D119 artifacts. |

## Close Conditions

```text
D121_RESTRICTED_POSTERIOR_CONTINUATION_NOMINATED_WITH_BUDGET
D121_RESTRICTED_POSTERIOR_MIXING_REPAIR_NOMINATED_WITH_MECHANISM
D121_RESTRICTED_POSTERIOR_UNDERBUDGETED_FOR_REPORT_GATE
D121_RESTRICTED_POSTERIOR_RUNTIME_BLOCKED_WITH_EXACT_REASON
```

D121 is not overall BGS completion unless both final code and final document
gates pass.
