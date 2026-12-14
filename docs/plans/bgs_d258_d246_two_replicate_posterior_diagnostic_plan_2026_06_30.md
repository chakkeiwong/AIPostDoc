# BGS D258 D246 Two-Replicate Posterior Diagnostic Plan

Date: 2026-06-30

## Objective

Run the first budgeted D246 posterior diagnostic after the D257 mechanics
smoke. D258 should produce two independent D246 posterior replicates under a
declared runtime budget, then evaluate finite movement, acceptance,
log-probability neighborhood, rough tau, and watched-parameter spread.

This is a diagnostic posterior protocol, not publication-grade posterior
convergence or economic interpretation unless the stated gates pass.

## Skeptical Plan Audit

| risk | audit result |
| --- | --- |
| under-budgeted long run | PASS: D257 shows 96 steps took about 703 seconds; D258 must be budgeted before launch. |
| smoke treated as convergence | PASS: D257 only nominates D258; D258 requires independent replicates and gates. |
| wrong surface | PASS: D258 must reuse the D257 D246 setup, not D132/D136 limited-B16 chains. |
| unbounded MCMC | PASS: fixed walkers/steps/seeds/processes and wall-time stop are required. |
| no stopping rule | PASS: stop on nonfinite log probabilities, no accepted moves, acceptance below floor, or budget frontier. |
| final report overclaim | PASS: D258 can at most support restricted D246 posterior diagnostics; exact OBC, effect-size, regeneration, and final-BGS remain separate blockers. |

Audit verdict: D258 is ready to launch only under an explicit runtime budget.

## Evidence Contract

| field | contract |
| --- | --- |
| scientific question | Do two independent D246 posterior replicates show finite, moving, same-neighborhood posterior mechanics strong enough to support a restricted D246 committee report? |
| baseline/comparator | D257 smoke: acceptance `0.2303`, finite log probabilities, 96 steps, rough tau about `21` to `28`, but no replicate evidence. |
| primary criterion | Two independent replicates; finite log probabilities; acceptance >= `0.05`; best log-probability spread <= `10`; watched median spread <= `2.5` pooled standard deviations; rough tau reportable if the budget permits. |
| veto diagnostics | nonfinite log probabilities, no accepted moves, acceptance below floor, artifact overwrite ambiguity, source YAML/data/model edit, or budget exhaustion before interpretable replicates. |
| explanatory diagnostics | HDF backends, replicate summaries, parameter summaries, watched spread table, runtime cost, nonclaim boundary. |
| nonclaims | no final full-BGS, no exact OBC, no QE/CBL effect-size validation, no independent regeneration closure, no paper-error accusation, no committee-ready final report by D258 alone. |
| preserving artifact | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d258_d246_two_replicate_posterior_diagnostic_2026_06_30/` |

## Recommended Launch

Because D257 cost about twelve minutes for 96 steps with 96 walkers and two
processes, the next launch should be a timed worker block. A conservative first
diagnostic is:

```text
two seeds: 25801, 25802
walkers: 96
steps per seed: 384 to 768, depending on approved wall-time budget
processes: 2 or 4 after a short timing check
```

At the observed D257 cost, `384` steps per seed with two processes may take
about 90 minutes for two seeds. `768` steps per seed may take about 3 hours.
These are diagnostics, not convergence runs.

## Closure Rule

D258 closes as one of:

- `D258_D246_TWO_REPLICATE_POSTERIOR_DIAGNOSTIC_SUPPORT_WITH_LIMITS`;
- `D258_D246_POSTERIOR_DIAGNOSTIC_RUNTIME_UNDERBUDGETED`;
- `D258_D246_POSTERIOR_DIAGNOSTIC_BLOCKED_BY_COHERENCE`;
- `D258_BLOCKED_MISSING_REQUIRED_INPUTS`;
- `D258_OVERCLAIM_VETO_FAILED`.

## Execution Result

D258 was executed on 2026-06-30 with two independent seeds:

```text
walkers: 96
steps per seed: 384
seeds: 25801, 25802
processes: 2
runtime: about 4319 seconds
```

Verdict:

```text
D258_D246_TWO_REPLICATE_POSTERIOR_DIAGNOSTIC_SUPPORT_WITH_LIMITS
```

Key results:

| diagnostic | seed 25801 | seed 25802 |
| --- | ---: | ---: |
| active steps | `384` | `384` |
| acceptance fraction | `0.20361328125` | `0.2020941840277778` |
| accepted moves | `7506` | `7450` |
| log probabilities finite | `true` | `true` |
| best log posterior | `-972.3403608458352` | `-971.8653951795792` |
| rough tau max | `111.2618855099463` | `116.9809825171066` |
| minimum steps over 50 tau | `0.0690263333647482` | `0.0656516968377909` |

Gate decision:

| check | result |
| --- | --- |
| finite and moving | pass |
| acceptance floor >= `0.05` | pass |
| best log-probability spread <= `10` | pass: `0.47496566625602554` |
| watched-parameter median spread <= `2.5` pooled SD | pass: max `0.34415708107809184` |

Interpretation: D258 supports the restricted D246 posterior-diagnostic lane.
It does not establish publication-grade convergence because the rough tau
diagnostic still shows the chains are short relative to `50 * tau`. It also
does not close exact OBC, QE/CBL effect-size validation, independent
regeneration, final full-BGS, or committee-ready report gates by itself.

Artifacts:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d258_d246_two_replicate_posterior_diagnostic_2026_06_30/run/d258_d246_two_replicate_posterior_diagnostic_result.json
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d258_d246_two_replicate_posterior_diagnostic_2026_06_30/run/d258_replicate_summary.tsv
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d258_d246_two_replicate_posterior_diagnostic_2026_06_30/run/d258_watched_parameter_spread.tsv
```
