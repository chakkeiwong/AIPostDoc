# BGS D257 D246 Posterior Mechanics Preflight Plan

Date: 2026-06-30

## Objective

Run the first bounded posterior-mechanics preflight for the D246 paper-shadow
candidate after D256. D257 tests whether D246 can support finite posterior
sampling mechanics around its own mode point before any long posterior
diagnostic is launched.

This is not posterior convergence, not an economic posterior interpretation,
not final BGS, and not a committee-ready report.

## Skeptical Plan Audit

| risk | audit result |
| --- | --- |
| reusing wrong posterior surface | PASS: D257 uses D246 setup and D246 mode, not D132/D136 limited-B16 chains. |
| unbounded MCMC | PASS: default rung is a tiny mechanics smoke with bounded walkers/steps/processes. |
| proposal mismatch | PASS: D257 starts near D246 raw mode and records finite-start construction; no imported B16 backend center. |
| emcee walker count | REPAIRED: first smoke with `32` walkers failed because red-blue moves require at least twice the `45`-dimensional parameter count; default walkers increased to `96`. |
| treating smoke as posterior evidence | PASS: D257 can only nominate a longer D246 posterior protocol. |
| source edits | PASS: package-local read/evaluation only; no source YAML/data/model edits. |
| stop condition | PASS: stop on setup failure, missing D246 inputs, nonfinite starts, no accepted moves, or low acceptance. |

Audit verdict: proceed.

## Evidence Contract

| field | contract |
| --- | --- |
| scientific question | Can the D246 paper-shadow surface support bounded posterior sampling mechanics around its own mode point? |
| baseline/comparator | D256 says D246 posterior evidence is open; D132/D136 limited-B16 chains are non-transferable. |
| primary criterion | Setup finite, raw mode finite, finite walker starts, log probabilities finite, at least one accepted move, and acceptance fraction above `0.02` in the tiny smoke. |
| veto diagnostics | D246 setup failure, prior dimension mismatch, no finite starts, nonfinite log probability, no accepted moves, or source-file edits. |
| explanatory diagnostics | acceptance fraction, log-probability range, HDF backend, parameter summaries, rough tau if meaningful. |
| nonclaims | no convergence, no posterior moments, no final D246 posterior evidence, no final BGS, no exact OBC, no effect-size validation, no regeneration closure, no committee-ready final report. |
| preserving artifact | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d257_d246_posterior_mechanics_preflight_2026_06_30/` |

## Closure Rule

D257 closes as one of:

- `D257_D246_POSTERIOR_MECHANICS_SMOKE_PASS_LONG_PROTOCOL_NOMINATED`;
- `D257_D246_POSTERIOR_MECHANICS_SMOKE_BLOCKED`;
- `D257_BLOCKED_MISSING_REQUIRED_INPUTS`;
- `D257_OVERCLAIM_VETO_FAILED`.
