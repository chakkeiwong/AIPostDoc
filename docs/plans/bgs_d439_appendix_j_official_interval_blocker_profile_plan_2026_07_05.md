# D439 Appendix J Official-Interval Blocker Profile Plan

Date: 2026-07-05 HKT

Status: `ACTIVE_APPENDIX_J_OFFICIAL_INTERVAL_BLOCKER_PROFILE`

## Phase Objective

Test whether the remaining D438 Appendix J local blockers can be resolved
inside the published Table J.4--J.5 posterior 5--95 percent intervals, or
whether the strict package-local object remains only a partial diagnostic
reconstruction even after using the printed table modes and intervals.

This phase is not an optimizer, not MCMC, not posterior convergence, and not
Tables J.4--J.5 or Figures J.11--J.12 replication.

## Entry Conditions

- D438 official Table J.4--J.5 mode replay is finite for both strict Appendix
  J endpoint hypotheses.
- The best D438 vector is the all-printed-mode vector excluding the labor-mean
  row `mean_l`.
- The 1983Q1--2008Q2 endpoint improves by about `40.99` log units relative to
  the D437 official-`rho_g` center, but leaves one positive diagonal-curvature
  direction: `pac`.
- The 1983Q1--2008Q3 endpoint improves by about `49.90` log units relative to
  the D437 official-`rho_g` center, has clean diagonal curvature and positive
  selected precision, but its selected proposal cloud still improves by about
  `0.743`, led by source-printed directions.

## Required Artifacts

- D439 package-local script.
- Official interval map for tested Table J.4--J.5 rows.
- Endpoint profile tables for the D438 blocker directions.
- Route matrix, node card, phase result, senior-PI readout, and artifact
  manifest.
- Committee report patch and PDF rebuild if Appendix J status changes.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Scientific question | Are the D438 Appendix J blockers removable by moving only within the published Table J.4--J.5 posterior intervals for source-printed parameters? |
| Baseline/comparator | D438 all-printed-mode-without-`mean_l` vector for both strict Appendix J endpoints; official Table J.4--J.5 modes and 5--95 percent intervals. |
| Primary criterion | A blocker direction is interval-resolved only if its best profile point inside the official interval yields a local improvement smaller than `0.5` log units and does not introduce positive diagonal curvature or nonfinite replay at the tested point. |
| Veto diagnostics | Nonfinite replay, ambiguous interval mapping, improvement at interval boundary greater than `0.5`, positive diagonal curvature after applying interval repair, or any posterior/table/figure overclaim. |
| Explanatory diagnostics | Profile lprior/llike/lprob by parameter and endpoint; best interval point; whether best point is at 5%, mean, mode, 95%, or local perturbation; post-profile diagonal/proposal summaries if a repair vector is nominated. |
| Not concluded | No MCMC convergence, no Appendix J posterior mode, no Tables J.4--J.5 replication, no Figures J.11--J.12 replication, no paper-error claim, and no overall BGS completion. |
| Preserving artifact | D439 TSV/JSON outputs, node card, phase result, report diff/PDF if patched. |

## Skeptical Plan Audit

Audit verdict:

```text
D439_PLAN_AUDIT_PASS_APPENDIX_J_INTERVAL_BLOCKER_PROFILE
```

The plan is allowed because it is the closest source-backed delta after D438.
It does not run a blind optimizer. It profiles only parameters that are printed
in Table J.4--J.5 and only over official posterior interval anchors plus small
local probes around the D438 mode.

Risks and controls:

- Endpoint ambiguity remains. Control: evaluate both strict endpoints.
- Profile points are proxy diagnostics, not posterior draws. Control:
  nonclaims are mandatory.
- Credible intervals are marginal posterior summaries, not a joint mode
  support set. Control: classify as source-backed local route evidence only.
- `mean_l` is intentionally excluded because its table row is a demeaning and
  measurement convention risk. Control: record that exclusion in the route
  matrix.

## Work Order

1. Reconstruct the D438 best vectors for both endpoints.
2. Profile the 1983Q1--2008Q2 `pac` direction across its official 5%, mode,
   posterior mean, and 95% anchors plus small local mode perturbations.
3. Profile the 1983Q1--2008Q3 source-printed leading directions:
   `mean_term_spread`, `sig_i`, `rho_z`, `phi_pi`, `sig_w`, `trend`,
   `rho_gz`, `h`, `alpha`, and `rho_g`.
4. If interval profiles nominate a repaired vector for an endpoint, replay it
   and run bounded diagonal/proposal checks.
5. Classify each endpoint as interval-resolved, partial, or true-blocked.

## Allowed

- Package-local scripts, outputs, node cards, manifests, and report patches.
- Bounded pydsge objective evaluations and local finite-difference/proposal
  diagnostics after source-backed interval replay.

## Forbidden

- Source YAML/data/model edits.
- Unbounded optimizer, MCMC, posterior sampling, counterfactuals, or Appendix
  figure/table replication.
- Same-object Appendix J replication claims unless same-object gates pass.

## Stop Conditions

Stop this D439 phase only after both Appendix J endpoints have route rows, or
if a shared setup/source-mapping blocker prevents official interval profiling.
Do not stop the Appendix I--L campaign merely because D439 closes.
