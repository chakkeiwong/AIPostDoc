# BGS D54-A Dual-Output 4h Posterior Ladder And Final-Report Gap Execution Plan

Date: 2026-06-19

Master-program row: `0.859ER`

Protocol: `SUPERVISED_TIMED_WORKER_EXECUTION_PROTOCOL`

Package:
`docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d48_policy_qe_cbl_validation_after_d47_2026_06_19/`

## Objective

Run a four-hour supervised D54-A block that tries to obtain two useful outputs
from the same work envelope:

1. a bounded two-lane 100-step posterior/convergence ladder verdict for the
   benchmark L68-A and official L68-B lanes; and
2. a final-report readiness/blocker matrix that is useful whether the D54-A
   runtime passes, fails, or times out.

The block is designed so it cannot return empty-handed merely because the
runtime outcome is not the optimistic one. The same run may not both pass and
fail, but both the pass-path and fail-path implications must be documented.

## Dual-Output Contract

| output | required content | produced when |
| --- | --- | --- |
| Output A: D54-A runtime verdict | setup/source-hash status, common-start status, backend shape, finite log-prob counts, acceptance, zero-accept walkers, rough split-chain/trace diagnostics, wall time, and pass/block/timeout classification | always, using whatever runtime evidence exists |
| Output B: final-report task/blocker matrix | remaining D55-D57 tasks, pass-path implications, fail-path implications, blockers to final model, blockers to honest non-identifiability report, and exact next safe action | always, after Output A or after true early blocker |

Output B is not a substitute for D55-D57. It is the control surface that keeps
the four-hour block oriented toward the final report.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the benchmark L68-A and official L68-B lanes run a 100-step posterior/convergence ladder rung, and what does the result imply for the final-report path? |
| baseline/comparator | D52 two-lane 50-step posterior-entry preflight: both lanes produced `50 x 108 x 54` backends, all `5400/5400` log-probs finite, acceptance 0.159/0.170, wall time about 62.7 minutes. |
| primary criterion for Output A | 100-step stored backends for both benchmark lanes are readable; all stored log-probs finite; accepted moves nonzero; acceptance not pathologically low; source hashes unchanged; activated lanes excluded; diagnostics classify the rung honestly. |
| primary criterion for Output B | A final-report gap matrix exists and maps the observed D54-A outcome to D55 pydsge-Dynare alignment, D56 shock/counterfactual gate, and D57 final report assembly. |
| veto diagnostics | source YAML/data/model edit; activated lanes treated as benchmark evidence; backend unreadable; nonfinite stored log-probs; zero movement; no progress ledger; timeout without partial-evidence readout; overclaiming convergence/posterior validity; branch demotion without authority. |
| explanatory diagnostics | acceptance, zero-accept walkers, first/last log-prob windows, selected trace windows, rough split-chain summaries, rough ESS/R-hat only if meaningful, wall time, source hash audit, progress ledger. |
| not concluded | no final BGS model, no branch truth, no production posterior, no scientific parameter estimates, no shock extraction, no counterfactual, no QE headline claim, no pydsge-Dynare equivalence. |
| preserving artifacts | D54-A plan/work order, runner, progress ledger, result JSON, backend summary, diagnostics, final-report task matrix, close record, senior-PI readout. |

## Four-Hour Work Envelope

| phase | target time | action | stop/continue rule |
| --- | ---: | --- | --- |
| Phase 1 | 0-20 min | create/check D54-A runner/work order and ledger, verify branch scope and source paths | stop only for plan/runner safety flaw |
| Phase 2 | 20-210 min | execute 100-step two-lane rung under timeout/checkpoint discipline | continue until both lanes close, veto fires, or timebox approaches closeout |
| Phase 3 | 210-240 min | inspect artifacts and write Output A plus Output B | required even if Phase 2 fails or times out |

If Phase 2 finishes early and no veto fires, use the remaining time to enrich
Output B with D55/D56/D57 task decomposition. Do not start D55, shock
extraction, counterfactuals, or production posterior inference inside this
block unless a separate row is patched and authorized.

## Outcome Branches

| observed outcome | required response |
| --- | --- |
| D54-A passes with limits | record pass, classify diagnostics as ladder evidence only, produce D55-D57 task matrix, recommend D55 alignment certificate/non-certificate next |
| D54-A blocks before runtime | record setup/source/common-start blocker, use remaining time for blocker repair plan and final-report implication matrix |
| D54-A times out after partial backend evidence | preserve partial backend/log evidence, classify timeout, write runtime-scaling blocker row, and produce final-report implication matrix |
| D54-A produces nonfinite log-probs or zero movement | stop runtime ladder, classify veto, write repair/non-identifiability implications, and produce final-report implication matrix |

## Final-Report Gap Matrix Schema

The D54-A block must write a matrix with these columns:

```text
gap_id
final_report_section
current_evidence
D54A_result_implication
required_next_artifact
pass_path_action
fail_path_action
claim_boundary
owner_row
```

Minimum rows:

```text
GAP-01 final model identity
GAP-02 posterior/convergence
GAP-03 pydsge-Dynare alignment
GAP-04 shock extraction
GAP-05 counterfactual replication
GAP-06 QE/CBL headline validity
GAP-07 final reader-facing report synthesis
```

## Skeptical Plan Audit

| audit item | verdict |
| --- | --- |
| wrong baseline risk | PASS: D54-A is anchored to D52, not to activated diagnostic variants. |
| proxy metric risk | PASS_WITH_LIMITS: backend and acceptance diagnostics are ladder diagnostics, not posterior validity. |
| missing stop conditions | PASS: pass, block, timeout, and veto outcomes each require a close/readout. |
| unfair comparison | PASS: L68-A and L68-B use common starts, same setup, same step count, and same diagnostics. |
| hidden assumptions | PASS_WITH_LIMITS: start policy, pydsge shims, DIME move, rough diagnostics, and runtime timeout remain assumptions with diagnostics. |
| artifact-answer mismatch | PASS: the plan explicitly requires both runtime verdict and final-report gap matrix. |
| endpoint drift | PASS: every output maps to D55-D57 and final-report readiness. |

## Forbidden Claims And Actions

- No source YAML/data/model edits.
- No branch deletion or demotion.
- No activated-lane benchmark posterior claim.
- No production posterior validity, convergence, parameter-estimate, shock,
  counterfactual, QE headline, pydsge-Dynare equivalence, branch truth, or final
  BGS-model claim.
- No D55/D56/D57 runtime or equivalence/counterfactual claim inside this block.

## D54-A Authorization Boundary

This plan prepares the four-hour D54-A execution. Runtime should begin only
after explicit PI authorization for the D54-A supervised block.
