# BGS D150 B16 Source-Faithful TEnKF/NPAS Extraction Localizer Plan

Date: 2026-06-29

## Objective

Continue from D149 by repairing the fixable TEnKF/NPAS preflight error. D149
blocked the source-faithful extraction lane because its package-local script
passed `maxiter`, which is not accepted by the installed `grgrlib.optimize.cmaes`
used by `econsieve.npas`. D150 reruns the same scientific question with valid
CMA-ES controls.

The scientific question remains: can the author-default nonlinear/TEnKF
extraction branch generate B16 residuals for the D144 rank-0 draw that survive
corrected explicit-parameter nonlinear/OBC simulation?

## Evidence Contract

Question: With valid installed `cmaes` arguments, does the default nonlinear
TEnKF/NPAS extraction branch complete and produce an admissible shock path, or
does it fail with a localized optimizer/simulation/domain blocker?

Baseline and comparators:

- D149 parameter-state corrected Kalman diagnostics;
- installed `econsieve.npas` and `grgrlib.optimize.cmaes`;
- author-default `prep_estim(..., linear=False)` TEnKF branch on the current
  B16 local surface;
- D144 rank-0 raw draw.

Primary pass criterion:

- TEnKF/NPAS extraction completes with finite residuals and zero extraction
  flags, and corrected explicit-parameter manual nonlinear simulation completes
  finite with zero flags.

Veto diagnostics:

- unsupported optimizer keyword;
- source YAML/data/model/package edits;
- unbounded posterior/MCMC;
- treating low-`maxfev` extraction as publication-grade final extraction;
- using a diagnostic optimizer box as source-faithful default.

Explanatory diagnostics:

- setup/filter metadata;
- extraction wall time and optimizer settings;
- extraction flags and residual finite status;
- shock-domain exceedance table;
- corrected explicit-set-par manual simulation result;
- if the default lane fails, a bounded diagnostic lane may test whether a valid
  optimizer option changes the failure, but it cannot certify source faithfulness.

Nonclaims:

- no final shock-extraction policy;
- no independent counterfactual replication;
- no posterior validity claim;
- no committee readiness;
- no paper-error claim.

## Skeptical Plan Audit

Wrong-baseline risk: D150 uses the D144 rank-0 draw on the current B16 surface,
not a new model or posterior.

Proxy-metric risk: A finite low-budget NPAS path nominates a lane only. It does
not certify author replication or final counterfactuals.

Hidden-assumption risk: `cmaes(biject=True)` in this installed source maps
optimizer coordinates through a logistic transform into `(0,1)`, which is not a
clear symmetric shock box after `npas` multiplies by `2*bound`. Treat bijection
as diagnostic only unless a source argument proves otherwise.

Environment mismatch risk: The local py38 stack may differ from the author's
runtime. D150 can only validate local feasibility and blockers.

Artifact-answer mismatch risk: D150 must run TEnKF/NPAS extraction or record an
exact extraction-stage blocker. More Kalman clipping does not answer D150.

Audit verdict:

```text
D150_PLAN_AUDIT_PASS_FOR_VALID_CMAES_TENKF_NPAS_LOCALIZER
```

## Work Order

1. Reuse D149 setup helpers and D144 rank-0 draw.
2. Run default nonlinear/TEnKF extraction with valid CMA-ES arguments
   (`maxfev`, `frtol`, optional `popsize`), no `maxiter`.
3. Simulate the extracted residuals with explicit `set_par` to the extracted
   parameter vector.
4. If default extraction fails, record the exact exception and test at most one
   bounded diagnostic optimizer variant if it helps localize the failure.
5. Write D150 result, node card, gap ledger update, and senior-PI readout.

## Allowed

- package-local scripts and outputs;
- bounded pydsge TEnKF/NPAS diagnostics;
- source/code inspection;
- corrected manual simulation.

## Forbidden

- source YAML/data/model/package edits;
- unbounded posterior/MCMC;
- final BGS truth, paper-error, or committee-readiness claims;
- publication-grade counterfactual claims from D150 alone.

## Close Criteria

Pass with nonfinal source-faithful lane:

```text
D150_TENKF_NPAS_EXTRACTION_PREFLIGHT_NOMINATED_WITH_NONCLAIMS
```

Blocked with localized reason:

```text
D150_TENKF_NPAS_EXTRACTION_LOCALIZED_BLOCKER_WITH_EXACT_NEXT_NODES
```
