# BGS D330 Active-Lambda Dynare Same-Parameter Replay Plan

Date: 2026-07-02

## Phase Objective

Repair the D329 cross-surface blocker by regenerating the package-local Dynare
OccBin comparator on the exact D286 pydsge active-lambda primitive parameter
vector, then rerun a bounded same-surface parameter and transition-row replay.

This phase is a runtime/evidence repair node only. It does not edit source
YAML, source data, source Dynare files, or pydsge package code.

## Entry Conditions

- D327 and D328 reruns use the D286 active-lambda pydsge parameter vector.
- D329 found that D319 Dynare artifacts use a stale/cross-surface parameter
  vector, so D325-D328 coefficient mismatches cannot yet be interpreted as
  pydsge-vs-Dynare solver disagreement.
- D318/D319 already provide package-local Dynare/OccBin construction and
  nonzero-initial-condition machinery.

## Evidence Contract

Question: If Dynare is regenerated on the exact D286 active-lambda primitive
parameter vector, do the primitive parameters, derived bank constants, and
first-step decision-rule rows become a meaningful same-surface comparison?

Baseline/comparator:

- pydsge D286 active-lambda model after
  `mod.set_par(pars[0], l_max=3, k_max=16)`;
- D318 package-local active-lambda Dynare `.mod` adapter as the template;
- D319 exact-name and lag-aware nonzero-initial-state injection method.

Primary criteria:

- all 66 pydsge primitive parameters are written into the D330 `.mod` before
  derived Dynare parameter formulas;
- generated Dynare `M_.params` matches pydsge primitive parameters and selected
  derived bank constants within numerical tolerance;
- at least one bounded nonzero-init Dynare/OccBin branch runs finite;
- same-surface transition-row coefficient replay is written for exact-name and
  lag-aware branches when available.

Veto diagnostics:

- pydsge D286 active vector cannot be loaded;
- primitive assignment patch does not cover the pydsge primitive vector;
- Dynare preprocessor or bounded Octave run fails;
- generated Dynare `M_.params` still differs materially from pydsge active
  primitives or derived bank constants;
- transition replay is attempted before same-surface parameter evidence exists.

Explanatory diagnostics:

- primitive assignment patch table;
- Dynare run summary;
- primitive and derived parameter comparison tables;
- bank-structural coefficient comparison;
- first-step row alignment and top coefficient-difference tables;
- phase result, node card, and senior-PI readout.

Nonclaims:

- no final BGS replication;
- no exact OBC validation;
- no published-paper error accusation;
- no posterior or convergence claim;
- no structural QE/CBL effect-size validation;
- no claim that pydsge and Dynare implement identical OBC algorithms.

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D330 directly repairs D329's wrong-parameter-surface baseline before comparing rows. |
| proxy promotion | PASS: a finite Dynare run and parameter match only unlock coefficient replay; they do not certify final replication. |
| hidden assumption | PASS: the primitive patch is recorded row by row and must occur before derived formulas. |
| stale context | PASS: D330 uses D286 NPZ and D318 template, but writes a fresh D330 package-local `.mod` and result objects. |
| unfair comparison | PASS: pydsge and Dynare are compared only after the generated `M_.params` surface is audited. |
| artifact irrelevance | PASS: output tables answer the D329 blocker and the immediate D325 replay question. |
| stop condition | PASS: stop as missing input, patch failure, runtime failure, parameter mismatch, or same-surface replay classification. |

Audit verdict:

```text
D330_PLAN_AUDIT_PASS_SAME_PARAMETER_REPLAY
```

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| D286 active vector | D286 accepted active-lambda extraction | current selected surface for pydsge evidence | restricted surface, not final full BGS | nonclaims and D329-style surface audit | baseline |
| D318 `.mod` template | D318 constructible OccBin adapter | closest package-local Dynare comparator | template may carry stale primitive assignments | overwrite all pydsge primitives and audit generated `M_.params` | reviewed default |
| overwrite before derived formulas | D329 blocker and Dynare driver order | derived constants must recompute on active vector | late overwrite would preserve stale bank constants | patch-position and parameter-table checks | required default |
| exact-name and lag-aware initial mapping | D319 | keeps the earlier state-mapping hypotheses separated | lag-aware mapping could conflate timing semantics | separate branch outputs and nonclaims | hypothesis |
| bounded 185/64 OccBin horizon | D318/D319 | matches available D286 residual path | not a long posterior or final exactness proof | runtime summary only | diagnostic baseline |

## Command

```bash
/home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d330_active_lambda_dynare_same_parameter_replay_2026_07_02/run/d330_active_lambda_dynare_same_parameter_replay.py
```

## Stop Conditions

- Stop and write a blocker if the primitive vector cannot be loaded or patched.
- Stop and write a blocker if Dynare/Octave cannot generate finite same-surface
  artifacts.
- Stop and write a blocker if generated Dynare parameters still mismatch
  pydsge active parameters.
- If parameters match but row coefficients still differ, close D330 with a
  solution/linearization mismatch and route the next node to same-surface
  solution-matrix/equation-row inspection.
