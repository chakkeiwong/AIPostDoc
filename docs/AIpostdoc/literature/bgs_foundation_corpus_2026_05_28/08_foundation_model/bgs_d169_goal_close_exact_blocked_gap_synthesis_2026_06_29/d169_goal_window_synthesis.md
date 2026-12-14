# D169 Goal-Window Synthesis

Verdict: `D169_GOAL_WINDOW_CLOSED_WITH_EXACT_REMAINING_BLOCKERS`

This synthesis closes the current execution window. It does not close the BGS
project.

## What Is Stronger Now

The official-mask exact-OBC blocker is no longer a vague warning.

The evidence now says:

1. The author-output path reproduces the headline counterfactual numbers as
   stored/runtime output.
2. The official cumulative masks still do not pass exact structural OBC
   validation.
3. The official-mask diagnostics contain 145 lower-bound flag events.
4. 74 of those events are binding-dominant.
5. D163 exported the full pre-state, shock, and selector `q` vectors for those
   74 events.
6. D164 independently rescanned the exported vectors and found zero exact
   candidates for all 74 events, while preserving a failed full-vector
   diagnostic equality check.
7. D165 reconciled the failed full-vector equality check: the mismatches are
   inactive family-1 diagnostic entries at `l=0`, where pydsge does not check
   family 1.
8. D167 verified that the exported `q` vector is the same timing object pydsge
   passes into the lower-bound selector: pre-transition state tail plus current
   masked shock. All 74 runtime `(l,k,flag)` tuples replay.
9. D168 wrote this into a 202-page human-readable PDF.

Current reading copy:

`docs/AIpostdoc/thesis_snapshots/bgs_d168_human_monograph_after_q_vector_timing_audit_2026_06_29/bgs_human_derivation_monograph_d168.pdf`

## What Is Still Blocked

The final committee submission is still blocked by missing positive evidence,
not by missing prose.

The remaining blockers are:

1. **Full-path exact OBC comparator.** Event-level source-faithful checks are
   strong, but they do not replace a full counterfactual path comparator. We
   still need either an accepted exact official-mask regime path or an
   independent timing-aware OccBin/Dynare comparator.
2. **Official effect-size validation.** The reported headline effects are
   reproducible as author-output objects, but not yet validated as exact
   structural OBC effects.
3. **Final candidate model decision.** The active-liquidity/full-surface
   boundary remains a model-design and posterior-evidence issue.
4. **Publication-grade posterior evidence.** The current package has bounded
   mechanics and local bridge evidence, not a full multi-chain posterior
   convergence and economic-moment package.
5. **Independent regeneration pipeline.** We still do not have a fresh
   end-to-end pipeline from model, data, posterior objects, shocks, and policy
   masks to the paper's counterfactual quantities.
6. **Independent synthetic-data or known-truth validation.** D143 found no
   accepted synthetic-data or known-truth recovery test for the selected
   restricted B16 surface. Mechanics scaffolds and a one-point same-surface
   likelihood bridge do not prove that pydsge and Dynare recover or evaluate a
   known data-generating process correctly.

## What Should Not Be Claimed

Do not claim:

- the BGS paper is wrong;
- the official cumulative-mask effect sizes are exact structural OBC effects;
- the event-level comparator is a full counterfactual comparator;
- the final candidate model is settled;
- the current implementation has passed an independent known-truth synthetic
  validation;
- the report is committee-ready.

The current strongest claim is:

```text
The public author-output counterfactual is reproducible as stored/runtime
output, but the official cumulative-mask paths remain approximation objects
under the current exact-OBC evidence. The event-level blocker is source-timing
faithful and cannot be dismissed as a shifted-vector artifact.
```

## Next Source-Backed Node

The next meaningful node is not another monograph refresh. It is a
full-path-comparator feasibility node:

```text
D170 timing-aware full-path official-mask OBC comparator feasibility
```

Minimum D170 question:

Can we build a small, source-faithful full-path comparator that applies the
same official masks and lower-bound inequalities over the whole path, rather
than only event by event?

D170 should start by deciding whether the comparator is:

1. a pydsge-internal exact-spell replay with forced candidate path audit;
2. a Dynare/OccBin comparator;
3. an approximation-only report boundary with a formal reason that a full-path
   comparator is infeasible under current source evidence.

The promotion gate should be severe: no effect-size validation unless the
whole path passes the declared lower-bound inequalities.

In parallel, D170 or its immediate successor must open a synthetic known-truth
validation node for the selected restricted candidate unless the source/code
inspection proves that such a node cannot be built without crossing a
forbidden boundary. That node must not be conflated with D56B-style synthetic
mode scaffolding.
