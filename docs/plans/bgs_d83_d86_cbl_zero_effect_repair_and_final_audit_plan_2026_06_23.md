# BGS D83-D86 CBL Zero-Effect Repair And Final Audit Plan

Date: 2026-06-23

Status: authorized by user as a max 6-hour supervised goal-targeted debugging
run. This plan is the required pre-runtime evidence contract and skeptical plan
audit for D83-D86.

## Objective

Work backward from the final BGS code/report endpoint after D82:

```text
final endpoint = a runnable package-local BGS code candidate plus senior-PI-readable
audited report, or an exact resolved/blocked report with source-backed blockers.
```

D82 blocked because the current-code `lambda_CBL=0` candidate is not runnable
and does not obviously implement the BGS paper's statement that liquidity
injections have no effect when `lambda_CBL=0`. D83-D86 must first resolve that
source/code interpretation before any further posterior or economic comparison.

## Entry Conditions

| condition | status |
| --- | --- |
| D75-D restricted candidate | satisfied; 45-row fixed-low `lamb_cbl=0.149` candidate finite/PD |
| D76 restricted pydsge mapping/objective bridge | satisfied with small likelihood residual and known prior/objective residual |
| D77 MH mechanics | satisfied as finite mechanics only, not convergence |
| D80 active `lamb_cbl` rank-aware diagnosis | satisfied; active row is nonfinite and not SVD-repairable |
| D81 blockers 2-6 | narrowed; posterior/economic analysis deferred |
| D82 two-candidate comparison | blocked at code/mode/covariance gate |
| D83 source/code repair need | active; current-code zero leaves a residual `NU_CBL` channel |

## Evidence Contract

| field | contract |
| --- | --- |
| question | What is the source-backed interpretation of the BGS `lambda_CBL=0` zero-effect claim, and can it be represented by a runnable package-local variant comparable to the D75-D `0.149` candidate? |
| baseline/comparator | D75-D/D76/D77 fixed-low `lamb_cbl=0.149` restricted candidate and D82 current-code `lamb_cbl=0` failed candidate |
| primary pass criterion | a source/code derivation identifies a concrete CBL delta, and any built package-local variant clears parser plus finite/PD mode/covariance or a clearly justified alternative runnable gate |
| veto diagnostics | no source/code rationale for a variant; parser failure; no mode artifact; nonfinite mode or covariance without predeclared alternative; changing source YAML/data/model files; asymmetry that prevents fair comparison |
| explanatory diagnostics | printed initial objective, Laplace log data density, objective residual, matched-H replay, short finite-chain mechanics, source/code coefficient tables |
| what will not be concluded | no final BGS truth, no full 54-row BGS, no posterior convergence, no shock/counterfactual or QE headline, no economic comparison unless posterior gates pass |
| preserving artifact | D83-D86 package under the BGS foundation corpus plus final report/PDF, node cards, runtime summaries, and master-program row |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | promotion status |
| --- | --- | --- | --- | --- | --- |
| D75-D as code baseline | D75-D/D76/D77 accepted restricted infrastructure | closest runnable restricted candidate with pydsge mapping and matched-H bridge | inherited restrictions hide the true BGS model | keep all D81 fixed-row restrictions explicit | baseline |
| `0.149` as positive anchor | BGS reported low posterior estimate and D75-D fixed-low success | current best runnable liquidity-effect candidate | could be a local repair rather than paper truth | compare against source-backed zero variants only | baseline/comparator |
| current-code zero | D82 mechanical `lamb_cbl=0` | necessary negative control | may not equal paper-zero-effect because `NU_CBL` remains | derive total CBL coefficients | rejected candidate unless repaired |
| paper-zero-effect variants | BGS prose plus appendix equations | required to test the claim fairly | may over-edit model if source does not justify the delta | node-card each variant and forbid blind posterior work | hypothesis |
| matched-H/`lik_init=1` replay | D73-D76 bridge | useful objective-accounting diagnostic | not exact implementation equivalence | report as explanatory only | reviewed diagnostic |

## Skeptical Plan Audit

