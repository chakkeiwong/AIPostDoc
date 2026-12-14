# D344 Appendix I/K QE Root Parameterization Audit Plan

Date: 2026-07-02

## Objective

Determine whether the D343/D341 Appendix I and Appendix K local-improvement
signal concentrated in `rootb1/rootb2` and `rootk1/rootk2` is best understood as
a legitimate AR(2) root parameterization with weak local identification, a
duplicated-root degeneracy caused by the package-local candidate construction,
or a source/code transformation mismatch that justifies a future package-local
repair variant.

## Starting Evidence

- D341 improved all Appendix I/J/K seeds but left all seeds pre-sampler because
  the proposal cloud remained stationarity-warning or not mode-certified.
- D343 classified Appendix I and K as
  `duplicated_root_dominated_mixed`; their largest remaining local gains are
  equal movements in `rootb1/rootb2` and `rootk1/rootk2`.
- The Appendix I/K YAMLs define:
  - `rho_qe_b1 : rootb1 + rootb2`
  - `rho_qe_k1 : rootk1 + rootk2`
  - `rho_qe_b2 : -rootb1*rootb2`
  - `rho_qe_k2 : -rootk1*rootk2`
  - root priors as independent `beta, 0.5, 0.2`.

## Evidence Contract

Scientific question: Are the Appendix I/K root-pair failures caused by a
source-backed model/parameterization issue, or do they remain ordinary
pre-sampler mode-search failures?

Baseline/comparator: the D341 package-local Appendix I and K candidates and
their D343 classified top directions.

Primary pass/fail criterion: a source/code-root audit table must classify each
root pair into one of:

- intended AR(2) root parameterization with label symmetry or repeated-root weak
  identification;
- package-local candidate degeneracy requiring a future reparameterized test;
- source/code transformation mismatch requiring source-backed YAML/code repair;
- insufficient evidence, preserve blocker.

Veto diagnostics:

- If source/code inspection does not support a model-edit hypothesis, no YAML or
  model edit may be made.
- If the root algebra shows the same AR(2) coefficients under root swap only,
  the result is label symmetry, not evidence that two economic parameters should
  be tied.
- If any bounded diagnostic imports pydsge, it must use package-local cache
  directories and write artifacts only under the D344 run directory.

Explanatory diagnostics:

- compute AR(2) coefficient mapping, root-pair sum/product, stationarity
  discriminant, and Jacobian determinant for D341 I/K centers and D343 trial
  directions;
- inspect local source/corpus references to root formulas and Appendix QE
  equations;
- compare whether root-pair equal values are inherited from source priors,
  optimizer/candidate construction, or empirical likelihood direction.

Nonclaims:

- D344 does not certify Appendix I/K posterior modes, covariance matrices,
  sampler readiness, Appendix I/K replication, OBC/effect-size validity, or a
  final BGS truth claim.
- D344 does not accuse the published paper of error.
- D344 does not edit source YAML/data/model files.

Artifact preserving result:

- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d344_appendix_ik_qe_root_parameterization_audit_2026_07_02/d344_phase_result.md`
- run tables under the same package-local `run/` directory.

## Skeptical Plan Audit

Potential wrong baseline: D343 is only a classifier over D341 local proposal
directions. The baseline must be the D341 candidates, not the original author
posterior or a final mode.

Proxy metric risk: local gains in D343 do not prove a correct model or a better
posterior. They only nominate root-pair directions for source/code audit.

Hidden assumption: equal root-pair movements might be ordinary symmetry in the
mapping from roots to AR(2) coefficients. D344 must explicitly separate label
symmetry, repeated-root singularity, and genuine source mismatch.

Environment mismatch: pydsge imports, if used, must run in
`/home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python` with local
`MPLCONFIGDIR` and `NUMBA_CACHE_DIR`; pure YAML/table diagnostics may use system
Python.

Artifact adequacy: the output must answer whether a future I/K reparameterized
test is justified. A file count or rerun of old ladders is not progress.

Audit verdict: pass, because the plan works backward from the Appendix I/K
pre-sampler blocker and audits the source/code transformation before any
additional optimizer branching.

## Work Steps

1. Extract root formula, prior, and calibration evidence from the Appendix I and
   K YAMLs and prior source/corpus notes.
2. Compute AR(2) root-mapping diagnostics for D341 I/K candidate centers and
   D343 root-pair trial directions.
3. Classify each root pair and write a hypothesis card describing whether the
   next action should be preserve blocker, tied-root test, direct-coefficient
   test, ordered-root test, or source-code repair.
4. Write D344 phase result with committee-report implications and nonclaims.

## Stop Conditions

- Stop with `D344_SOURCE_EVIDENCE_INSUFFICIENT_PRESERVE_BLOCKER` if source/code
  evidence is insufficient for any repair hypothesis.
- Stop with `D344_ROOT_PARAMETERIZATION_AUDIT_ACCEPTED` if the result provides a
  defensible next action for I/K.
- Do not continue into optimizer/MCMC work without a new D345 or successor plan.
