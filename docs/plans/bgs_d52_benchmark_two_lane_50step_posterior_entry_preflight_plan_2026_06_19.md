# BGS D52 Benchmark Two-Lane 50-Step Posterior-Entry Preflight Plan

Date: 2026-06-19

Master-program row: `0.859EP`

Protocol: `SUPERVISED_TIMED_WORKER_EXECUTION_PROTOCOL`

Package:
`docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d48_policy_qe_cbl_validation_after_d47_2026_06_19/`

## Objective

Execute the first bounded posterior-class entry rung after the D46-D50
mechanics ladder. D52 tests whether the two benchmark lanes, planning-leading
L68-A and official author-code L68-B, can run a longer 50-step stored pydsge
sampler diagnostic on common finite starts with enough backend instrumentation
to justify a later convergence ladder.

D52 is not a posterior-validity run and not a counterfactual run. It is a
posterior-entry preflight: it checks whether the benchmark lanes can carry a
longer stored chain, whether the diagnostics are readable, and whether obvious
runtime vetoes appear before spending a larger budget.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the two benchmark lanes, `l68a_benchmark` and `l68b_benchmark`, run exactly 50 stored pydsge sampler steps on a common finite-start set with source hashes unchanged, finite backend log probabilities, readable acceptance diagnostics, and no immediate posterior-runtime veto? |
| baseline/comparator | D50 four-lane 20-step mechanics pass; D47 matched L68-A/L68-B 5-step comparator; D51 mechanics synthesis. |
| primary criterion | Source YAML/data hashes unchanged; declared package-local diffs only; both benchmark lanes load with 54 dimensions and the same 11 observables; both have `phi_qeb = phi_qek = 0.0`; 108 common finite starts are collected; each lane produces a readable `50 x 108 x 54` chain and `50 x 108` log-probability backend; all stored log probabilities are finite; each lane has nonzero accepted moves and acceptance fraction above 0.5 percent. |
| veto diagnostics | source YAML/data/model edit; unexpected package-local diff; lane dimension/observable mismatch; activated lane accidentally included in primary benchmark rung; fewer than 108 common finite starts after 512 attempts; backend unreadable; backend shape mismatch; any stored log probability nonfinite; zero accepted moves or acceptance fraction at/below 0.5 percent in either lane; timeout; treating 50 steps as posterior validity, convergence, counterfactual, branch truth, or final BGS evidence. |
| explanatory diagnostics | common finite-start attempt table; rejected-start table; per-lane backend summary; accepted-move count and fraction; stuck-walker count; first/last log-probability window summaries; rough chain-location drift summaries; wall time; source-hash audit; compatibility-shim report. |
| not concluded | no posterior validity, no convergence, no parameter estimate, no shock extraction, no counterfactual replication, no QE transmission/headline claim, no benchmark endogenous-QE validation, no pydsge-Dynare equivalence, no branch truth, no final singleton BGS model. |
| preserving artifact | D52 plan, runner, result JSON, backend TSV, diagnostic TSV, source hash audit, close record, and senior-PI readout in the D48-D52 package. |

## Runtime Contract

