# BGS D374 Plan: Appendix K Source-Block Geometry Audit

Date: 2026-07-03 HKT

## Objective

Split the D372 Appendix K posterior/source-model geometry blocker into concrete
source-backed nodes. D374 asks which named blocks are locally flat or weakly
identified, which blocks are locally sharp, and whether QE root coordinates
need transformed sum/gap handling before any more sampler runtime.

D374 is a bounded profile audit. It does not run MCMC and does not edit source
YAML, data, model files, or installed packages.

## Evidence Contract

Question: After D372, what precise Appendix K debug branch should be pursued?

Baseline/comparator:

- D361 source-root-guarded Appendix K candidate.
- D372 replay/profile classifications.

Primary outputs:

- block-profile table for source-relevant flat and sharp parameter families;
- root-transform profile table for QE root sum/gap moves;
- hypothesis-node table classifying each block as weak/flat, sharp/local-mode,
  root-coordinate guarded, or mixed;
- route decision for D375.

Pass criterion:

- D374 passes if it produces source-block node cards and a concrete D375 route.
  It does not need to solve posterior convergence.

Veto diagnostics:

- Treating flat profiles as proof of paper error or final non-identification.
- Treating sharp profiles as posterior convergence.
- Running blind longer chains before source-block interpretation.
- Editing source files.

## Skeptical Plan Audit

D372 already showed that direct chain states are below D361 while many local
profiles are flat. A block audit is the smallest next move that can distinguish
weak directions from local-mode directions and coordinate artifacts. The plan
uses the same model setup as D372 and preserves nonclaims.

Audit verdict: pass. Execute bounded D374 source-block geometry audit.

