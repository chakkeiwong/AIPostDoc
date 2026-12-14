# BGS D53 Bounded Posterior/Convergence Ladder Protocol

Date: 2026-06-19

Master-program row: `0.859EQ`

Protocol: `SUPERVISED_TIMED_WORKER_EXECUTION_PROTOCOL`

Package:
`docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d48_policy_qe_cbl_validation_after_d47_2026_06_19/`

## Objective

Convert the remaining final-report gaps after D52 into a bounded execution
path. D53 does not itself run posterior sampling. It defines the next
posterior/convergence ladder and the evidence required before a final BGS
report can claim anything stronger than executable mechanics.

D52 established that the two benchmark lanes can carry a 50-step stored pydsge
backend. D53 asks what additional posterior/convergence evidence is needed
before shock extraction, counterfactual replication, or final-report model
claims can be considered.

## Remaining Final-Report Gap Map

| gap | current status | required evidence class | planned row |
| --- | --- | --- | --- |
| final model identity | L68-A is planning-leading; L68-B remains official YAML comparator | final report must either retain finite-family ambiguity or cite a new source/code/posterior/counterfactual discriminator | D56/D57 |
| posterior/convergence | D52 is 50-step posterior-entry only | bounded longer ladder with readable diagnostics, acceptance, finite log-probs, split-chain summaries, and honest convergence/non-convergence verdict | D54 |
| pydsge-Dynare equivalence | partial Dynare and pydsge evidence exist, but no equivalence certificate | equation/path/alignment audit or explicit non-equivalence/no-certification sidecar | D55 |
| shock/counterfactual replication | not run | only after D54 passes a declared posterior/convergence threshold or after a declared mechanics-only nonclaim route | D56 |
| QE/CBL headline validity | activated lanes are diagnostic non-benchmark variants | benchmark endogenous-QE and headline claims remain blocked unless posterior/counterfactual criteria pass | D56/D57 |
| final report synthesis | scattered evidence exists | one reader-facing final report with candidate table, source/code/math/runtime evidence, unresolved ambiguities, and final/non-identifiability verdict | D57 |

## Evidence Contract For D54

| field | contract |
| --- | --- |
| question | Can the two benchmark lanes run the next bounded posterior/convergence ladder rung with checkpointed artifacts and diagnostics strong enough to decide whether posterior/counterfactual work is justified? |
| baseline/comparator | D52 two-lane 50-step posterior-entry preflight: both benchmark lanes passed `50 x 108 x 54` backends with all log-probs finite and acceptance around 16-17 percent. |
| primary criterion | A supervised, detached/checkpointed run produces readable per-lane backends and diagnostic summaries for the declared next rung; all stored log-probs finite; nonzero movement; acceptance not pathologically low; diagnostics are sufficient to classify the rung as `posterior_ladder_pass_with_limits`, `posterior_ladder_mechanics_only`, or `posterior_ladder_blocked`. |
| veto diagnostics | source YAML/data/model edit; activated lanes treated as benchmark posterior evidence; backend unreadable; shape mismatch; any stored log-prob nonfinite; zero movement; timeout without checkpoint/readout; missing artifact ledger; overclaiming convergence or posterior validity from a short ladder; branch demotion without source/scientific authority. |
| explanatory diagnostics | acceptance, walker zero-accept counts, first/last log-prob windows, trace windows for selected parameters, split-chain summaries, rough ESS/R-hat if statistically meaningful for the rung, wall time, source hash audit, progress ledger. |
| not concluded by D54 alone | no final BGS model, no branch truth, no production posterior, no parameter estimates for scientific use, no shock extraction, no counterfactual, no QE headline claim, no pydsge-Dynare equivalence. |
| preserving artifacts | D54 plan/work order, runner, tmux/log or equivalent progress ledger, result JSON, backend summary, diagnostics TSV/MD, close record, senior-PI readout. |

## D54 Recommended Runtime Ladder

D52 showed that 50 steps over two benchmark lanes took about 63 minutes. The
next rung should be a real supervised long-run work order, not an ordinary
foreground chat command.

| rung | lanes | steps | expected role | stop rule |
| --- | --- | ---: | --- | --- |
| D54-A | `l68a_benchmark`, `l68b_benchmark` | 100 | first longer checkpointed ladder rung | stop after diagnostics; do not auto-run 250 if vetoes fire |
| D54-B | same lanes | 250 | only if D54-A passes mechanics and diagnostics are interpretable | requires patched continuation note or explicit row update |
| D54-C | same lanes | 500 | only if D54-B shows stable runtime and nonpathological diagnostics | requires separate execution contract |

