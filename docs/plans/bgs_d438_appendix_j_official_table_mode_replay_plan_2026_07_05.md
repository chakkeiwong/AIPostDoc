# D438 Appendix J Official Table-Mode Replay Plan

Date: 2026-07-05 HKT

Status: `ACTIVE_APPENDIX_J_OFFICIAL_TABLE_MODE_REPLAY`

## Phase Objective

Test whether the strict package-local Appendix J object can accept the
published Appendix J Table J.4--J.5 posterior-mode coordinates as a coherent
same-object mode candidate, or whether the printed mode vector exposes a
source/code/output mismatch.

This phase is not MCMC, not posterior convergence, not table/figure
replication, and not an accusation of paper error.

## Entry Conditions

- D308 strict Appendix J seeds parse, load the intended pre-crisis data
  windows, remove the Appendix-J-excluded balance-sheet, CBL, and
  purchase-process prior rows, and replay finite for both 1983Q1--2008Q2 and
  1983Q1--2008Q3 endpoints.
- D435 showed that the official Table J.5 mode `rho_g=0.976` improves both
  strict endpoints by about `6.83` and `8.41` log units.
- D437 showed that the official-`rho_g` centers have finite negative diagonal
  curvature and positive selected precision matrices, but selected proposal
  clouds still improve by about `0.873` and `1.408` log units.
- The leading D437 directions are source-relevant and mostly printed in
  Tables J.4--J.5: `rho_gz`, `mean_term_spread`, `rho`, `phi_y`, plus other
  selected Table J.4--J.5 parameters.

## Required Artifacts

- D438 package-local script.
- Official Table J.4--J.5 mode map used by the script, with source line
  references to the extracted official RES appendix text.
- Endpoint replay table for prior-mean, D437 official-`rho_g`, official-mode
  selected vector, and any bounded hybrid vectors.
- Diagonal curvature and selected proposal checks around the accepted
  official-mode replay vector, if finite.
- Route matrix, node card, phase result, senior-PI readout, and artifact
  manifest.
- Committee report patch and PDF rebuild if Appendix J status changes.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Scientific question | Does the strict package-local Appendix J object support the published Table J.4--J.5 posterior-mode vector as a same-object candidate, or do printed modes and the recoverable local object disagree? |
| Baseline/comparator | D308 strict Appendix J seeds; D351/D431 endpoint candidates; D435/D437 official-`rho_g` centers; official RES appendix text lines for Tables J.4--J.5. |
| Primary criterion | Official table-mode replay is promotable only if the vector maps unambiguously to pydsge prior names, replays finite, does not sharply worsen the objective relative to D437 official-`rho_g` centers, and passes bounded local geometry/proposal checks at least as well as D437. |
| Veto diagnostics | Parameter-name mismatch, absent or ambiguous table mapping for tested coordinates, nonfinite replay, large objective collapse, positive diagonal curvature, non-positive selected precision, large proposal-cloud improvement, or overclaiming posterior/table replication. |
| Explanatory diagnostics | Prior, likelihood, posterior-kernel changes by endpoint and vector; which printed modes are used; table-mode-vs-local-candidate deltas; curvature signs; selected proposal cloud directions. |
| Not concluded | No MCMC convergence, no Tables J.4--J.5 replication, no Figures J.11--J.12 replication, no final Appendix J truth claim, and no overall BGS completion. |
| Preserving artifact | D438 TSV/JSON outputs, node card, phase result, and report diff/PDF if patched. |

## Skeptical Plan Audit

Audit verdict:

```text
D438_PLAN_AUDIT_PASS_APPENDIX_J_OFFICIAL_TABLE_MODE_REPLAY
```

The plan is justified because D437's remaining improving directions are not
random optimizer drift; they include parameters with explicit official
posterior modes in Tables J.4--J.5. Replaying the printed mode vector is the
closest source-backed delta from the current D437 partial route.

Risks and controls:

- Endpoint ambiguity remains because Appendix J prose states 1983Q1--2008Q3
  while Table J.4 says 1983Q1--2008Q2. Control: evaluate both endpoints.
- Table extraction risk remains because PDF text may mangle Greek symbols.
  Control: store a hand-audited mode map with official line references and
  do not use unmapped coordinates.
- Proxy risk remains because finite replay is not posterior replication.
  Control: nonclaims are mandatory.
- Blind-optimization risk is avoided because no unbounded optimizer or MCMC is
  run; bounded geometry is used only after source-backed replay.

## Work Order

1. Build the official Table J.4--J.5 mode map for the strict Appendix J prior
   names that are printed in the tables.
2. Replay both strict endpoints at:
   - the D437 official-`rho_g` center;
   - the official selected table-mode vector;
   - small source-backed hybrids if full selected replay is nonfinite or
     sharply worse.
3. If a source-backed vector is finite and not collapsed, run diagonal
   curvature and selected proposal checks around that vector.
4. Classify both endpoints as replicated, partial, blocked, or true no-go for
   the official table-mode route.
5. Patch the committee report if the Appendix J status changes.

## Allowed

- Package-local scripts, outputs, node cards, manifests, and report patches.
- Bounded pydsge objective evaluations, finite-difference geometry, and
  proposal diagnostics.

## Forbidden

- Source YAML/data/model edits.
- Unbounded optimizer, MCMC, posterior sampling, counterfactuals, or Appendix
  figure/table replication.
- Same-object Appendix J replication claims unless same-object gates pass.

## Stop Conditions

Stop this D438 phase only after both Appendix J endpoints have route rows, or
if a shared setup or source-mapping blocker prevents official table-mode
replay. Do not stop the Appendix I--L campaign merely because D438 closes.
