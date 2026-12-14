# BGS D47 L68-A/L68-B Executable Branch Synthesis Plan

Date: 2026-06-19

Master-program row: `0.859EI`

Protocol: `SUPERVISED_TIMED_WORKER_EXECUTION_PROTOCOL`

## Objective

Use the D46 L68-A package-local pydsge pass, D43 official L68-B pydsge pass,
D44 semantics audit, D45A branch-lane decision, and D17-D24 Dynare branch
evidence to decide the next final-model gate.

The operational D47 step is a bounded matched comparator: create package-local
L68-A and L68-B YAML/data copies, collect a common finite-start set accepted by
both branches, run identical 5-step pydsge mechanics pilots for both branches,
and synthesize the result with the source/Dynare evidence.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Given D46, can L68-A and L68-B be compared under a common pydsge setup/start/runtime contract, and does that evidence justify a final-candidate-with-limits decision or a finite-family/non-identifiability endpoint? |
| exact baseline/comparator | L68-A package-local branch from D46 versus official L68-B YAML branch from D43/D44, with identical data, setup code, common finite starts, 108 walkers, and 5 stored MCMC steps. |
| primary criterion | Both branches load with the same observable/dimension contract, a common 108-start set finite under both branches is collected within 512 attempts, both 5-step backends are readable with all finite stored log-probs and nonzero accepted moves, and source/Dynare/pydsge evidence is summarized without overclaiming. |
| veto diagnostics | source YAML/data/model edit; L68 variant diff touches more than the one line-68 row; setup contract mismatch; common finite starts cannot be collected; either backend unreadable; nonfinite stored log-probs; zero accepted moves; unbounded MCMC; branch truth or final BGS truth overclaimed. |
| explanatory diagnostics | source/local hashes, one-row diff, common-start acceptance table, same-start log-prob summary, per-branch backend summaries, D43-D46 comparison table, D22/D24/D45A source-Dynare-runtime synthesis table. |
| not concluded | no posterior validity, convergence, parameter estimates, pydsge-Dynare equivalence, source erratum, final BGS truth, QE/counterfactual/shock extraction, or headline result. |
| preserving artifact | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d47_l68a_l68b_executable_branch_synthesis_2026_06_19/`. |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | promotion status |
| --- | --- | --- | --- | --- | --- |
| common finite starts | D46 shared-start warning; D43 finite-start filtering | isolates branch runtime differences from different start sets | common set may select a benign prior subset | record attempts/rejections and same-start log-probs | diagnostic comparator |
| 5 pydsge steps | D46 passed 5-step L68-A; bounded runtime | gives fair branch mechanics comparison inside authorization | too short for posterior ranking | hard non-claims; all finite and acceptance only | mechanics diagnostic only |
| `bgs-pydsge-py38` | D37-D46 | known working historical pydsge lane | environment-specific behavior | record Python/env in result JSON | reviewed runtime lane |
| L68-A row substitution | D45A/D46 | branch-preserving package-local variant for planning-leading candidate | not official author YAML | one-row diff and source hash audit | hypothesis branch |
| L68-B official YAML | D43/D44 | official executable author-code comparator | not source-static planning-leading lane | branch label and non-claim rows | comparator branch |

## Skeptical Plan Audit

| audit item | verdict |
| --- | --- |
| wrong baseline risk | PASS: D47 compares L68-A to the official L68-B comparator instead of treating either as truth. |
| proxy metric risk | PASS: short sampler mechanics can only support executable viability, not posterior validity or branch truth. |
| missing stop conditions | PASS: common-start collection, 5-step cap, source-hash check, backend checks, and non-claim boundaries are explicit. |
| unfair comparison | PASS: both branches use identical local data, setup code, common starts, sampler move, walker count, and step count. |
| hidden assumptions | PASS_WITH_LIMITS: common finite starts and historical pydsge stack are recorded as diagnostics, not promoted defaults. |
| artifact-answer mismatch | PASS: the artifacts directly answer whether D46/D43 are comparable enough for the next final-model gate. |

Execution may proceed under the user-authorized supervised D46/D47 debugging envelope.

## Work Blocks

| block | action | pass condition |
| --- | --- | --- |
| D47-0 | package scaffold, plan, source-copy/hash audit | source hashes recorded and unchanged |
| D47-1 | local L68-A/L68-B YAML/data copies and diff | one-row line-68 replacement only |
| D47-2 | setup both branches and collect common finite starts | same dimensions/observables; 108 common finite starts |
| D47-3 | run 5-step mechanics for both branches | readable backends; finite log-probs; nonzero accepted moves |
| D47-4 | branch synthesis | final-candidate-with-limits, finite-family endpoint, or named blocker |
| D47-5 | close record and master update | senior-PI readout and exact next frontier |

## Forbidden Claims And Actions

- No source YAML/data/model edits.
- No branch deletion.
- No external disclosure.
- No unbounded posterior/MCMC.
- No final BGS truth claim unless the final-candidate criteria in the D47 close
  record pass.
- No pydsge-Dynare equivalence claim.
- No QE/counterfactual/shock-extraction/headline claim.
