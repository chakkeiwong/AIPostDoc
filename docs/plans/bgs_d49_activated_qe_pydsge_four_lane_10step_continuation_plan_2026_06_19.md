# BGS D49 Activated QE pydsge Four-Lane 10-Step Continuation Plan

Date: 2026-06-19

Master-program row: `0.859EL`

Protocol: `SUPERVISED_TIMED_WORKER_EXECUTION_PROTOCOL`

Package:
`docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d48_policy_qe_cbl_validation_after_d47_2026_06_19/`

## Objective

Continue the authorized supervised BGS debugging run after D48-B. D49 tests
whether the four package-local benchmark/activated L68-A/L68-B pydsge lanes
that passed 5-step stored mechanics can also survive a 10-step stored mechanics
pilot.

D49 is a short-runtime mechanics rung only. It is not posterior estimation,
convergence evidence, shock extraction, counterfactual evidence, benchmark
endogenous-QE validation, pydsge-Dynare equivalence, or a final BGS-model claim.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can all four D48-B lanes run exactly 10 stored pydsge sampler steps on a common finite-start set without source edits, unreadable backend files, nonfinite stored log probabilities, or zero accepted moves? |
| baseline/comparator | D48-B four-lane 5-step mechanics pass and D43 official-YAML 10-step mechanics precedent. |
| primary criterion | Source YAML/data hashes unchanged; four local lane diffs remain declared; all four lanes load with 54 dimensions and 11 common observables; collect 108 starts finite across all four lanes; run 10 stored pydsge steps for each lane; every backend has shape `10 x 108 x 54`, all stored log probabilities finite, readable accepted-move vector, and nonzero accepted moves. |
| veto diagnostics | source YAML/data/model edit; unexpected local variant diff; setup/observable/dimension mismatch; fewer than 108 common finite starts after 512 attempts; backend unreadable; backend shape mismatch; any stored log probability nonfinite; zero accepted moves in any lane; timeout; treating activated lanes as benchmark/posterior/counterfactual evidence. |
| explanatory diagnostics | common finite-start attempt table, rejected-start table, per-lane backend summary, accepted-move counts, log-prob summaries, wall time, compatibility shim report, source hash audit. |
| not concluded | no benchmark endogenous-QE validation, no QE transmission validation, no posterior validity, no convergence, no counterfactual, no shock extraction, no parameter estimate, no pydsge-Dynare equivalence, no branch truth, no final BGS model, no headline QE claim. |
| preserving artifact | Same D48/D49 package, especially `run/d49_activated_qe_pydsge_four_lane_10step_result.json` and `run/d49_branch_backend_summary.tsv`. |

## Runtime Contract

| choice | setting | reason |
| --- | --- | --- |
| environment | `bgs-pydsge-py38` | Same working historical pydsge lane used from D37 through D48-B. |
| lanes | `l68b_benchmark`, `l68a_benchmark`, `l68b_activated`, `l68a_activated` | Preserves official YAML comparator, planning-leading L68-A, and diagnostic activation boundary. |
| starts | fresh 108 common finite starts across all four lanes | D48-B did not preserve raw 54-dimensional starts in a reusable artifact; fresh collection keeps the run reproducible. |
| steps | exactly 10 | D43 established 10 steps as the next bounded mechanics rung after 3/5-step passes. |
| timeout | `timeout 7200` | D48-B four-lane 5-step wall time was about 2232 seconds; 10 steps may exceed a one-hour cap but remains bounded inside the authorized supervised run. |
| backend | fresh package-local HDF files `run/output/d49_*_10step_sampler.h5` | Avoids contaminating D48-B backends and makes inspection unambiguous. |
| stop after run | yes | No automatic posterior, convergence, counterfactual, shock-extraction, or final-model step. |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | promotion status |
| --- | --- | --- | --- | --- | --- |
| reuse D48-B setup/diff logic through a thin wrapper | D48-B accepted runner | Keeps D49 anchored to the accepted four-lane setup and avoids a divergent duplicate runner. | Wrapper could accidentally write D48-B paths or labels. | Syntax check plus output-path grep and result JSON paths. | reviewed implementation shortcut |
| 10 steps | D43 and D48-B | Next bounded rung after four-lane 5-step pass. | Could be mistaken for posterior evidence. | Non-claims in plan/result/readout; backend-shape-only primary criterion. | mechanics-only diagnostic |
| 7200-second timeout | D48-B runtime evidence | Allows four 10-step backends while preserving a hard cap. | Long enough to tempt overinterpretation. | Wall time recorded; stop-after-run. | bounded runtime default |
| activated `phi_qeb = phi_qek = 0.5` | D35/D48-A/D48-B | Diagnostic activation for feedback mechanics. | Could be mistaken for benchmark calibration. | Explicit non-benchmark labels and no benchmark validation claim. | diagnostic hypothesis |

## Skeptical Plan Audit

| audit item | verdict |
| --- | --- |
| wrong baseline risk | PASS: D49 follows D48-B and D43; it does not replace source-authority or Dynare-alignment questions. |
| proxy metric risk | PASS: finite stored log-probs and accepted moves are mechanics diagnostics only. |
| missing stop condition | PASS: exactly 10 steps, `timeout 7200`, finite-start, backend, and nonclaim vetoes are explicit. |
| unfair comparison | PASS: all four lanes use the same setup path, common-start collection, move class, step count, and backend checks. |
| hidden assumptions | PASS_WITH_LIMITS: inherited pydsge compatibility shims and DIME move are runtime-lane assumptions, not scientific defaults. |
| stale context | PASS: D48-B just passed; D49 addresses its exact next frontier. |
| artifact-answer mismatch | PASS: artifacts answer four-lane 10-step mechanics only. |

Execution may proceed inside the already authorized supervised debugging
envelope.

## Exact Command

```bash
timeout 7200 conda run -n bgs-pydsge-py38 python docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d48_policy_qe_cbl_validation_after_d47_2026_06_19/run/d49_activated_qe_pydsge_four_lane_10step.py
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
current mechanics objective. A D49 pass may justify a later posterior or
counterfactual authorization packet, but it does not itself authorize that next
class of work.
