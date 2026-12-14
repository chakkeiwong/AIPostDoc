# BGS D50 Activated QE pydsge Four-Lane 20-Step Mechanics Plan

Date: 2026-06-19

Master-program row: `0.859EM`

Protocol: `SUPERVISED_TIMED_WORKER_EXECUTION_PROTOCOL`

Package:
`docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d48_policy_qe_cbl_validation_after_d47_2026_06_19/`

## Objective

Continue the authorized supervised BGS debugging run after D49. D50 tests
whether the four package-local benchmark/activated L68-A/L68-B pydsge lanes
that passed 10-step stored mechanics can also survive a 20-step stored
mechanics pilot.

D50 is the final rung of the current mechanics-only short-runtime ladder. It is
not posterior estimation, convergence evidence, shock extraction,
counterfactual evidence, benchmark endogenous-QE validation, pydsge-Dynare
equivalence, or a final BGS-model claim.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can all four D49 lanes run exactly 20 stored pydsge sampler steps on a common finite-start set without source edits, unreadable backend files, nonfinite stored log probabilities, or zero accepted moves? |
| baseline/comparator | D49 four-lane 10-step mechanics pass and D43 official-YAML 10-step mechanics precedent. |
| primary criterion | Source YAML/data hashes unchanged; four local lane diffs remain declared; all four lanes load with 54 dimensions and 11 common observables; collect 108 starts finite across all four lanes; run 20 stored pydsge steps for each lane; every backend has shape `20 x 108 x 54`, all stored log probabilities finite, readable accepted-move vector, and nonzero accepted moves. |
| veto diagnostics | source YAML/data/model edit; unexpected local variant diff; setup/observable/dimension mismatch; fewer than 108 common finite starts after 512 attempts; backend unreadable; backend shape mismatch; any stored log probability nonfinite; zero accepted moves in any lane; timeout; treating mechanics output as posterior/convergence/counterfactual evidence. |
| explanatory diagnostics | common finite-start attempt table, rejected-start table, per-lane backend summary, accepted-move counts, log-prob summaries, wall time, compatibility shim report, source hash audit. |
| not concluded | no benchmark endogenous-QE validation, no QE transmission validation, no posterior validity, no convergence, no counterfactual, no shock extraction, no parameter estimate, no pydsge-Dynare equivalence, no branch truth, no final BGS model, no headline QE claim. |
| preserving artifact | Same D48-D50 package, especially `run/d50_activated_qe_pydsge_four_lane_20step_result.json` and `run/d50_branch_backend_summary.tsv`. |

## Runtime Contract

| choice | setting | reason |
| --- | --- | --- |
| environment | `bgs-pydsge-py38` | Same working historical pydsge lane used from D37 through D49. |
| lanes | `l68b_benchmark`, `l68a_benchmark`, `l68b_activated`, `l68a_activated` | Preserves official YAML comparator, planning-leading L68-A, and diagnostic activation boundary. |
| starts | fresh 108 common finite starts across all four lanes | Fresh collection keeps D50 reproducible and avoids depending on unrecorded raw starts. |
| steps | exactly 20 | Last bounded mechanics rung before any posterior/counterfactual authorization packet. |
| timeout | `timeout 7200` | D49 four-lane 10-step wall time was about 2088 seconds; 7200 seconds is bounded and sufficient for a 20-step mechanics pilot on this machine. |
| backend | fresh package-local HDF files `run/output/d50_*_20step_sampler.h5` | Avoids contaminating D49 backends and makes inspection unambiguous. |
| stop after run | yes | No automatic posterior, convergence, counterfactual, shock-extraction, or final-model step. |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | promotion status |
| --- | --- | --- | --- | --- | --- |
| reuse D48-B setup/diff logic through a thin wrapper | D48-B/D49 accepted runners | Keeps D50 anchored to the accepted four-lane setup and avoids divergent duplicate logic. | Wrapper could accidentally write wrong paths or labels. | Syntax check plus output-path grep and result JSON paths. | reviewed implementation shortcut |
| 20 steps | D49 pass | Final mechanics rung before stronger inference classes. | Could be mistaken for posterior/convergence evidence. | Non-claims in plan/result/readout; backend-shape-only primary criterion. | mechanics-only diagnostic |
| 7200-second timeout | D49 runtime evidence | Allows four 20-step backends while preserving a hard cap. | Timeout could block a lane for runtime reasons rather than scientific reasons. | Timeout is a mechanics boundary, not evidence against the model. | bounded runtime default |
| activated `phi_qeb = phi_qek = 0.5` | D35/D48-D49 | Diagnostic activation for feedback mechanics. | Could be mistaken for benchmark calibration. | Explicit non-benchmark labels and no benchmark validation claim. | diagnostic hypothesis |

## Skeptical Plan Audit

| audit item | verdict |
| --- | --- |
| wrong baseline risk | PASS: D50 follows D49 and remains a mechanics rung; it does not replace source-authority or Dynare-alignment work. |
| proxy metric risk | PASS: finite stored log-probs and accepted moves are mechanics diagnostics only. |
| missing stop condition | PASS: exactly 20 steps, `timeout 7200`, finite-start, backend, and nonclaim vetoes are explicit. |
| unfair comparison | PASS: all four lanes use the same setup path, common-start collection, move class, step count, and backend checks. |
| hidden assumptions | PASS_WITH_LIMITS: inherited pydsge compatibility shims and DIME move are runtime-lane assumptions, not scientific defaults. |
| stale context | PASS: D49 just passed; D50 addresses its exact next frontier. |
| artifact-answer mismatch | PASS: artifacts answer four-lane 20-step mechanics only. |
| authorization boundary | PASS_WITH_LIMITS: D50 stays inside bounded short-runtime diagnostics; any next posterior/counterfactual/convergence step requires a separate authorization packet. |

Execution may proceed inside the already authorized supervised debugging
envelope.

## Exact Command

```bash
timeout 7200 conda run -n bgs-pydsge-py38 python docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d48_policy_qe_cbl_validation_after_d47_2026_06_19/run/d50_activated_qe_pydsge_four_lane_20step.py
```

## Forbidden Claims And Actions

- No source YAML/data/model edits.
- No branch deletion or branch demotion.
- No external disclosure.
- No posterior, convergence, shock-extraction, counterfactual, or final-model
  claim.
- No benchmark endogenous-QE validation, QE-transmission, or headline QE claim.
- No pydsge-Dynare equivalence claim.

## Stop Conditions

Stop and write a close/blocker record if any veto diagnostic fires, if the
command times out, or if the result requires a scientific choice outside the
current mechanics objective. A D50 pass closes the current short-runtime
mechanics ladder and should lead to a posterior/counterfactual authorization
packet or an honest executable-mechanics synthesis, not automatic stronger
runtime.