The default immediate execution after D53 should be D54-A only. D54-A may use
fresh common finite starts or a documented resume/continuation policy from D52,
but the choice must be stated before runtime. If using D52 backends as warm
starts is unsupported or scientifically unclear, use fresh starts.

## Minimum D54-A Runtime Contract

| choice | D54-A setting |
| --- | --- |
| environment | `bgs-pydsge-py38` |
| execution mode | detached/checkpointed local run or foreground run with explicit progress ledger; detached preferred |
| timeout | at least 14400 seconds for 100-step two-lane run unless a shorter pilot is justified |
| lanes | benchmark L68-A and official L68-B only |
| starts | 108 common finite starts; source recorded as fresh or D52-derived |
| backend | fresh D54-A package-local HDF files |
| progress cadence | ledger entry at start, after common-start collection, after each lane starts/ends, and at close; wall-clock heartbeat if detached |
| diagnostics | backend shape, finite log-probs, accepted moves, zero-accept walkers, first/last log-prob windows, selected-parameter trace windows, rough split-chain summaries |
| non-claims | no posterior validity or convergence unless the declared diagnostics genuinely support that narrower verdict |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | promotion status |
| --- | --- | --- | --- | --- | --- |
| benchmark lanes only | D51-D52 | Final report needs L68-A versus official L68-B benchmark evidence before activated diagnostics. | Activated QE variants could be mistaken for benchmark posterior evidence. | Branch list and result manifest. | endpoint-preserving scope |
| 100-step D54-A | D52 runtime scaling | Doubles D52 step count while keeping runtime bounded and diagnostically useful. | Still too short for formal convergence. | Non-claims and diagnostics classified as ladder evidence only. | bounded posterior-ladder rung |
| detached/checkpointed execution | D52 took 62.7 minutes | Prevents connection loss and gives senior-PI style supervision interval. | Detached worker may drift without ledger. | Required progress ledger and close record. | execution-control default |
| rough split-chain diagnostics | convergence gap | Gives early signal without pretending full convergence. | R-hat/ESS may be meaningless for short chains. | Label diagnostics as rough/explanatory unless thresholds are declared and met. | explanatory unless promoted by D54 |
| preserve L68-B comparator | D51 source boundary | Official YAML comparator remains live. | Premature branch demotion. | Non-demotion veto. | hard boundary |

## Skeptical Plan Audit

| audit item | verdict |
| --- | --- |
| wrong baseline risk | PASS: D54 is explicitly based on D52, not on activated diagnostic lanes. |
| proxy metric risk | PASS_WITH_LIMITS: acceptance and finite log-probs are veto/mechanics diagnostics; they do not certify posterior validity. |
| missing stop conditions | PASS: each rung stops at diagnostics; D54-A does not auto-authorize D54-B/C. |
| unfair comparison | PASS: L68-A and L68-B use common starts, same data, same move class, and same diagnostics. |
| hidden assumptions | PASS_WITH_LIMITS: pydsge shims, DIME move, start policy, and short-chain diagnostics are recorded as assumptions. |
| stale context | PASS: D52 completed today and is the immediate baseline. |
| artifact-answer mismatch | PASS: D54 artifacts answer posterior-ladder feasibility and diagnostics only, not final-report truth. |
| endpoint drift | PASS: every D54/D55/D56/D57 successor maps to a named final-report gap. |

## Successor Rows Needed After D54

| row | purpose | entry condition |
| --- | --- | --- |
| D55 pydsge-Dynare alignment certificate or non-certificate | decide whether final report can compare pydsge posterior evidence to Dynare candidate evidence | D54-A close plus existing Dynare/pydsge artifacts |
| D56 shock/counterfactual authorization gate | authorize or block shock extraction/counterfactual replication | D54 posterior-ladder verdict and D55 alignment status |
| D57 final report assembly | produce final reader-facing report or honest non-identifiability report | D54-D56 close records plus source/math/code/runtime table |

## Forbidden Claims And Actions

- No source YAML/data/model edits.
- No branch deletion or branch demotion.
- No activated-lane benchmark posterior claim.
- No production posterior validity, convergence, parameter-estimate, shock,
  counterfactual, QE headline, pydsge-Dynare equivalence, branch truth, or final
  BGS-model claim unless a later row's declared criteria pass.
- No unbounded posterior/MCMC run.

## D53 Close Condition

D53 closes when the master program records D54-D57 as the explicit remaining
final-report path and the D54-A evidence contract is ready for execution. D53
does not itself authorize D54-A runtime unless the PI explicitly instructs
execution after reviewing or accepting this protocol.
