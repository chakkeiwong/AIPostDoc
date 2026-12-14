# BGS D348 Appendix I/J/K Prior-Boundary And Source Audit Plan

Date: 2026-07-02

## Objective

Classify the remaining D347 Appendix I/J/K local-improvement directions against
the live source YAML calibration, prior specification, pydsge prior support, and
committee claim boundary. D348 decides whether more deterministic continuation is
legitimate, whether a constrained/source-repair node is required, or whether the
Appendix I/J/K route must remain blocked for committee submission.

## Starting Evidence

- D344 accepted that the root-to-AR(2) transformation in the package-local YAMLs
  is mathematically legitimate; do not accuse the source root formula.
- D345-D347 materially improved Appendix I/J/K candidates but did not clear the
  pre-sampler cloud screen.
- D347 final clouds still show positive directions in `rho_i`, `rho_cbl`,
  `rho_u`, `zeta_w`, `rho_w`, `mu_w`, several scale/curvature parameters, and
  for K still root directions.
- Some D347 candidates have economically suspicious values, especially negative
  `sig_l` in Appendix I/K, so continuing blindly would risk chasing numerical
  slope outside a defensible interpretation.

## Evidence Contract

Question: Which D347 remaining Appendix I/J/K improvement directions are
legitimate interior source-consistent estimation directions, which are
prior/support-boundary or economically suspicious, and which require a
source/model hypothesis node before more runtime?

Baseline/comparator:

- Candidate and cloud artifacts from D347.
- Live package-local source YAMLs from D305, D306, and D308.
- D343-D347 route evidence and D293 final committee gate contract.

Primary criterion:

- For each seed, produce a route decision: `continue_unconstrained`,
  `continue_with_constraints_or_reparam`, `source_hypothesis_required`, or
  `committee_blocker_preserve`.

Veto diagnostics:

- Missing candidate/cloud/YAML artifact.
- Any source YAML/data/model edit.
- Treating D347 local-cloud gains as posterior, covariance, sampler, Appendix
  replication, or paper-error evidence.
- Continuing a parameter direction that violates pydsge support, model source
  role, or obvious economic interpretation without an explicit node.

Explanatory diagnostics:

- Candidate value, prior type/mean/scale, approximate z-score for simple priors,
  pydsge support bounds, source calibration value, cloud step direction/gain,
  and source-role classification.
- Suspicious cases such as negative `sig_l`, near-unit roots, inactive CBL/QE
  parameters in Appendix J, and root-pair geometry.

Nonclaims:

- D348 does not certify posterior modes, covariance readiness, MCMC readiness,
  Appendix I/J/K replication, structural effects, final BGS truth, or paper
  error.

Artifact preserving result:

- D348 package under
  `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d348_appendix_ijk_prior_boundary_source_audit_2026_07_02/`.

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D348 audits D347 current candidates/clouds, not older D341-only candidates. |
| proxy promotion | PASS: D348 can authorize only the next bounded pre-sampler action; it cannot certify replication or posterior validity. |
| hidden assumption | PASS: source consistency is checked from the live package-local YAMLs; D348 does not assume that prior means are truth. |
| stale context | PASS: D344-D347 root and continuation results are included in the starting evidence. |
| unfair comparison | PASS: Appendix I/K active-CBL/QE and Appendix J inactive-CBL/QE routes are separated. |
| artifact irrelevance | PASS: output is a route ledger that directly governs the next debugging move toward final gates. |
| stop condition | PASS: stop with a route decision and exact next node, not with a broad governance-only artifact. |

Audit verdict:

```text
D348_PLAN_AUDIT_PASS_PRIOR_BOUNDARY_SOURCE_AUDIT
```

## Work Order

1. Parse D347 candidate JSON and final cloud TSV.
2. Parse live I/J/K YAML calibration and estimation prior blocks.
3. Inspect pydsge prior support through the same D309 setup path.
4. Build a row-level audit for top positive and suspicious candidate
   directions.
5. Write route decisions, node cards, phase result, and senior-PI readout.

## Allowed

- Package-local source/code inspection.
- pydsge setup and prior-bound inspection only.
- No likelihood continuation unless D348 explicitly routes to a later phase.

## Forbidden

- Source YAML/data/model edits.
- Dynare/pydsge posterior, covariance, sampler, MCMC, counterfactual, or
  Appendix output replication commands.
- Paper-error or final BGS truth claims.
- Blind optimizer branching without a source/prior-boundary route decision.

## Stop Conditions

- Stop with `D348_PRIOR_BOUNDARY_AUDIT_ACCEPTED` if every seed receives a
  defensible route decision and row-level evidence.
- Stop with `D348_PRIOR_BOUNDARY_AUDIT_BLOCKED` if a required artifact or setup
  path is missing.
