# BGS D324 First-Step Transition Contract Audit Plan

Date: 2026-07-02

## Phase Objective

Attack the D323 exact-OBC blocker directly. D324 audits the first-transition
contract between pydsge and Dynare/OccBin on the selected active-lambda surface:
state object, steady-state constants, shock units, and timing.

This phase may reopen the exact-OBC comparator only if it finds a concrete,
bounded, source/code-backed transform that materially aligns the first step.
Otherwise it must close with a named first-step blocker and the next exact
debugging node.

## Entry Conditions

- D318 shows same-surface Dynare/OccBin official-mask constructibility.
- D319 shows zero, exact-name nonzero, and lag-aware nonzero Dynare/OccBin
  branches run and extract finite paths.
- D320 classifies the remaining pydsge `_lag` states as generated state-space
  memory.
- D321 accepts alias coverage but finds material pydsge-Dynare path mismatch.
- D322 shows pydsge observable transforms do not remove the mismatch.
- D323 proves Dynare's first saved row is internally reconstructed after adding
  steady-state/reporting constants, while pydsge and Dynare disagree at the
  first step.

## Evidence Contract

Question: Which first-step contract difference explains the pydsge-Dynare
same-object mismatch: state level/deviation convention, shock-unit convention,
decision-rule timing, regime flag/branch choice, or missing state mapping?

Baseline/comparator:

- pydsge D286 active-lambda model, `init[0]`, `resid[0,0]`, and first
  transition from `mod.t_func`;
- D319 exact-name and lag-aware Dynare/OccBin `.mat` files;
- Dynare `oo_.dr.ys`, `ghx`, `ghu`, `state_var`, `order_var`,
  `inv_order_var`, and `options_.occbin.simul.endo_init`;
- D321-D323 comparison TSV/JSON artifacts.

Primary criterion:

- build a first-step diagnostic table that reports, for exact-name and
  lag-aware branches, the residuals under bounded candidate transforms:
  raw pydsge state, pydsge plus/minus Dynare steady state, Dynare deviation
  form, Dynare level form, one-period shifted pydsge state, zero-shock pydsge
  transition, and least-squares shock scaling over the first row;
- classify a transform as an alignment repair only if common observable maximum
  absolute first-step residual is at most `1e-2` and raw common-state residual
  is materially reduced without creating a new unmapped-state explanation;
- otherwise classify each tested hypothesis as rejected, unresolved, or
  still-live with exact evidence.

Veto diagnostics:

- required D286/D319/D323 artifacts cannot be read;
- pydsge first-step transition is nonfinite or raises;
- Dynare branch `.mat` lacks decision-rule, steady-state, shock, or initial
  state arrays needed for the comparison;
- a candidate transform is data-fit only and not tied to state/shock/timing
  semantics.

Explanatory diagnostics:

- largest first-step raw variables and observable residuals;
- shock vector norm and elementwise shock differences;
- state-vector coverage by exact-name and lag-aware mappings;
- whether pydsge first-step flag/regime matches the Dynare branch interpretation;
- least-squares shock-scaling coefficients as explanation only.

Nonclaims:

- no final BGS replication;
- no paper-error claim;
- no exact OBC validation unless the alignment criterion passes and a later
  full-path quantitative bound passes;
- no structural QE/CBL effect-size validation;
- no posterior/convergence claim.

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D324 starts from D319-D323 first-step evidence, not old zero-state OBC failures. |
| proxy promotion | PASS: a first-step repair can only reopen the full-path exactness frontier; it cannot itself certify OBC or QE effects. |
| hidden assumptions | PASS: every transform must be labeled by state-level, deviation, shock-unit, or timing semantics; least-squares shock scaling is explanatory only. |
| unfair comparison | PASS: exact-name and lag-aware Dynare branches are both tested against the same D286 pydsge first transition. |
| stale context | PASS: D293 matrix has been regenerated with D319-D323 and identifies this as the next OBC frontier. |
| artifact irrelevance | PASS: output must be a compact first-step contract matrix and node-card blocker/reopening result. |
| stop condition | PASS: stop only with a concrete alignment repair, or a blocker that names rejected/live hypotheses and the next source-backed diagnostic. |

Audit verdict:

```text
D324_PLAN_AUDIT_PASS_FIRST_STEP_CONTRACT
```

## Work Order

1. Build a package-local D324 diagnostic script.
2. Load D286 pydsge model and D319 Dynare exact-name/lag-aware `.mat` files.
3. Export first-step state, observable, shock, steady-state, and mapping
   contracts.
4. Test bounded candidate transforms and write residual matrices.
5. Write D324 phase result, senior-PI readout, node card, and result JSON.
6. If D324 reopens exact alignment, update D293 gate matrix wording in a
   follow-up patch; otherwise preserve D293 as resolved-or-blocked and name the
   next exact blocker.

## Command

```bash
/home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d324_first_step_transition_contract_audit_2026_07_02/run/d324_first_step_transition_contract_audit.py
```

