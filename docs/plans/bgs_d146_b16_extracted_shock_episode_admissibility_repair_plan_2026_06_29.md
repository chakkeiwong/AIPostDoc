# BGS D146 B16 Extracted Shock-Episode Admissibility Repair Plan

Date: 2026-06-29

## Objective

Continue from D145 by testing whether the D144/D145 baseline-simulation failure
is a localized extracted-shock-domain problem. D145 showed that the exact
nonlinear one-step transition from state `140` with shock row `140` fails, that
the linear transition is finite, and that zeroing `e_u` or the
`e_u/e_lk/e_cbl` episode makes the one-step transition finite. D146 asks
whether a bounded, explicitly non-final shock-domain repair can make the full
baseline simulation finite and thereby identify the next legitimate
counterfactual-readiness node.

## Evidence Contract

Question: Is the B16 extracted baseline simulation blocked by a small number of
oversized extracted shock rows, especially `e_u` at time `140`, or by deeper
state/OBC fragility that persists under bounded shock-domain repairs?

Baseline:

- D144 saved extracted result dictionary arrays;
- D145 one-step localization and source witnesses;
- B16 pydsge setup loaded through D132/D91 compatibility shims.

Primary diagnostic criterion:

- A D146 variant is a useful repair candidate only if a package-local simulated
  baseline path is finite with zero simulation flags and the transformation is
  explicitly documented as a diagnostic shock-domain restriction, not as a
  final BGS counterfactual result.

Veto diagnostics:

- original D144 baseline no longer reproduces nonfinite simulation;
- modified baseline is finite only by deleting most shocks or changing source
  parameters/model equations;
- a candidate transformation cannot be stated as a defensible source/model
  hypothesis;
- any result is used to claim independent counterfactual replication before a
  full source-contract review.

Explanatory diagnostics:

- full-path simulation for variants: zero only `e_u` at time `140`, clip only
  `e_u`, clip all shocks, scale the time-140 row, and clip/scale the local
  `138-141` shock window;
- first nonfinite location for failing variants;
- maximum absolute simulated state;
- transformed shock rows and counts of changed shock entries.

Nonclaims:

- no independent counterfactual replication;
- no final shock-extraction policy;
- no active `lamb_cbl` repair;
- no full BGS truth;
- no synthetic correctness;
- no source YAML/data/model edits.

## Skeptical Plan Audit

Wrong-baseline risk: Use D144 arrays and first reproduce the original failure.
Any variant that cannot be compared to the reproduced original is invalid.

Proxy-metric risk: A finite clipped-shock path does not prove correctness. It
only nominates a source-contract question: whether the extracted shocks should
be admissibility-bounded, re-estimated, or rejected for counterfactual use.

Missing-stop-condition risk: Stop after bounded variants and a ledger update.
Do not run counterfactual masks or MCMC in D146.

Unfair-comparison risk: Variants that change many shock rows cannot be compared
as final evidence against the original; they are explanatory only.

Hidden-assumption risk: The pydsge extract path produced finite but very large
smoothed shocks. D146 treats those shocks as a hypothesis to audit, not as
truth.

Audit verdict:

```text
D146_PLAN_AUDIT_PASS_FOR_BOUNDED_SHOCK_DOMAIN_DIAGNOSTIC
```

## Work Order

1. Load D144 arrays and B16 model via D132/D91 shims.
2. Reproduce the original full-path failure with the saved `pars/init/resid`.
3. Build package-local diagnostic variants that modify only residual shock
   arrays.
4. Simulate each variant and record finite/flag/first-failure/max-state
   evidence.
5. Write D146 phase result, node card, and D143/D144/D145 gap-ledger update.

## Allowed

- package-local scripts and outputs;
- full baseline simulation of bounded residual variants;
- source/code inspection and node cards.

## Forbidden

- source YAML/data/model edits;
- unbounded posterior/MCMC;
- counterfactual mask runs;
- paper-error, active-CBL, or publication-grade claims.

## Close Criteria

Finite diagnostic candidate:

```text
D146_B16_EXTRACTED_SHOCK_DOMAIN_FINITE_DIAGNOSTIC_CANDIDATE_WITH_NONCLAIMS
```

Blocked:

```text
D146_B16_EXTRACTED_SHOCK_DOMAIN_REPAIR_BLOCKED_WITH_EXACT_FAILURE_LEDGER
```
