# BGS D148 B16 Kalman-Extracted Shock Domain Admissibility Audit Plan

Date: 2026-06-29

## Objective

Repair the D147 successor plan after discovering that the current B16/D144
extraction path is not an active NPAS extraction. D91/D132 set up the current
B16 wrapper with `prep_estim(..., linear=True)`, yielding `KalmanFilter`.
Installed `pydsge.filtering.extract` then ignores NPAS and `bound_sigma` for
that branch and computes residual shocks by linear inversion.

D148 therefore asks the operative question: are the D144/D147
Kalman-inverted residuals admissible inputs for the nonlinear/OBC BGS
simulation and source-style counterfactual masks?

## Evidence Contract

Question: Does the current B16 code path produce a Kalman-inverted shock path
whose magnitudes and nonlinear simulation behavior are defensible enough for
nonfinal counterfactual preflight, or must counterfactual replication remain
blocked pending a nonlinear/source-faithful extraction contract?

Baselines and comparators:

- D144 rank-0 selected draw and saved extracted arrays;
- D146 residual-only finite variants;
- D147 strict `6 * sqrt(diag(Q))` filter-domain clipping diagnostics;
- D91/D132 `linear=True` setup provenance;
- installed `pydsge.filtering.extract` Kalman branch;
- author scripts using default `prep_estim(...)` and `mod.extract(...,
  bound_sigma=6)`.

Primary criterion:

- D148 may promote only a nonfinal preflight candidate if it documents the
  actual Kalman branch, quantifies shock-domain exceedances, shows the
  candidate has finite zero-flag manual nonlinear simulation, and states why
  this is no more than a bounded diagnostic bridge.

Veto diagnostics:

- any claim that D147 proved a hard NPAS `bound_sigma=6` extraction for the
  current B16 branch;
- use of high-level `mod.simulate` as final evidence while the segfault/stability
  issue remains unresolved;
- changing source YAML/data/model/package files;
- using finite clipped shocks as publication-grade counterfactual replication;
- treating a single repaired draw as posterior/counterfactual validity.

Explanatory diagnostics:

- record `mod.filter.name`, `linear=True` setup sources, and extract-source
  branch evidence;
- list all residual entries exceeding `6 * sqrt(diag(Q))`, not only the maximum
  by shock;
- compare original, `e_u`-only, financial-triplet, NPAS-coordinate, and
  all-shock strict-domain candidates;
- compare tiny source-script-style masks only on finite zero-flag candidates;
- run a small ranked-draw extraction-domain probe if feasible in the time
  budget to see whether the exceedance is rank-0-specific or systematic.

Nonclaims:

- no final shock-extraction policy;
- no independent counterfactual replication;
- no posterior validity claim;
- no committee readiness;
- no claim that the published paper is wrong;
- no source YAML/data/model/package edit.

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| D144 rank-0 draw | D144 selected highest-log-prob unique finite B16 draw | exact live blocker | single draw may be atypical | add ranked-draw probe if feasible | baseline |
| Kalman branch is operative | D91/D132 `linear=True`; source `filtering.extract` | directly controls D144 extraction | author stored shocks may have used another environment/filter | record filter type and source branch; compare author script | reviewed default |
| strict `6 * sqrt(diag(Q))` residual domain | D147 source/domain diagnostic | conservative audit threshold; not final extraction policy | clipping may fabricate path | label as diagnostic and compare changed entries | hypothesis |
| manual `t_func` nonlinear loop | D145-D147 stable localizer; high-level simulate unstable | safest bounded transition check | may not equal final pydsge API behavior | keep segfault as separate blocker | diagnostic |
| tiny source-style masks | official counterfactual script masks | only checks local stability after baseline finite | not full counterfactual replication | tiny window and nonclaim labels | explanatory |

## Skeptical Plan Audit

Wrong-baseline risk: The previous D148 NPAS framing was wrong for the live D144
path. This plan explicitly repairs that by making the Kalman branch the object
of audit.

Proxy-metric risk: Finite manual simulation is only admissibility evidence. It
does not prove economic correctness, posterior convergence, or replication.

Missing-stop-condition risk: Stop after branch correction, domain/exceedance
audit, finite-candidate comparison, optional ranked-draw probe, result record,
gap ledger, and senior-PI readout.

Unfair-comparison risk: Clipped candidates are not allowed to outrank original
extraction as "truth"; they only identify whether the nonlinear failure is a
shock-domain problem.

Hidden-assumption risk: Author code calls default `prep_estim(...)`; local
candidate debugging used `linear=True` for pydsge-Dynare parity. D148 must
record that this may be an environment/method fork rather than a source-faithful
counterfactual path.

Artifact-answer mismatch risk: A bounded NPAS script would not answer the live
question unless D148 first proves the current B16 branch uses NPAS. It does not.

Audit verdict:

```text
D148_PLAN_AUDIT_PASS_AFTER_REPAIR_TO_KALMAN_BRANCH_ADMISSIBILITY
```

## Work Order

1. Load D144 arrays and B16 model through the existing D132/D91 setup.
2. Record filter type, `linear=True` provenance, and installed extract branch
   source evidence.
3. Compute full residual-domain exceedance table under filter-Q standard
   deviations and NPAS-coordinate-equivalent units.
4. Re-run finite manual nonlinear simulation comparisons for:
   original residuals, `e_u` strict 6-sigma, financial-triplet strict 6-sigma,
   all-shock strict 6-sigma, and NPAS-coordinate strict unit.
5. Run tiny official-mask-style checks only for finite zero-flag candidates.
6. If feasible, inspect a small ranked-draw set to see whether the Kalman
   residual-domain issue appears repeatedly.
7. Write D148 result, D147 correction note, node card, gap ledger update, and
   senior-PI readout.

## Allowed

- package-local scripts and outputs;
- source/code inspection;
- bounded pydsge diagnostics in the BGS py38 environment;
- manual-loop simulation and tiny mask stability diagnostics;
- ranked-draw probe if bounded and package-local.

## Forbidden

- source YAML/data/model/package edits;
- branch deletion;
- unbounded posterior/MCMC;
- final BGS truth, paper-error, or committee-readiness claims;
- treating D148 as publication-grade counterfactual replication.

## Close Criteria

Pass with nonfinal candidate:

```text
D148_KALMAN_SHOCK_DOMAIN_AUDIT_ACCEPTS_NONFINAL_PREFLIGHT_CANDIDATE_WITH_NONCLAIMS
```

Blocked:

```text
D148_KALMAN_SHOCK_DOMAIN_AUDIT_BLOCKS_COUNTERFACTUALS_WITH_EXACT_NEXT_NODES
```
