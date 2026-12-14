# BGS D336 Full-Path OBC Semantic Boundary Audit Plan

Date: 2026-07-02

## Phase Objective

D336 decides what the committee report may honestly say about the remaining
full-path occasionally binding constraint boundary after D333-D335.

D333 found that the same-surface lag-aware Dynare/OccBin branch passes through
h101 and first fails at h102 under standard non-periodic OccBin. D334 and D335
then established that the last passing h101 prefix is numerically aligned with
pydsge for report purposes, while strict `1e-6` exactness remains a nonclaim.
The open question is whether the finite full pydsge path and the finite Dynare
`periodic_solution=true` full path are the same scientifically acceptable OBC
object, or whether both are diagnostic escape hatches that must remain a final
report blocker.

This phase is package-local and diagnostic only.

## Entry Conditions

- D333: lag-aware standard Dynare fails first at h102 with
  `PERIODIC_SOLUTION_NO_CONVERGENCE`; `periodic_solution=true` produces finite
  h102 and h185 diagnostic paths.
- D334: lag-aware h101 pydsge-vs-Dynare comparison passes loose `1e-2` on 75
  common variables but full h185 periodic-true Dynare differs materially from
  pydsge.
- D335: h101 prefix numerical alignment is accepted for report use, with strict
  exactness explicitly not claimed.
- D286: pydsge full path under source-default `l_max=3,k_max=16` is finite and
  returns no flags, but stronger `l_max=6,k_max=64` exactness diagnostics flag
  many official-mask and baseline events.

## Evidence Contract

Question: Is the remaining full-path OBC boundary an acceptable pydsge-Dynare
matching route, or must it stay as an exact-OBC / accepted-approximation
blocker in the committee report?

Baseline/comparator:

- pydsge active-lambda source-default path from D286;
- pydsge stronger exactness scan from D286;
- Dynare standard lag-aware h101, h102 failure, and h185
  `periodic_solution=true` diagnostics from D333;
- D334-D335 prefix alignment evidence.

Primary criteria:

- inspect pydsge OBC source semantics, especially `find_lk`, exact candidate
  search, fallback flags, and `l_max/k_max` handling;
- align pydsge no-flag periods, stronger exactness failure periods, Dynare
  first periodic-regime failure, and Dynare h185 binding periods on one
  timeline;
- quantify pydsge-vs-Dynare differences for h102 periodic-true and h185
  periodic-true paths;
- determine whether h185 `periodic_solution=true` can be promoted only if:
  - it matches pydsge on common variables within `1e-2`;
  - it does not introduce a different binding spell from the standard-prefix
    evidence;
  - stronger pydsge exactness diagnostics do not flag material candidate
    violations on the same window;
  - the source semantics show the same solution object, not just a different
    fallback convention.

Veto diagnostics:

- h185 periodic-true vs pydsge max common-variable difference above `1e-2`;
- Dynare h185 periodic-true binding spell begins after a standard prefix whose
  standard solver has already failed;
- pydsge stronger exactness scan flags fallback events with zero exact
  candidates or material violations on the same full-path window;
- source inspection identifies pydsge approximate fallback or Dynare periodic
  cycle selection as diagnostic rather than exact-equilibrium authority;
- missing required D286/D333-D335 artifacts.

Explanatory diagnostics:

- OBC algorithm source excerpt table;
- timeline of Dynare boundary, Dynare binding spell, pydsge source-default
  no-flag path, and stronger exactness failures;
- pydsge-vs-Dynare h102/h185 comparison table;
- final report blocker statement.

Nonclaims:

- no final BGS replication;
- no exact full-path OBC validation unless the gate passes;
- no acceptance of `periodic_solution=true` as final implementation unless the
  evidence contract passes;
- no posterior/convergence claim;
- no structural QE/CBL effect-size validation;
- no published-paper error accusation.

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: uses D333-D335 corrected same-surface prefix and D286 active-lambda extraction, not stale D319 paths. |
| proxy promotion | PASS: finite runtime and prefix alignment cannot by themselves certify full-path exact OBC equivalence. |
| hidden assumption | PASS: the plan explicitly checks algorithm semantics and fallback behavior before promotion. |
| stale context | PASS: includes D335 accepted prefix numerical alignment and D286 stronger exactness blocker. |
| unfair comparison | PASS: h102 and h185 periodic-true paths are labeled diagnostic and compared against the same pydsge path with horizon-matched slices. |
| artifact irrelevance | PASS: outputs directly decide report wording for the remaining OBC blocker. |
| missing stop condition | PASS: close as accepted full-path route, blocked exact-OBC route, or missing-input/runtime blocker. |

Audit verdict:

```text
D336_PLAN_AUDIT_PASS_FULL_PATH_OBC_SEMANTIC_BOUNDARY
```

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| h101 prefix as accepted baseline | D335 | last standard non-periodic prefix with numerical alignment | could be mistaken for full-path proof | nonclaim and h185 gate | reviewed baseline |
| `1e-2` full-path promotion threshold | D334/D335 | same loose path threshold used for prefix report alignment | too weak for strict exactness | strict exactness remains nonclaim | reviewed diagnostic |
| h185 full path | actual sample length in D286/D333 | committee report needs full-path status | periodic-true may be a different object | source semantics and path comparison | reviewed target |
| source-default `l_max=3,k_max=16` | pydsge estimation default and D286 | matches package/author route | can hide no exact candidate under stronger scan | D286 stronger scan timeline | baseline, not proof |
| stronger `l_max=6,k_max=64` scan | D286 | tests exactness robustness | not the author default | report as diagnostic not replacement | reviewed diagnostic |

## Command

```bash
/home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d336_full_path_obc_semantic_boundary_audit_2026_07_02/run/d336_full_path_obc_semantic_boundary_audit.py
```

## Stop Conditions

- Stop if required D286/D333-D335 artifacts are missing.
- Stop after source semantics, timeline, comparison, gate classification, phase
  result, and senior-PI readout are written.
- Do not claim final project completion.
