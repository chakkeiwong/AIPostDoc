# BGS D197 Recovery-Surface Source Profile Plan

Date: 2026-06-29

## Objective

D197 investigates the recurring measurement-consistent corrected synthetic
recovery direction found in D196: `phi_pi` rises by about three percent while
`sig_i`, `sig_r`, and `sig_z` fall by about three percent. The goal is to
classify whether this is merely the edge of a tiny scripted coordinate search,
a persistent source/code shock-normalization or policy-rule surface, or a
finite-sample identification feature that must remain a committee blocker.

## Skeptical Plan Audit

Wrong-baseline risk: D197 must use the D196 measurement-consistent corrected
samples, not the pre-correction D182/D183 samples with the shock-sigma mapping
bug.

Proxy-metric risk: a profile scan is not posterior validation and cannot close
the synthetic-data committee blocker. It can only explain whether the local
recovery direction is bounded, monotone, or cross-software consistent.

Hidden-assumption risk: the recurring four-parameter move was produced by a
small scripted search with maximum cumulative moves near three percent. D197
must not treat the D196 local-best point as a true optimum until a broader
profile has tested whether the objective is still climbing.

Source-contract risk: the shock standard deviations appear under two naming
conventions. The BGS YAML source lists covariances such as `e_i : sig_i`;
the Dynare bridge uses `stderr e_i` in `estimated_params`; the mode-vector
bridge maps Dynare shock names back to pydsge `sig_*` names. D197 must preserve
this distinction and record it as source/code evidence rather than silently
collapsing names.

Artifact-answer risk: pydsge-only profiles do not answer whether the same
surface is visible in Dynare. D197 should replay only selected profile points
in Dynare, bounded to the truth point, D196 local-best point, and best joint
profile point if finite.

Audit verdict: pass for bounded source-backed diagnostic execution. No
posterior/MCMC, source YAML/data/model edits, final BGS truth claim,
paper-error claim, or committee-readiness claim is authorized.

## Evidence Contract

Question: Does the D196 recurring recovery direction remain active beyond the
scripted three-percent coordinate move, and is the resulting surface consistent
with the source/code shock-sigma and policy-rule contract?

Baseline or comparator:

- D196 truth vector on the three measurement-consistent corrected synthetic
  samples;
- D196 local-best four-parameter move;
- BGS YAML shock processes and covariance rows at lines 123-140 and 296-307;
- package-local Dynare bridge `shocks` and `estimated_params` rows.

Primary diagnostic:

- profile of posterior and likelihood gaps along a joint direction:
  `sig_i`, `sig_r`, and `sig_z` scaled together while `phi_pi` moves in the
  opposite observed direction;
- one-parameter profile rows for the four active parameters.

Diagnostics that can veto interpretation:

- fixed-R pydsge evaluation is nonfinite at the truth or D196 local-best point;
- profile rows fail before producing any finite comparison;
- Dynare selected-point replay disagrees with pydsge signs by more than the
  stated same-object tolerance;
- the source/code evidence shows the profiled direction is not tied to the
  relevant source equations or translation contract.

Diagnostics that are explanatory only:

- exact maximizing grid fraction;
- total log posterior gap;
- decomposition of prior versus likelihood contribution;
- whether the profile endpoint is still climbing.

Nonclaims:

- no publication-grade synthetic recovery;
- no posterior/MCMC;
- no final candidate certification;
- no committee submission readiness;
- no final BGS truth or paper-error claim;
- no source YAML/data/model edits.

## Execution Shape

1. Record source/code evidence rows for the YAML shock processes, YAML
   covariances, Dynare `shocks`, Dynare `estimated_params`, and the D139A
   shock-name map.
2. Load each D196 measurement-consistent corrected sample under the same
   fixed-R contract.
3. Evaluate the truth point and the D196 local-best point.
4. Run one-parameter profile grids for `phi_pi`, `sig_i`, `sig_r`, and
   `sig_z` over bounded fractions.
5. Run a joint profile grid that moves `phi_pi` upward and active shock sigmas
   downward across a wider finite range.
6. Replay selected finite points in Dynare when pydsge evaluation succeeds.
7. Classify the surface as local-contained, endpoint-active, cross-software
   blocked, source-contract blocked, or candidate explanation.

## Stop Conditions

Stop on missing D196 artifacts, nonfinite truth evaluation, parser/objective
failure that prevents any Dynare selected-point replay, source/model edit
boundary, or declared budget frontier. Continue to the next safe diagnostic if
a single profile point fails but the remaining profile still answers the
contract.