| risk | audit verdict |
| --- | --- |
| wrong baseline | The live baseline is not the original source YAML alone; it is D75-D/D76/D77, because that is the closest runnable restricted reconstruction. The source YAML/paper still control CBL deltas. |
| proxy metric overclaiming | Mode, replay, and MH mechanics can only clear code/mechanics gates. Posterior/economic claims require separate convergence gates. |
| missing stop conditions | Runtime stops if no source-backed variant exists, if all variants fail parser/mode gates, or if a senior-PI boundary is reached. Otherwise safe nodes continue inside the authorized window. |
| unfair comparison | Any zero candidate must inherit the same D81 fixed rows, data, observables, measurement covariance, and D75-D infrastructure unless a source/code reason is recorded. |
| stale context | D83-D86 cites D75-D through D82 and does not treat D74 as the final current endpoint. |
| hidden source assumption | The paper has two CBL mechanisms: contemporaneous incentive relaxation and lagged cashflow/funding-cost support. D83 must separate these before writing code. |
| artifact not answering question | A variant that merely optimizes without proving the CBL coefficient change is not allowed to count. |

Verdict:

```text
D83_D86_PLAN_AUDITED_AUTHORIZED_FOR_SOURCE_BACKED_VARIANT_DIAGNOSTICS
```

## Hypothesis Nodes

| node | interpretation | source/code delta allowed before runtime |
| --- | --- | --- |
| H1 current-code zero | set `lamb_cbl=0` only | already tested in D82; rerun only as negative control |
| H2 total incentive zero | paper-zero-effect means the contemporaneous incentive coefficient `(lamb_cbl+NU_CBL)` is zero when `lambda_CBL=0` | set `lamb_cbl=0` and set `NU_CBL=0`, preserving CBL observable/process and lagged cashflow |
| H3 full structural zero | zero-effect means no CBL effect on bank equilibrium dynamics | set `lamb_cbl=0`, `NU_CBL=0`, and remove both contemporaneous incentive term and lagged net-worth cashflow term while preserving CBL measurement/process |
| H4 paper/prose overstatement | appendix/code imply CBL can still affect net worth when `lambda_CBL=0`; the prose is inaccurate or only refers to the incentive-channel parameter | no repair variant promoted; document source inconsistency |
| H5 `NU_CBL` formula typo/sign/definition issue | the formula should depend on `lamb_cbl` but not the independent `OM*R` term for a zero-effect limit | derive a revised `NU_CBL` formula only if the appendix algebra supports it |

## Execution Ladder

1. Create D83-D86 package, run manifest, node cards, and derivation note.
2. Extract source/code evidence for bank balance sheet, incentive constraint,
   liquidity value function, CBL law of motion, linearized FOC, CBL net worth,
   and zero-effect prose.
3. Derive the implemented CBL coefficients:
   - contemporaneous incentive coefficient: `lamb_cbl + NU_CBL`;
   - lagged net-worth cashflow coefficient: `(R - RCBL) / Y`;
   - measurement/process channel: `CBL = cbl`, `cbl = rho_cbl*cbl(-1)+e_cbl`.
4. Decide which hypothesis nodes are source-backed enough to run.
5. Build package-local variants only from D75-D/D76/D77/D82 infrastructure.
6. Run bounded parser and mode/covariance diagnostics.
7. If a zero-effect variant clears the code gate, run matched-H replay and a
   short symmetric mechanics diagnostic. Do not run long posterior unless both
   candidates pass comparable code gates and the D83 report explicitly promotes
   the candidate to the posterior frontier.
8. Write a final D83-D86 report and PDF with exact code paths, derivation,
   candidate table, blockers, and nonclaims.
9. Patch the master program with the D83-D86 result.

## Allowed

- Package-local copies, variants, scripts, manifests, node cards, and reports.
- Bounded Dynare/pydsge diagnostics after source/code rationale exists.
- Claude read-only review if a material plan or derivation ambiguity remains.
- Local PDF compilation for the final report.

## Forbidden

- Source YAML/data/model edits.
- Branch deletion.
- Blind optimizer branching without source/code repair rationale.
- Unbounded posterior/MCMC.
- Shock extraction or counterfactual runtime.
- Final BGS truth, full 54-row, QE headline, or economic claims unless the
  declared final code/posterior/economic gates pass.
- Calling a resolved/blocked D83-D86 phase report "overall project complete".

## Close Conditions

Close with exactly one of:

```text
D83_D86_FINAL_CODE_AND_REPORT_CANDIDATE_ACCEPTED_WITH_LIMITS
D83_D86_ZERO_EFFECT_VARIANT_CODE_GATE_BLOCKED
D83_D86_SOURCE_CODE_INCONSISTENCY_DOCUMENTED_NO_RUNNABLE_ZERO
D83_D86_POSTERIOR_FRONTIER_READY_BUT_NOT_RUN
D83_D86_REQUIRES_SENIOR_PI_INTERVENTION
```

The D83-D86 close can be a project-level completion only if final code,
posterior/economic, and report gates pass. Otherwise it is a phase close.
