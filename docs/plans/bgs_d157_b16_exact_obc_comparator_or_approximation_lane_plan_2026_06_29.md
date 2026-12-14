# BGS D157 B16 Exact OBC Comparator Or Approximation Lane Plan

Date: 2026-06-29

## Objective

Resolve the D153-D156 counterfactual blocker as far as possible without source
edits or overclaiming.

D157 asks whether the official B16 cumulative counterfactual masks can be
validated as exact OBC paths under an accepted comparator or under a stronger
package-local exact-regime diagnostic. If they cannot, D157 must produce the
human-readable report lane: author-code runtime reproduction only, not validated
structural counterfactual effect sizes.

## Evidence Contract

Scientific question:

Can the official cumulative masked B16 counterfactual paths support
publication-grade structural effect-size claims?

Baseline:

- D139A: B16 pydsge and a package-local Dynare replay are consistent at the
  likelihood surface, but D139A explicitly does not cover shock extraction or
  counterfactual readiness.
- D152: official cumulative masks run and return finite arrays under author
  style `mod.simulate`.
- D153: official masked paths contain pydsge OBC flag `1` events; every flagged
  event has zero exact `(l,k)` candidates under tested source-default and
  bounded diagnostic horizons.
- D154: author code discards the flag return; method sources do not justify
  treating flagged paths as publication-grade structural counterfactuals.
- D155: forced closest-regime paths are finite but materially different from
  endogenous pydsge fallback paths.

Primary promotion/pass criterion:

At least one source-backed route must validate each official masked path:

1. an accepted Dynare/OccBin BGS counterfactual comparator with matching model,
   shocks, observables, and masks; or
2. a package-local pydsge exact-regime diagnostic showing that all official
   masked flag events disappear under a justified horizon/tolerance and that the
   resulting paths are materially close to the author-style paths.

Veto diagnostics:

- Any remaining zero-exact-candidate event under the tested stronger diagnostic
  blocks structural effect-size claims.
- Any material path difference between the author-style fallback path and an
  exact/forced-regime diagnostic blocks effect-size claims.
- Absence of an accepted BGS Dynare/OccBin comparator blocks comparator-based
  validation.
- The existing D139A likelihood bridge cannot by itself validate OBC
  counterfactuals.

Explanatory diagnostics:

- dominant violated regime inequality for each flagged event;
- minimum tolerance needed to accept the best `(l,k)` candidate;
- horizon sensitivity beyond D153;
- proximity of fallback `(l,k)` to best candidate;
- availability of local Dynare/OccBin assets.

Nonclaims:

- no source YAML/data/model/package edits;
- no unbounded posterior/MCMC;
- no final BGS truth claim;
- no claim that the published paper is wrong;
- no final counterfactual effect-size interpretation unless the primary
  criterion passes;
- no committee-ready report claim from governance artifacts alone.

Artifact preserving the result:

`docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d157_b16_exact_obc_comparator_or_approximation_lane_2026_06_29/`

## Skeptical Plan Audit

Wrong baseline risk:

D157 must start from the accepted B16 pydsge extraction and the D153-D155 flag
evidence, not from older candidate `.mod` files or residual-only branches.

Proxy-metric risk:

Finite simulated arrays, a small likelihood gap, or an available Dynare replay
are not counterfactual validation unless the OBC regime path itself is
validated.

Artifact-answer mismatch risk:

A new table of files would not answer the PI's question. The close record must
state whether the official counterfactual effect sizes are validated, blocked,
or only author-code-approximated.

Comparator risk:

The repo contains a package-local B16 Dynare likelihood replay and a generic
Dynare OccBin example, but no accepted BGS Dynare/OccBin counterfactual
comparator is known at plan time. If inspection confirms this, D157 must not
pretend that the likelihood replay is an OccBin comparator.

Default and assumption audit:

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| B16 pydsge setup | D149-D152 accepted setup | current runnable source-faithful path | accidental different model | import D149 setup and D151 extracted paths | reviewed baseline |
| official masks | author counterfactual script and D152 | exact target of current blocker | wrong shock/date semantics | reuse D152 mask construction | reviewed baseline |
| horizons `(3,16)`, `(4,32)`, `(6,64)` | pydsge default, D153, stronger bounded extension | test whether finite horizon caused false flags | large horizon may be slow and still not prove infinite-horizon exactness | record preprocessing/runtime and stop on timeout/error | diagnostic only |
| exactness tolerance ladder | D153 zero-tolerance regime inequalities | distinguishes numerical near-boundary from material violations | relaxed tolerance could falsely certify exactness | report minimum required tolerance and dominant failed constraint | explanatory only unless tolerance is tiny and source-justified |
| Dynare/OccBin comparator inspection | D139A, local OccBin example, repo assets | determine whether comparator validation is feasible now | confusing likelihood replay with OccBin simulation | asset table and comparator status | gate |

Audit verdict:

```text
D157_PLAN_AUDIT_PASS_FOR_BOUNDED_EXACT_OBC_VALIDATION_OR_APPROXIMATION_LANE
```

## Work Order

1. Create D157 package artifacts.
2. Inspect local comparator assets: D139A bridge, generic OccBin example, and
   BGS `.mod`/YAML candidates.
3. Reuse the accepted B16 nonlinear pydsge setup and D151 extracted paths.
4. For official masks and ranks 0-3, rerun exact-candidate diagnostics at
   source-default and stronger bounded horizons.
5. For every flagged event, compute the minimum tolerance needed to accept the
   best candidate and identify the dominant violated regime inequality.
6. Compare author-style fallback paths against the closest exact/near-exact
   diagnostic path only as explanatory evidence.
7. Close with one of:

```text
D157_EXACT_OBC_VALIDATION_PASS_COUNTERFACTUAL_GATE_REOPENED
D157_EXACT_OBC_VALIDATION_BLOCKED_APPROXIMATION_ONLY_REPORT_LANE
D157_BLOCKED_BY_MISSING_INPUTS_OR_RUNTIME_ENVIRONMENT
```

## Required Commands

Run with the BGS pydsge environment:

```text
/home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d157_b16_exact_obc_comparator_or_approximation_lane_2026_06_29/run/d157_b16_exact_obc_comparator_or_approximation_lane.py --draws 4
```

## Stop Conditions

- missing required D149/D151/D153/D155 artifacts;
- environment cannot import accepted B16 pydsge setup;
- stronger diagnostic runtime exceeds bounded command timeout;
- exact validation fails, in which case write the approximation-only report lane
  instead of asking for PI input.
