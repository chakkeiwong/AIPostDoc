# BGS D375 Plan: Appendix K Flat-Block Source Contract Audit

Date: 2026-07-03 HKT

## Objective

Turn the D374 Appendix K geometry nodes into source-contract decisions. D375
asks whether the weak/flat source blocks and root-coordinate nodes require a
source/prior/observable contract repair, a support-coordinate reparameterization,
or an honest weak-identification/nonclaim report boundary before any additional
posterior sampler work.

D375 is a deterministic source/model audit. It reads local evidence, author YAML,
published main-paper/appendix text extracts, and the Appendix K data columns. It
does not run MCMC, does not edit source YAML/data/model files, and does not claim
posterior replication.

## Evidence Contract

Question: Which D374 Appendix K nodes are legitimate runtime-repair candidates,
and which are source-supported weak-identification or support-coordinate
blockers?

Baseline/comparator:

- D361 source-root-guarded Appendix K candidate.
- D372 replay/profile source-model audit.
- D374 source-block geometry hypothesis nodes.
- Official RES main-paper and appendix text extracts already captured in the
  BGS corpus.
- Author/source YAML and the package-local Appendix K YAML/data copy.

Primary outputs:

- block source-contract table with source/YAML/data/observable evidence;
- per-parameter contract table with prior, calibration, equations, parafunc
  use, observable/data anchors, published-text anchors, and D372/D374 geometry;
- hypothesis-node decision table using the labels
  `source_contract_repair_candidate`, `weak_identification_nonclaim`,
  `support_coordinate_reparam_required`, or `not_runtime_actionable`;
- route matrix for D376.

Pass criterion:

- D375 passes if every D374 node receives a source-backed decision and a concrete
  D376 route.

Veto diagnostics:

- Treating flat local profiles as proof that the published paper is wrong.
- Treating author YAML/source-code agreement as proof that the posterior is
  identified.
- Running blind sampler chains before a source-contract decision exists.
- Editing source YAML, data, model files, installed packages, or branch history.
- Claiming Appendix K posterior convergence, same-object replication, or final
  BGS truth from this audit.

## Default And Assumption Audit

- Local text extracts are treated as already captured source witnesses, not as
  perfect OCR. Failure mode: OCR line breaks may obscure equation names. Early
  diagnostic: record matched lines and use exact file paths so suspicious rows
  can be rechecked against the PDF.
- YAML equation incidence is treated as a syntactic anchor, not as mathematical
  proof. Failure mode: a parameter may enter through a derived steady-state
  object or omitted source transformation. Early diagnostic: separately count
  `model`, `parafunc`, `parameters`, `covariances`, `prior`, and `observables`
  sections.
- Data-column variance/correlation is treated as anchoring evidence only.
  Failure mode: an observable can have variation but still weakly identify the
  structural parameter. Early diagnostic: combine data anchors with D372/D374
  likelihood geometry and source/YAML incidence.
- D372/D374 local geometry is diagnostic only. Failure mode: small local moves
  miss distant modes. Early diagnostic: decisions are phrased as next-route
  labels, not final posterior conclusions.

## Skeptical Plan Audit

D374 found six weak/flat source blocks, no locally sharp block node at the block
level, two root-coordinate nodes, and a theta/rho_z support-coordinate blocker.
The tempting but wrong next move would be another broad sampler run; that would
likely reproduce the same ridge without explaining whether the ridge is a
legitimate source feature, a prior/observable mismatch, or a coordinate problem.
D375 instead audits the contract that connects source paper, YAML equations,
priors, observables, and data. That evidence can justify either a bounded D376
repair/preflight or a blocker/nonclaim certificate.

Audit verdict: pass. Execute deterministic D375 source-contract audit.

