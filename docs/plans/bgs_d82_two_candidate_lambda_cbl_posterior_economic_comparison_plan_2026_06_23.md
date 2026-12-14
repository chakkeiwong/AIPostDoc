# BGS D82 Two-Candidate `lambda_CBL` Posterior And Economic Comparison Plan

Date: 2026-06-23

Status: authorized and executing after user D82 prompt on 2026-06-23.

## Objective

Compare two restricted BGS liquidity-effect candidates only after D81's blockers
2-6 have been narrowed:

```text
Candidate A: lambda_CBL=0
Candidate B: lambda_CBL=0.149
```

The goal is not to defend the current D75-D candidate by inertia. The goal is a
fair posterior and economic comparison between the paper's zero-effect limit and
the low positive paper-posterior anchor.

## Entry Conditions

| condition | status |
| --- | --- |
| D75-D finite/PD restricted candidate | satisfied by D75-D |
| D76 restricted pydsge mapping/objective certificate | satisfied |
| D77 MH200 mechanics smoke | satisfied, not convergence |
| D80 active `lamb_cbl` rank-aware diagnosis | satisfied |
| D81 blockers 2-6 ledger | satisfied with exact remaining work |
| posterior/MCMC budget | authorized for bounded symmetric D82 diagnostics |
| shock/counterfactual runtime | not authorized until posterior gate passes and exact targets are named |

## Evidence Contract

| field | contract |
| --- | --- |
| question | Which restricted liquidity-effect candidate, `lambda_CBL=0` or `lambda_CBL=0.149`, is better supported once both are run through symmetric code, posterior, and economic diagnostics? |
| comparator | Candidate A and Candidate B, built package-locally from the same D75-D/D76/D77 infrastructure |
| primary criterion | posterior diagnostic validity for each candidate, followed by predeclared economic comparison if posterior gates pass |
| veto diagnostics | parser/runtime failure, nonfinite mode/covariance without justified alternative, chain nonfinite values, failed convergence diagnostics, asymmetric fixed-row/data/observable treatment without prior justification |
| explanatory diagnostics | objective residuals, acceptance rates, trace behavior, posterior summaries, sensitivity to prior/objective convention, economic moments/IRFs after posterior gate |
| what will not be concluded | no full 54-row BGS truth, no active `lamb_cbl` estimation repair, no QE/CBL headline unless target-specific economic gates pass |
| preserving artifact | D82 package under the BGS foundation corpus plus final D82 senior-PI report |

## Skeptical Plan Audit

| risk | audit verdict |
| --- | --- |
| wrong baseline | D75-D/D76/D77 is the accepted runnable restricted infrastructure; D82 must add a matched `lambda_CBL=0` variant rather than only rerunning `0.149`. |
| proxy metrics as promotion criteria | MH mechanics, no-MCMC objectives, and profile logs can nominate candidates only; posterior/economic claims require the declared gates. |
| unfair comparison | both candidates must use matched data, observables, measurement covariance, fixed-row policy, runtime budget, and diagnostics. |
| hidden assumptions | eight non-`lamb_cbl` fixed rows from D81 remain restrictions and must be reported as such. |
| stale context | D82 must cite D75-D/D76/D77/D80/D81, not older D63/D64 controls alone. |
| misleading artifacts | D80 profile variants with return code `-11` are sensitivity evidence only, not runnable gates. |
| source/code ambiguity | The paper says `lambda_CBL=0` means liquidity injections have no effect, but the current YAML/Dynare formula for `NU_CBL` includes an `OM*R` term. D82 must first test the mechanical current-code `lamb_cbl=0` candidate, and must not silently equate it with a paper-zero-effect model. |

Verdict:

```text
D82_PLAN_AUDITED_AUTHORIZED_FOR_BOUNDED_SYMMETRIC_RUNTIME
```

## Execution Ladder

1. Create D82 package and run manifest.
2. Build package-local `lambda_CBL=0` and `lambda_CBL=0.149` candidates with
   symmetric D81 fixed-row policy.
3. Run parser/no-MCMC/mode/covariance checks for both candidates.
4. If both pass the code gate, run the authorized posterior chain ladder for
   both candidates with identical seeds/budgets where possible.
5. Compute posterior diagnostics: finite chains, acceptance behavior,
   split-chain diagnostics, R-hat/ESS or documented equivalent, trace summaries,
   and mode/covariance sanity.
6. If posterior gates pass, predefine and run economic analysis targets:
   selected BGS figures/tables/moments, shock definitions, comparison metrics,
   and nonclaim boundaries. If the posterior gate does not pass, limit economic
   discussion to source/code mechanical implications and explicit nonclaims.
7. Write a senior-PI-readable report separating numerical feasibility,
   posterior evidence, economic interpretation, and remaining nonclaims.

## Forbidden

- Source YAML/data/model edits.
- Branch deletion.
- Blind optimizer branching without source/code rationale.
- Unbounded posterior/MCMC.
- Shock/counterfactual runtime before posterior gates pass.
- Treating D80 profile `-11` artifacts as runnable evidence.
- Final BGS truth or QE/CBL headline claims unless the declared D82 gates pass.

## Close Conditions

Close with one of:

```text
D82_TWO_CANDIDATE_COMPARISON_ACCEPTED_WITH_LIMITS
D82_TWO_CANDIDATE_COMPARISON_BLOCKED_WITH_EXACT_REMAINING_WORK
D82_POSTERIOR_GATE_FAILED_NO_ECONOMIC_ANALYSIS
D82_REQUIRES_SENIOR_PI_INTERVENTION
```
