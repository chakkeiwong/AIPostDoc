# BGS D317 OBC Independent OccBin Comparator Reopening Audit Plan

Date: 2026-07-02

## Objective

Work backward from the D293 final committee gate that blocks structural QE/CBL
effect-size validation: exact OBC or an accepted approximation. D317 asks
whether the current repository contains, or can safely construct package-local,
an independent timing-aware Dynare/OccBin comparator for the selected
active-lambda surface and official BGS counterfactual masks.

Endpoint:

```text
D317_OCCBIN_COMPARATOR_REOPENING_OBJECT_AVAILABLE
D317_OCCBIN_COMPARATOR_NOT_CONSTRUCTIBLE_FROM_CURRENT_ARTIFACTS
D317_BLOCKED_BY_RUNTIME_ENVIRONMENT
```

D317 is a reopening audit and bounded construction probe. It must not claim
final BGS truth, paper error, exact structural QE/CBL effects, or accepted
approximation unless the comparator is same-object and passes the declared
gate.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Does D317 provide a genuinely new object that can reopen the exact-OBC/accepted-approximation gate? |
| baseline/comparator | D290/D294/D303 OBC nonacceptance certificates, D285 active-lambda pydsge/Dynare likelihood bridge, D8-D10 historical Dynare OccBin adapter evidence, BGS author counterfactual script, and the current active-lambda runtime `.mod`. |
| primary criterion | A reopening object must be timing-aware, runnable under Dynare/OccBin, tied to the D283/D285 selected active-lambda surface, encode the same lower-bound object, encode the official masks or an explicitly source-backed corrected mask, and expose headline quantities needed for comparison. |
| veto diagnostics | old D8-D10 candidate has different calibration/surface; current active-lambda `.mod` lacks `occbin_constraints`; no official-mask injection; no headline same-object extraction; Dynare/OccBin runtime unavailable; only pydsge flag-count rerun; only generic Dynare OccBin example. |
| explanatory diagnostics | environment probe, source/code asset table, old OccBin chain promotion audit, current-surface adapter probe, author-script mask witness, generated logs, exact nonclaim table. |
| not concluded | no accepted OBC approximation, no structural effect-size validation, no final full-BGS surface, no paper-error claim, no private-material absence claim, no posterior or MCMC claim. |
| artifact | D317 package under `08_foundation_model/bgs_d317_obc_independent_occbin_comparator_reopening_audit_2026_07_02/`. |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: starts from D293/D290/D294/D303 and uses D285 active-lambda as the selected surface, not the historical D8-D10 candidate as truth. |
| proxy promotion | PASS WITH GUARD: a successful tiny OccBin run is tooling evidence only; it cannot validate official masks or headline effects. |
| hidden stale context | PASS: D8-D10 are inspected as historical evidence and can be promoted only if same-object conditions pass. |
| unfair comparison | PASS: generic OccBin examples, old candidate OccBin runs, pydsge OBC flags, and current active-lambda likelihood bridge are separate evidence classes. |
| missing stop condition | PASS: stop when a same-object comparator is available and checked, or when every current route fails with exact missing objects. |
| artifact irrelevance | PASS: required outputs are an audit matrix, comparator availability certificate, run manifest, and optional current-surface adapter probe logs. |

Audit verdict:

```text
D317_PLAN_AUDIT_PASS_OCCBIN_REOPENING_AUDIT_NOT_STRUCTURAL_PROMOTION
```

## Work Order

1. Probe Dynare/OccBin tooling in the current environment.
2. Inspect author counterfactual mask code and current active-lambda runtime `.mod`.
3. Audit D8-D10 historical Dynare OccBin artifacts for promotion to the D293 OBC gate.
4. Attempt a package-local current-surface OccBin adapter probe only if it is a mechanical adapter copy with no source edits.
5. Write a comparator route matrix and certificate.
6. Update D293/D176 report only if D317 changes the final gate status or materially clarifies the blocker.

## Allowed

- Package-local copies and generated logs.
- Dynare preprocessor and bounded Octave/Dynare OccBin commands.
- Source/code inspection and hashes.
- Report/gate-matrix patch if D317 changes or clarifies the D293 gate.

## Forbidden

- Source YAML/data/model edits.
- Unbounded optimizer, posterior, MCMC, or shock extraction.
- Treating old D8-D10 OccBin runs as current active-lambda structural validation without same-object proof.
- Treating a successful current-surface adapter smoke as official-mask validation.
- Final BGS truth, paper-error, or structural QE/CBL effect-size claims unless exact D317 reopening criteria pass.
