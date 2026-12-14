# BGS D48-B Activated QE pydsge Bounded Runtime Protocol

Date: 2026-06-19

Master-program row: `0.859EK`

Protocol: `SUPERVISED_TIMED_WORKER_EXECUTION_PROTOCOL`

Package:
`docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d48_policy_qe_cbl_validation_after_d47_2026_06_19/`

## Objective

Continue the authorized supervised BGS debugging run after D48-A. D48-B tests
whether the package-local activated-QE pydsge lanes that passed setup/loglike
smoke can survive a bounded sampler-backend mechanics pilot.

This is a runtime mechanics diagnostic only. It is not posterior estimation,
convergence evidence, counterfactual evidence, benchmark endogenous-QE
validation, or a headline QE-transmission claim.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the D48-A package-local benchmark and activated L68-A/L68-B pydsge lanes run a bounded stored sampler mechanics pilot on a common finite-start set without source edits, backend corruption, nonfinite stored log probabilities, or zero-move failure? |
| baseline/comparator | D47 matched L68-A/L68-B 5-step pydsge mechanics pilot and D48-A four-lane activated-QE setup/loglike preflight. |
| primary criterion | Source YAML/data hashes unchanged; four local lane diffs remain declared; all four lanes load with 54 dimensions and 11 common observables; collect 108 starts finite across all four lanes, or record a named finite-start blocker; run 5 stored pydsge steps for all four lanes if the 108-start gate passes; every backend has shape `5 x 108 x 54`, all stored log probabilities finite, readable accepted-move vector, and nonzero accepted moves. |
| veto diagnostics | source YAML/data/model edit; unexpected local variant diff; setup/observable/dimension mismatch; fewer than 108 common finite starts after 512 attempts; backend unreadable; backend shape mismatch; any stored log probability nonfinite; zero accepted moves in any lane; treating activated lanes as benchmark or posterior evidence; long posterior/MCMC/counterfactual. |
| explanatory diagnostics | common finite-start attempt table, rejected-start table, per-lane backend summary, accepted-move counts, log-prob summaries, wall time, compatibility shim report, source hash audit. |
| not concluded | no benchmark endogenous-QE validation, no QE transmission validation, no posterior validity, no convergence, no counterfactual, no shock extraction, no parameter estimate, no pydsge-Dynare equivalence, no branch truth, no final BGS model, no headline QE claim. |
| preserving artifact | Same D48 package, especially `run/d48b_activated_qe_pydsge_bounded_runtime_result.json` and `run/d48b_branch_backend_summary.tsv`. |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | promotion status |
| --- | --- | --- | --- | --- | --- |
| four lanes: `l68b_benchmark`, `l68a_benchmark`, `l68b_activated`, `l68a_activated` | D48-A local variants | Tests activation without dropping the official L68-B comparator or the planning-leading L68-A lane. | Too many lanes could obscure a lane-specific failure. | Per-lane setup and backend summaries. | reviewed runtime diagnostic scope |
| `phi_qeb = phi_qek = 0.5` for activated lanes | D35 and D48-A | Diagnostic activation large enough to expose endogenous-QE feedback direction. | Could be mistaken for benchmark BGS calibration. | Non-benchmark labels and non-claim checks in every result/readout. | hypothesis/diagnostic activation |
| 108 common finite starts | D39/D47 sampler mechanics evidence and 54-dimensional parameter space | Matches the 2 x ndim walker discipline already used for BGS pydsge mechanics. | Using D48-A's 64 starts would answer setup/loglike smoke but not the sampler mechanics gate. | Common finite-start table must have shape `108 x 54`. | reviewed default for this mechanics gate |
| 5 steps | D46/D47 matched mechanics pilots | Small enough to remain bounded; matched to the accepted L68 comparator standard. | Too short for posterior inference; too long if setup fails. | Backend shape/log-prob/accepted-move checks; no posterior claims. | mechanics-only pilot |
| 512 max finite-start attempts | D47 used 133 attempts for 108 common L68 starts; D48-A found 64 four-lane starts after 83 attempts | Bounded while allowing the stricter four-lane common-start gate. | Could fail because activated four-lane common support is thinner than expected. | Named finite-start blocker if target not reached. | bounded diagnostic default |
| `timeout 3600` | supervised 7-hour authorization; D47 and D48-A wall times | Enough for four 5-step lanes while still sharply bounded. | Runtime could pass mechanics but burn too much time for little endpoint value. | Wall time in result and progress ledger; no automatic longer run. | convenience runtime cap |

## Skeptical Plan Audit

| audit item | verdict |
| --- | --- |
| wrong baseline risk | PASS_WITH_REPAIR: initial temptation to reuse D48-A's 64 starts is rejected because earlier pydsge mechanics required 108 walkers for 54 dimensions. |
| proxy metric risk | PASS: sampler mechanics only authorizes an executable-lane result; it does not validate posterior, policy transmission, or final model truth. |
| missing stop condition | PASS: explicit stops cover source edits, unexpected diffs, setup mismatch, finite-start blocker, backend corruption, nonfinite backend log probabilities, and zero moves. |
| unfair comparison | PASS: all four lanes use the same data, setup path, common finite starts, move class, step count, and backend checks. |
| hidden assumptions | PASS_WITH_LIMITS: activated coefficients remain diagnostic hypotheses, not defaults. |
| artifact-answer mismatch | PASS: result artifacts answer only whether activated lanes can survive bounded pydsge runtime mechanics. |

Execution may proceed inside the already authorized supervised debugging
envelope.

## Exact Command

```bash
timeout 3600 conda run -n bgs-pydsge-py38 python docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d48_policy_qe_cbl_validation_after_d47_2026_06_19/run/d48b_activated_qe_pydsge_bounded_runtime.py
```

## Forbidden Claims And Actions

- No source YAML/data/model edits.
- No branch deletion or branch demotion.
- No external disclosure.
- No unbounded posterior/MCMC/counterfactual.
- No benchmark endogenous-QE validation claim.
- No QE-transmission or headline QE claim.
- No pydsge-Dynare equivalence claim.
- No branch truth or final BGS model claim.

## Stop Conditions

Stop and write a close/blocker record if any veto diagnostic fires, if the
command times out, if the 108-start four-lane common finite-start gate fails,
or if the result requires a scientific choice outside the current objective.

If the runtime passes and safe frontier remains inside the authorization, the
supervisor should continue to the next named frontier rather than returning
merely because D48-B closed.
