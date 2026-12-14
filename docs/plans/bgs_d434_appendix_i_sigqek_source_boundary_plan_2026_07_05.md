# D434 Appendix I Sigma-QE-K Source Boundary Plan

Date: 2026-07-05 HKT

Status: `ACTIVE_APPENDIX_I_LANE_CONTINUATION`

## Phase Objective

D433 leaves Appendix I near a local frontier but still improving in
`sig_qe_k`. D434 asks whether that remaining gain is a legitimate move inside
the official Appendix I posterior interval for \(\sigma_{qek}\), or whether
the package-local surface keeps pushing beyond the published interval and
should be certified as an Appendix I source-surface tension.

## Entry Conditions

- D433 produced a finite Appendix I candidate with
  `lprob=-634.7046758707371`.
- D433 final cloud is fully finite but has best remaining gain
  `0.8233114269074804`, led by `sig_qe_k:plus`.
- Official Appendix I Table I.3 reports \(\sigma_{qek}\) posterior mode
  `0.125`, mean `0.128`, and 95 percent endpoint `0.162`.
- D433 current `sig_qe_k` is `0.15936270591999993`, already close to the
  published 95 percent endpoint.

## Required Artifacts

- D434 source-boundary script.
- D434 \(\sigma_{qek}\) profile table.
- D434 bounded optional closure-candidate file if the source-boundary move is
  finite and useful.
- D434 route matrix, node card, phase result, and senior-PI readout.
- Committee-report patch and PDF rebuild if the Appendix I status changes.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Does the D433 residual `sig_qe_k` pressure close within the official Appendix I \(\sigma_{qek}\) posterior interval, or does it push outside the source interval? |
| Baseline/comparator | D433 candidate; official Appendix I Table I.3 mode `0.125`, mean `0.128`, 95 percent endpoint `0.162`. |
| Primary criterion | If the best finite source-interval value is inside `[0.089, 0.162]` and final cloud best gain falls below `0.5`, nominate a covariance-frontier preflight. If objective keeps increasing beyond `0.162`, classify source-surface tension and preserve posterior/output blocker. |
| Veto diagnostics | Nonfinite D433 replay; parameter mismatch; profile values outside prior bounds without explicit outside-source label; unbounded optimizer; MCMC/covariance/output claims. |
| Explanatory diagnostics | Profile lprior/llike/lprob, gain vs D433, local one-step gains at selected values, whether the maximum is inside or outside the official interval. |
| Not concluded | No Appendix I posterior mode, covariance, MCMC, Tables I.2--I.3, Figures I.9--I.10, paper-error claim, final BGS truth claim, or committee-submission completion. |
| Preserving artifact | D434 TSV/JSON result plus node card and phase result. |

## Skeptical Plan Audit

This is a source-boundary test, not generic continuation. The plan is allowed
because it directly checks whether the single remaining D433 direction is
compatible with the official Appendix I posterior interval. It is forbidden to
call the best profile point a posterior mode unless a separate covariance and
posterior-output route exists.

Audit verdict:

```text
D434_PLAN_AUDIT_PASS_SIGQEK_SOURCE_BOUNDARY
```

## Work Order

1. Load the D433 Appendix I candidate and D309 Appendix I setup.
2. Replay D433.
3. Evaluate \(\sigma_{qek}\) at official mode, mean, D433 value, 95 percent
   endpoint, and bounded just-outside values.
4. For the best finite inside-source value and best finite overall value, run a
   full bounded final cloud.
5. Classify Appendix I as covariance-frontier nominated, improved but still
   blocked, or source-surface tension.
6. Patch the committee report if the status changes.

## Allowed

- Package-local scripts, outputs, manifests, and candidate records.
- Bounded pydsge likelihood/prior/objective evaluations.
- Bounded deterministic local-cloud diagnostics.

## Forbidden

- Source YAML/data/model edits.
- Unbounded optimizer, posterior, MCMC, covariance, counterfactual, or
  Appendix-output replication.
- Appendix I same-object replication claims.

## Exact Handoff Conditions

D434 closes with one of:

- `appendix_i_sigqek_source_interval_frontier_nominated`;
- `appendix_i_sigqek_source_surface_tension`;
- `appendix_i_sigqek_improved_but_posterior_output_blocked`;
- `appendix_i_sigqek_runtime_blocked`.

## Stop Conditions

Stop after the planned source-boundary profile and local-cloud diagnostics are
complete, or a shared setup blocker prevents D433 replay.
