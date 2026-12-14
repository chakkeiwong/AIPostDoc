# BGS D376 Plan: Appendix K Transformed-Coordinate Preflight

Date: 2026-07-03 HKT

## Objective

Execute the D375 route for the remaining runtime-actionable Appendix K nodes:
QE root-pair transformed coordinates and the theta/rho_z support-coordinate
block. D376 asks whether source-guarded transformed moves around the D361
candidate materially improve or stabilize the Appendix K posterior object enough
to justify another sampler, or whether Appendix K should be reported as a
runnable but non-replicated posterior object blocked by source-supported
geometry.

D376 is a bounded diagnostic. It does not edit source YAML/data/model files or
installed packages and does not run MCMC.

## Evidence Contract

Question: Do transformed root coordinates and support-aware theta/rho_z moves
produce a materially better finite Appendix K candidate than D361?

Baseline/comparator:

- D361 Appendix K candidate, lprob `-598.7725069859783`.
- D374 root sum/gap profiles.
- D375 source-contract decisions.

Primary criterion:

- A candidate is promoted only if it is source-guarded, finite, and improves
  D361 by at least `0.5` log posterior units under the same D372 evaluator.

Veto diagnostics:

- Any source-guard violation.
- Nonfinite lprior/llike/lprob.
- Raw independent root movement treated as acceptable transformed evidence.
- Tiny local improvement treated as posterior convergence or same-object
  Appendix K replication.

Explanatory diagnostics:

- Best gain by coordinate family.
- Root sum/gap values and implied AR(2) coefficients.
- Theta/rho_z grid and support-boundary status.
- Combined safe improvements from root and theta/rho_z blocks.

Nonclaims:

- No MCMC convergence.
- No Appendix K posterior replication.
- No published-paper error claim.
- No final BGS truth claim.

Artifact preserving result:

- D376 package directory with transformed profile tables, candidate comparison,
  route matrix, phase result, senior-PI readout, and manifest.

## Default And Assumption Audit

- D361 remains the baseline because it is the current best source-root-guarded
  Appendix K candidate. Failure mode: D361 may be only a local ridge point.
  Early diagnostic: D376 reports best transformed gain but does not call it a
  posterior mode.
- Root transformed moves use sum-preserving gap, gap-widening/narrowing, and
  common-shift coordinates because the YAML defines AR(2) coefficients via
  `rho_qe_*1 = root1 + root2` and `rho_qe_*2 = -root1*root2`. Failure mode:
  steps can violate the published-source root band/gap guard. Early diagnostic:
  source guard is checked before evaluation.
- Theta/rho_z moves are support-aware one- and two-dimensional grids, not an
  optimizer. Failure mode: a sharp direction can look blocked if the grid is too
  coarse. Early diagnostic: D376 records bounds, accepted/rejected points, and
  recommends further bounded refinement only if gains warrant it.

## Skeptical Plan Audit

D375 did not find a missing source/YAML/data contract repair. The only
runtime-actionable nodes are coordinate/support nodes. A broad sampler would
continue to mix poorly if those coordinates remain untreated. D376 uses the
smallest source-backed runtime step: transformed root/support preflight around
D361 with a clear promotion threshold and nonclaim boundary.

Audit verdict: pass. Execute bounded D376 transformed-coordinate preflight.

