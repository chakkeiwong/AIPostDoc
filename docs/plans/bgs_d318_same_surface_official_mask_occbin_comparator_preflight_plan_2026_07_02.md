# BGS D318 Same-Surface Official-Mask OccBin Comparator Preflight Plan

Date: 2026-07-02

## Objective

D318 works backward from the still-blocked D293 exact-OBC or accepted-
approximation gate. D317 proved that Dynare/OccBin tooling exists and that a
package-local OccBin adapter can bind on the selected active-lambda surface
under a diagnostic monetary-policy shock. D318 asks the next narrower
question:

```text
Can the D286 extracted active-lambda residual path and the author official
counterfactual masks be translated into a bounded package-local Dynare/OccBin
same-surface comparator object?
```

Endpoint labels:

```text
D318_SAME_SURFACE_OFFICIAL_MASK_OCCBIN_PREFLIGHT_PASS_NEEDS_EXACTNESS_BOUND
D318_SAME_SURFACE_OFFICIAL_MASK_OCCBIN_PREFLIGHT_BLOCKED_BY_SHOCK_PATH
D318_SAME_SURFACE_OFFICIAL_MASK_OCCBIN_PREFLIGHT_BLOCKED_BY_INITIAL_STATE
D318_SAME_SURFACE_OFFICIAL_MASK_OCCBIN_PREFLIGHT_BLOCKED_BY_RUNTIME
D318_SAME_SURFACE_OFFICIAL_MASK_OCCBIN_PREFLIGHT_NOT_PROMOTABLE
```

D318 is a constructibility and preflight probe. It is not final structural
validation, not a posterior run, and not a paper-error claim.

## Evidence Contract

| field | contract |
| --- | --- |
| scientific question | Does a package-local Dynare/OccBin object exist that uses the selected active-lambda surface, the D286 residual path, and the author official masks closely enough to become the next exact-OBC/approximation comparator frontier? |
| baseline/comparator | D286 active-lambda extracted residual path and mask diagnostics; D317 current-surface OccBin smoke adapter; D285 selected active-lambda Dynare runtime; author `projectlib_counterfactuals_raw.py` mask sequence. |
| primary criterion | A preflight pass requires generated Dynare/OccBin files for baseline and official masks to preprocess/run/extract finite paths on the selected active-lambda runtime, with lower-bound binding diagnostics and headline variables available for comparison. |
| veto diagnostics | Dynare cannot parse generated 185-period shock paths; OccBin runtime fails; output path is nonfinite; lower-bound clamp fails when binding; headline variables are absent; masks cannot be encoded with source-backed shock names/timing; initial-state mismatch is large and unhandled; shock units cannot be justified even as a preflight. |
| explanatory diagnostics | shock-path syntax probe, generated-mask inventory, exogenous-shock summary, run/extract logs, baseline-vs-mask headline deltas, binding/clamp summary, initial-state and unit caveats. |
| not concluded | no exact pydsge-vs-Dynare OBC equivalence, no accepted approximation bound, no independently validated structural QE/CBL effect sizes, no final BGS truth, no posterior/convergence claim, no paper-error claim. |
| artifact | D318 package under `08_foundation_model/bgs_d318_same_surface_official_mask_occbin_comparator_preflight_2026_07_02/`. |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | promotion status |
| --- | --- | --- | --- | --- | --- |
| selected surface = D285 active-lambda runtime | D283/D285/D293 | D293 surface of record for restricted code bridge | full BGS surface still blocked | compare generated adapter to D285 source hash | reviewed restricted baseline |
| residual path = D286 `active_lambda_mode` NPZ | D286 only accepted extraction point | finite residual/init/pars and baseline pydsge replay flag-free | pydsge residual units may not equal Dynare deterministic shocks | shock summary plus small syntax/runtime probe | hypothesis input |
| masks = author script cumulative masks | `projectlib_counterfactuals_raw.py` | official visible mask witness | mask timing may depend on pydsge date index or stored-shock object | encode exact shock names and 2007Q4 offset with recorded assumptions | source-backed hypothesis |
| Dynare initial state = zero steady state unless explicitly mapped | D317 adapter behavior | initial-state mapping is not yet solved; zero-state run tests constructibility only | path cannot be same-object vs D286/pydsge extraction | report D286 init norm and classify as blocker if material | convenience preflight, not promotion |
| OccBin check-ahead horizon = 64 for 185-period run | D286 stronger horizon used k=64 | bounded but closer to D286 stronger screen than 8-period smoke | may miss later anticipated regime switches | record horizon and rerun one baseline with larger horizon only if cheap and needed | hypothesis |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D318 starts from D285/D286/D317, not historical D8-D10 old-candidate OccBin files. |
| proxy treated as promotion | PASS WITH GUARD: a finite Dynare/OccBin run is constructibility evidence only until same-object initial state, shock units, headline extraction, and error-bound tests pass. |
| missing stop condition | PASS: stop with a precise blocker if parse/runtime/extraction/initial-state/mask/units fail; otherwise hand off to exactness-bound comparison. |
| unfair comparison | PASS: pydsge stored-shock replay, Dynare deterministic shock-path run, and author-output replay are kept as separate evidence classes. |
| stale context | PASS: D317 is explicitly cited as adapter smoke only; D286 is the live residual-path object. |
| artifact irrelevance | PASS: required artifacts are generated `.mod` files, run logs, shock/mask ledger, comparator summary, route verdict, and D293/report updates only if gate wording changes. |

Audit verdict:

```text
D318_PLAN_AUDIT_PASS_CONSTRUCTIBILITY_ONLY_NO_STRUCTURAL_PROMOTION
```

## Work Order

1. Create a package-local D318 run directory and copy/hash the D285 runtime and
   D286 residual path inputs.
2. Generate a bounded shock-path syntax probe from D286 residuals.
3. Generate baseline and official-mask Dynare/OccBin adapter `.mod` files on
   the selected active-lambda surface.
4. Run bounded Dynare/OccBin diagnostics for baseline and official masks only
   if the syntax probe passes.
5. Extract lower-bound binding, clamp, finite-path, and headline-variable
   diagnostics.
6. Write a route matrix, phase result, node card, and senior-PI readout.
7. Patch D293 and the human monograph only if D318 materially changes the OBC
   gate wording or creates a new exactness-bound next frontier.

## Allowed

- Package-local generated `.mod`, `.m`, `.npz`, `.json`, `.tsv`, and log files.
- Bounded Dynare/OccBin commands with explicit timeouts.
- Source/code inspection and hashes.
- D293/report patch if D318 changes the committee blocker.

## Forbidden

- Source YAML/data/model edits.
- Branch deletion.
- Unbounded posterior, MCMC, optimizer, or broad shock extraction.
- Claiming exact structural QE/CBL effects from a preflight run.
- Calling a zero-initial-state Dynare path a same-object replay of D286/pydsge
  unless initial-state and shock-unit contracts are actually proven.