| choice | setting | reason |
| --- | --- | --- |
| environment | `bgs-pydsge-py38` | Same working pydsge environment used by D37-D50. |
| lanes | `l68b_benchmark`, `l68a_benchmark` | Keeps official YAML comparator and planning-leading L68-A in the same benchmark-only rung. |
| excluded lanes | `l68b_activated`, `l68a_activated` | Activated `phi_qeb = phi_qek = 0.5` variants are diagnostic non-benchmark lanes and should not enter the first posterior-entry rung. |
| starts | fresh 108 common finite starts across the two benchmark lanes | Keeps the longer rung reproducible and comparable across branches. |
| steps | exactly 50 | First posterior-entry rung after 20-step mechanics; long enough to test backend/diagnostic scaling, too short for convergence. |
| timeout | `timeout 7200` | Bounded; D50 four-lane 20-step wall time was about 3010 seconds, so two lanes at 50 steps should fit with margin. |
| backend | fresh package-local HDF files `run/output/d52_*_50step_sampler.h5` | Avoids contamination from D50 and makes inspection unambiguous. |
| continuation rule | stop after D52 close unless a new safe frontier is explicitly patched | D52 is the first posterior-entry rung, not authorization for automatic 100/250/500-step posterior or counterfactual work. |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | promotion status |
| --- | --- | --- | --- | --- | --- |
| reuse D48-B setup and pydsge compatibility shims | D48-B through D50 accepted runners | Preserves the only working package-local pydsge path and avoids inventing a new runtime surface. | Compatibility shims may hide environment fragility. | Shim report, import/setup status, source hash audit. | reviewed runtime-lane assumption |
| benchmark lanes only | D51 synthesis | The next final-model route needs L68-A versus L68-B benchmark evidence before activated diagnostic variants. | Activated QE diagnostics could be incorrectly treated as benchmark evidence if included. | Runner branch list and result JSON must include only benchmark lanes. | endpoint-preserving scope choice |
| fresh common finite starts | D40-D50 finite-start filtering evidence | Avoids failing on prior-support noise and keeps branch comparison fair. | Finite-start filtering may mask prior regions where one lane fails more often. | rejected-start table and attempt count are preserved. | mechanics/preflight policy |
| 50 steps | D50 20-step pass | Tests longer backend and diagnostic instrumentation before a costly convergence ladder. | Could be overclaimed as posterior validity. | Non-claims in plan/result/close; no parameter estimate promotion. | posterior-entry preflight |
| acceptance threshold above 0.5 percent | D48-D50 acceptance fractions around 15-17 percent | Catches immediate dead-chain failures without imposing a convergence-quality bar. | A low-but-nonzero chain might still be useless for inference. | D52 close records acceptance and recommends tuning/ladder only if clean. | veto diagnostic |

## Skeptical Plan Audit

| audit item | verdict |
| --- | --- |
| wrong baseline risk | PASS: D52 follows D50 mechanics and D51 synthesis; it does not bypass the L68-A/L68-B branch boundary. |
| proxy metric risk | PASS_WITH_LIMITS: finite log-probs and accepted moves are backend/posterior-entry diagnostics only, not posterior validity. |
| missing stop condition | PASS: exactly 50 steps, `timeout 7200`, branch list, source-hash, backend, finite-log-prob, and nonclaim vetoes are explicit. |
| unfair comparison | PASS: both benchmark lanes use the same data copy, setup path, common starts, move class, step count, and backend checks. |
| hidden assumptions | PASS_WITH_LIMITS: inherited pydsge shims and DIME move are recorded as runtime-lane assumptions, not scientific defaults. |
| stale context | PASS: D51 closed the mechanics ladder and named the posterior/counterfactual evidence boundary; the PI now requested patch-and-execute. |
| artifact-answer mismatch | PASS: artifacts answer whether a two-lane 50-step posterior-entry rung is technically viable, not whether BGS is solved. |
| command-cost risk | PASS_WITH_LIMITS: bounded by timeout and two benchmark lanes only. |

Execution may proceed under the PI's patch-and-execute instruction for this
bounded D52 posterior-entry preflight. It must stop at the D52 close record
unless a new plan row and evidence contract authorize the next rung.

## Exact Command

```bash
timeout 7200 conda run -n bgs-pydsge-py38 python docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d48_policy_qe_cbl_validation_after_d47_2026_06_19/run/d52_benchmark_two_lane_50step_posterior_entry_preflight.py
```

## Forbidden Claims And Actions

- No source YAML/data/model edits.
- No branch deletion or branch demotion.
- No activated-lane benchmark claim.
- No posterior-validity, convergence, parameter-estimate, shock-extraction,
  counterfactual, or final-model claim.
- No benchmark endogenous-QE validation, QE-transmission, or headline QE claim.
- No pydsge-Dynare equivalence claim.

## Stop Conditions

Stop and write a close/blocker record if any veto diagnostic fires, if the
command times out, if the runner discovers that the D48-D50 package inputs are
stale or inconsistent, or if the result requires a scientific choice outside
the current posterior-entry preflight objective.

A D52 pass justifies drafting the next bounded posterior/convergence ladder
contract. It does not by itself authorize that next rung.
