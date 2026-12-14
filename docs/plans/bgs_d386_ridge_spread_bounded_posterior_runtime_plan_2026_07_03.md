# BGS D386 Ridge-Spread Bounded Posterior Runtime Plan

Date: 2026-07-03 HKT

## Objective

Continue the BGS committee-submission work after D385. D385 showed that the
existing D282 short chains do not collapse along the D384 ridge, but it still
only supports a restricted posterior-mechanics claim. D386 runs a bounded,
ridge-aware posterior diagnostic by deliberately initializing short chains at
separated locations along the D384 theta/sig_i/sig_r ridge and testing whether
they collapse toward a common posterior region or remain separated with
comparable posterior values.

D386 is not publication-grade MCMC. It is a bounded discriminating runtime for
the posterior/synthetic blocker.

## Evidence Contract

| field | contract |
| --- | --- |
| scientific question | When chains start at separated points along the D384 ridge, do they mix/collapse toward the same ridge location, or does the posterior preserve a weakly identified ridge with comparable high-probability regions? |
| baseline/comparator | D282 existing two-replicate chains, D383 nonidentification certificate, D384 ridge protocol, D385 existing-chain ridge diagnostic. |
| primary criterion | A stronger restricted posterior claim requires finite moving chains from at least two ridge-offset starts, acceptable short-run acceptance, ridge-coordinate medians that move toward each other, no high-probability concentration on explored ridge edges, and comparable or improving posterior values without chain-specific pathologies. |
| veto diagnostics | Missing D279/D281/D384 inputs; nonfinite ridge-offset starts; zero accepted moves; acceptance below 0.03; rough split R-hat for ridge > 1.3; ridge-offset final medians remain separated by more than 1.5 pooled SD with comparable top log posterior; high-probability edge share > 0.35; any final convergence or full-BGS claim. |
| explanatory diagnostics | Ridge-coordinate quantiles by start, starting and ending ridge medians, log posterior top values, orthogonal norm, lambda_CBL boundary behavior, D302 box/edge behavior, acceptance fractions. |
| not concluded | No publication-grade posterior convergence, no final full-BGS surface authority, no exact OBC/effect-size validation, no Appendix I--L replication closure, no paper-error claim. |
| artifact | D386 package under `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d386_ridge_spread_bounded_posterior_runtime_2026_07_03/`. |

## Default And Assumption Audit

| default | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| D384 ridge basis | D384 protocol and D385 diagnostic | It is the coordinate the posterior blocker requires us to monitor. | Wrong direction gives irrelevant runtime. | Require D384 basis and record hash. | reviewed default |
| Ridge starts at approximately negative, zero, and positive offsets | D385 ridge quantiles and D302 grid support | Tests whether separated ridge regions collapse under runtime. | Offset too large may create nonfinite starts; too small may be uninformative. | Evaluate start log posterior before sampling. | hypothesis with diagnostic |
| Short ensemble chains | Bounded debugging protocol | Enough to discriminate collapse vs obvious separation without unbounded MCMC. | Too short for final convergence. | Label as bounded diagnostic and preserve nonclaims. | diagnostic-only |
| Existing active-lambda package-local model | D279-D285/D296 parity chain | Keeps the same surface of record. | If the surface is wrong, D386 only diagnoses that surface. | Do not revise surface in D386. | baseline |

## Skeptical Plan Audit

| risk | response |
| --- | --- |
| Unbounded posterior drift | PASS: D386 uses fixed small walkers/steps and at most three ridge-offset starts. |
| Proxy convergence promoted to final claim | PASS: rough diagnostics can strengthen or block only restricted posterior mechanics, not publication-grade posterior convergence. |
| Blind optimizer branching | PASS: no optimizer or new mode search is run; starts are source-backed by D384/D385 ridge evidence. |
| Wrong surface | PASS: D386 stays on the active-lambda surface and records that this is not full-BGS authority. |
| Stop too early again | PASS: D386 must close with remaining blockers and next frontier; it cannot mark the overall BGS project complete. |

Verdict:

```text
D386_PLAN_AUDIT_PASS_RIDGE_SPREAD_BOUNDED_RUNTIME
```

## Runtime Bounds

Default runtime:

```text
walkers: 96
steps: 96
ridge starts: negative, zero, positive
processes: 2
```

This is allowed to take substantial runtime, but it remains bounded. If a start
is nonfinite, reduce the offset once and record the repair; do not launch blind
mode search or unbounded MCMC.

Runtime-efficiency repair:

If the default `96w96s_2p` launch remains at backend iteration `0` after a
material wait, treat it as a runtime-efficiency failure rather than a scientific
failure. Record the stalled backend state, then rerun a smaller smoke ladder
that preserves the D386 scientific question:

```text
walkers: 92
steps: 16-32
processes: 1 or 2
ridge starts: negative, zero, positive
```

The smaller ladder may only produce a preliminary ridge-spread diagnostic. It
cannot strengthen claims beyond the explicit bounded-smoke evidence, but it can
tell us whether D386 is runnable and which ridge-start direction is problematic.

## Work Order

1. Load D279/D281 active-lambda model setup, D384 ridge basis, and D302 center.
2. Build ridge-offset starts in theta/sig_i/sig_r fractional coordinates.
3. Evaluate start log posterior; repair offset once if needed.
4. Run bounded short chains from each finite ridge start.
5. Summarize ridge coordinate, orthogonal norm, lambda_CBL, acceptance, and top
   log posterior behavior.
6. Close with one of the allowed labels and update the remaining blocker ledger.

## Closure Labels

Allowed:

```text
D386_RIDGE_SPREAD_RUNTIME_SUPPORTS_RESTRICTED_POSTERIOR_WITH_LIMITS
D386_RIDGE_SPREAD_RUNTIME_SUPPORTS_LIVE_RIDGE_BLOCKER
D386_RIDGE_SPREAD_RUNTIME_BLOCKED_BY_NONFINITE_STARTS
D386_RIDGE_SPREAD_RUNTIME_BLOCKED_BY_RUNTIME_FAILURE
```

Forbidden:

```text
POSTERIOR_CONVERGENCE_CLAIM
FINAL_BGS_SURFACE_AUTHORITY
OVERALL_BGS_GOAL_COMPLETE
```
