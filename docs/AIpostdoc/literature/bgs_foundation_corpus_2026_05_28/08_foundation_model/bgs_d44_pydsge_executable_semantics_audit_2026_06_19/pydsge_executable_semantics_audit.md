# D44 pydsge Executable-Semantics Audit

Date: 2026-06-19

Plan:
`docs/plans/bgs_d44_pydsge_executable_semantics_audit_plan_2026_06_19.md`

Verdict:

`CLOSED_PASS_WITH_LIMITS_D44_PYDSGE_EXECUTABLE_SEMANTICS_AUDIT`

## Purpose

D43 proved that the BGS pydsge author-code lane can run a bounded 10-step stored
MCMC mechanics pilot. D44 asks the next endpoint-backward question:

```text
What model did D43 actually sample?
```

The answer is not simply "the BGS model." The runnable pydsge lane is the
official BGS YAML/data/script witness under a historical Python 3.8 package
stack, but several source/implementation branches and replication-script
divergences remain live.

## Inputs Inspected

| source | role |
| --- | --- |
| `bgs_rnk_exo.yaml` | runnable pydsge model specification sampled by D43 |
| `projectlib_bgs_estimation_script_raw.py` | author-script witness for setup and MCMC sequence |
| `projectlib_qe_bgs_readme.md` | replication-package witness and exact-replication package notes |
| D37-D38 results | pydsge parse/data/load/pre-MCMC setup evidence |
| D43 result package | 10-step sampler mechanics evidence |
| `bgs_delta_ambiguity_atlas.md` | source-led BGS delta/ambiguity comparator |
| `bgs_yaml_paper_branch_witness_map.md` | YAML-as-target-witness and branch map |
| D29 branch source-authority ledger | L64/L68/EQ8 promotion blocker status |

No new runtime was executed in D44.

## Main Finding

D43 sampled the official BGS pydsge YAML lane, but this lane is not identical to
the current planning-leading Dynare candidate `cand_l64a_l68a_eq8a`.

The branch comparison is:

| branch | D43 pydsge/YAML lane | planning-leading Dynare candidate | consequence |
| --- | --- | --- | --- |
| L64 | L64-A, code/Euler negative lagged deposit-rate term at YAML line 64 | L64-A | agreement, but printed C.75 and L64-C remain unresolved |
| L68 | L68-B, YAML total `k,b` asset base at YAML line 68 | L68-A, source-static bank-held `kb,bb` branch | mismatch; D43 cannot validate `cand_l64a_l68a_eq8a` as written |
| EQ8 | EQ8-A, BGS/YAML investment-shock factor at YAML lines 45 and 104 | EQ8-A | agreement, but SW/Pfeifer no-factor remains predecessor comparator |

This is the most important D44 conclusion. A pydsge sampler pass is meaningful
author-code evidence, but it is not direct validation of the planning-leading
Dynare candidate because of the L68 branch mismatch.

## Executable Semantics Map

Detailed row-level anchors are preserved in:

```text
yaml_anchor_semantics_table.tsv
```

The executable YAML includes:

- SW-style macro backbone and household split;
- GK/BGS bank block with L64 and L68 branch-sensitive equations;
- BGS factor version of the capital law;
- fiscal and market-clearing rows for household, bank, and QE holdings;
- flexible-price block and output gap;
- QE, CBL, and bank shock processes;
- constrained-rate pydsge structure with `constrained: [r]` and `constraint: r = rn`;
- 11 observables loaded over 1973Q1-2019Q4 in D37-D43;
- 54 prior parameters used by the pydsge setup and finite-start sampler.

## Author-Script Divergences

Detailed divergences are preserved in:

```text
author_script_divergence_table.tsv
```

The most important divergences are:

- D38-D43 omit the author-script `use_prior_transform=True` because the local
  BGS-tagged package path rejects it.
- D43 uses finite-start filtering after D39-D40 found rare `-inf` prior starts.
- D43 uses 108 walkers and 10 steps, not the author script's 200 walkers and
  2500 steps.
- D43 does not extract posterior draws, shocks, counterfactuals, IRFs, or
  summary tables.

These divergences are appropriate for a mechanics/debugging pilot but prevent
exact replication, posterior, or scientific claims.

## Claim Ladder After D43/D44

| claim class | status after D43/D44 | reason |
| --- | --- | --- |
| pydsge parse/data/setup mechanics | `SUPPORTED_WITH_LIMITS` | D37-D38 passed in `bgs-pydsge-py38`; Python 3.10 remains nonleading/failing |
| short sampler mechanics | `SUPPORTED_WITH_LIMITS` | D43 backend shape, finite log-probs, and acceptance passed |
| pydsge executable-semantics identity | `PARTIALLY_MAPPED` | D44 maps YAML anchors and branch implications |
| pydsge validates `cand_l64a_l68a_eq8a` | `BLOCKED` | D43 YAML lane uses L68-B; candidate uses L68-A |
| final BGS model | `BLOCKED` | L64-B/L64-C/L68/EQ8 source boundaries and method/measurement validation remain |
| posterior validity or convergence | `NOT_ESTABLISHED` | only 10 steps, no diagnostics for convergence |
| QE/counterfactual/headline replication | `NOT_ESTABLISHED` | no posterior extraction, no counterfactual scripts, no shock decomposition |

## Next Debugging Frontier

D44 changes the next debugging plan. The next step should not be a blind longer
MCMC run. It should choose one of two endpoint-relevant paths:

1. `D45A_PYDSGE_L68_SOURCE_VS_YAML_BRANCH_DECISION_GATE`

   Decide whether the author-code pydsge lane should be treated as the
   executable target despite L68-B, while the Dynare `cand_l64a_l68a_eq8a`
   remains source-static planning-leading; or whether we need a branch-preserving
   pydsge variant package for L68-A before comparing to the Dynare candidate.

2. `D45B_AUTHOR_CODE_REPLICATION_LADDER_PROTOCOL`

   If the target is author-code replication rather than candidate-family
   adjudication, write a protocol to move from D43 to a bounded 20/50-step or
   resume pilot while explicitly labeling it as the L64-A/L68-B/EQ8-A YAML lane,
   not `cand_l64a_l68a_eq8a`.

The safer next move for final-model work is D45A, because it resolves the
semantic mismatch before spending more sampler time.

## Non-Claims

D44 does not establish posterior validity, convergence, parameter estimates,
branch truth, final BGS model status, BGS correctness, pydsge-Dynare
equivalence, counterfactual replication, shock extraction, QE transmission
validation, or the paper's headline QE result.
