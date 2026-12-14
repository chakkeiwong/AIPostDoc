# BGS D334 Same-Surface Prefix Path Consistency Plan

Date: 2026-07-02

## Phase Objective

D334 tests whether the D286 pydsge active-lambda path and the regenerated
same-surface Dynare/OccBin path agree on horizons where Dynare's standard
`periodic_solution=false` OccBin run is known to converge. The main target is
the D333 lag-aware last-passing prefix, horizon 101. D334 also records the
diagnostic-only full 185-period `periodic_solution=true` comparison to decide
whether the remaining full-path blocker is solver-regime-cycle handling rather
than parameter-surface or shock-scaling mismatch.

This phase is package-local and diagnostic only.

## Entry Conditions

- D330 generated same-parameter Dynare artifacts from the D286 pydsge
  active-lambda parameter and shock surface.
- D331/D332 corrected stale and invalid prefix diagnostics.
- D333 exactly localized the true-prefix boundary:
  - lag-aware: last pass 101, first fail 102;
  - zero-init: last pass 103, first fail 104.
- A pydsge probe confirmed the first three lag-aware Dynare rows match pydsge
  for `y`, `c`, `i`, `Pi`, `rn`, and `r`, so a full audited prefix comparison is
  justified.

## Evidence Contract

Question: Do pydsge and same-surface Dynare/OccBin produce the same path on the
last non-periodic lag-aware prefix, and what happens if the diagnostic-only
periodic-tolerant full path is compared?

Baseline/comparator:

- pydsge D286 active-lambda simulation with `l_max=3`, `k_max=16`;
- D333 lag-aware base horizon 101 `.mat` output;
- D333 zero-init base horizon 103 `.mat` output as an initial-condition
  contrast;
- D333 lag-aware and zero-init `periodic_solution=true` horizon 185 outputs as
  diagnostic-only full-path witnesses.

Primary criteria:

- simulate the D286 pydsge path from the saved `pars/init/resid` package;
- compare common variables between pydsge and D333 lag-aware h101;
- record maximum, RMS, mean, and last-period differences for all common
  variables and for headline variables;
- pass the prefix consistency gate only if all common variables on lag-aware
  h101 match within `1e-6` max absolute difference;
- record the periodic-true full-path comparison separately and mark it
  diagnostic-only.

Veto diagnostics:

- pydsge path is nonfinite;
- D333 lag-aware h101 `.mat` is missing or nonfinite;
- common variable coverage is too thin to test the path;
- a zero-init mismatch is treated as evidence against lag-aware same-object
  consistency;
- a periodic-true match is promoted as final OBC correctness.

Explanatory diagnostics:

- pydsge simulation summary;
- common-variable path comparison TSV;
- headline comparison TSV;
- branch summary TSV;
- initial-condition contrast TSV;
- phase result, node card, and senior-PI readout.

Nonclaims:

- no final BGS replication;
- no exact full-path OBC validation;
- no published-paper error accusation;
- no posterior/convergence claim;
- no structural QE/CBL effect-size validation;
- no claim that `periodic_solution=true` is the final accepted implementation.

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: uses D286 pydsge package and D333 same-surface lag-aware output, not stale D319. |
| proxy promotion | PASS: prefix agreement is a consistency gate, not final replication. |
| hidden assumption | PASS: zero-init is explicitly an initial-condition contrast, not the same-object comparator. |
| stale context | PASS: builds on D333 exact boundary and corrected D332 h=1 bug. |
| unfair comparison | PASS: branch labels and horizons are kept separate. |
| artifact irrelevance | PASS: path comparison directly tests code consistency up to Dynare's non-periodic boundary. |
| missing stop condition | PASS: close as prefix consistent, prefix mismatch, missing input, or nonfinite path. |

Audit verdict:

```text
D334_PLAN_AUDIT_PASS_SAME_SURFACE_PREFIX_PATH_CONSISTENCY
```

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| lag-aware h101 primary comparator | D333 | last standard-Dynare non-periodic same-surface prefix matching pydsge initial state semantics | still may not prove full h185 path | periodic-true comparison recorded separately | reviewed comparator |
| tolerance `1e-6` | numerical exactness standard for generated linear paths | first-step probe matched to displayed precision; strict tolerance is appropriate | tiny floating differences could fail | also record loose counts and max/RMS values | reviewed criterion |
| zero-init h103 contrast | D333 | distinguishes initial-condition mismatch from model mismatch | could distract from primary branch | labeled explanatory only | explanatory |
| periodic-true h185 comparison | D333 and Dynare source | tells whether the remaining full path is mainly periodic-cycle handling | could mask invalid regime cycles | nonpromotion row and nonclaim | diagnostic only |

## Command

```bash
/home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d334_same_surface_prefix_path_consistency_2026_07_02/run/d334_same_surface_prefix_path_consistency.py
```

## Stop Conditions

- Stop if required D286 or D333 artifacts are missing.
- Stop if pydsge or primary Dynare path is nonfinite.
- Close after branch/path consistency evidence is written.
- Do not claim final project completion.
