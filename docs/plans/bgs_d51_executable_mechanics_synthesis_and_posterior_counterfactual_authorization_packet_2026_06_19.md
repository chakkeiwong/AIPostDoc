# BGS D51 Executable Mechanics Synthesis And Posterior/Counterfactual Authorization Packet

Date: 2026-06-19

Master-program row: `0.859EN`

Protocol: `SUPERVISED_TIMED_WORKER_EXECUTION_PROTOCOL`

## Objective

Close the supervised D46-D50 pydsge mechanics ladder with a PI-readable
synthesis and define the next authorization boundary. D51 does not run more
runtime. It records what the ladder established, what it did not establish, and
what evidence contract is needed before posterior, convergence, shock
extraction, or counterfactual replication work.

## Evidence Synthesis

| step | main result | claim class |
| --- | --- | --- |
| D46 | package-local L68-A variant loaded and passed 5-step pydsge mechanics | L68-A executable mechanics |
| D47 | matched L68-A/L68-B pydsge comparator passed 5-step mechanics on common finite starts | branch-family executable comparator |
| D48-A | benchmark/activated L68-A/L68-B variants passed setup/loglike smoke | activated-QE pydsge preflight |
| D48-B | four benchmark/activated lanes passed 5-step stored mechanics | activated-QE executable mechanics |
| D49 | same four lanes passed 10-step stored mechanics | short-runtime mechanics |
| D50 | same four lanes passed 20-step stored mechanics | final mechanics-rung pass |

Current posture:

```text
PLANNING_LEADING_L68A_WITH_MATCHED_PYDSGE_EXECUTABLE_SUPPORT
OFFICIAL_L68B_RETAINED_AS_AUTHOR_YAML_COMPARATOR
FOUR_LANE_BENCHMARK_ACTIVATED_MECHANICS_PASS_THROUGH_20_STEPS
```

This is stronger than the pre-D46 state. It is not a final BGS model.

## What Is Established

| established item | evidence |
| --- | --- |
| L68-A can be represented as a package-local pydsge branch-preserving variant | D46/D47 declared one-row L68 diff and setup passes |
| Official L68-B remains executable and comparable | D47/D48-D50 retained L68-B benchmark lane |
| L68-A and L68-B share pydsge setup dimensions/observables | D47-D50 54 dimensions and 11 observables |
| Activated feedback variants can be represented in pydsge | D48-A/D48-B declared `phi_qeb = phi_qek = 0.5` package-local variants |
| All four lanes have common finite prior-start support sufficient for mechanics | D48-B/D49/D50 each collected 108 common finite starts after 133 attempts |
| All four lanes survive bounded stored pydsge backends through 20 steps | D50: four `20 x 108 x 54` chains, all `2160/2160` log-probs finite, nonzero moves |
| Source YAML/data were not edited | D46-D50 source-hash checks |

## What Is Not Established

| not established | why |
| --- | --- |
| final singleton BGS model | D29/D32 source-authority boundary remains; L68-B cannot be demoted by current source evidence |
| posterior validity | mechanics runs are 5/10/20 steps, not convergence-calibrated posterior runs |
| convergence | no R-hat/ESS/multi-chain/multi-seed convergence protocol has run |
| parameter estimates | no posterior summary or estimation evidence is authorized from mechanics pilots |
| shock extraction | no smoothing/shock extraction protocol has run |
| counterfactual replication | no Figure 2/3/4 or QE counterfactual protocol has run |
| QE transmission/headline claim | activated variants are diagnostic non-benchmark variants and no posterior/counterfactual evidence exists |
| pydsge-Dynare equivalence | no equation-by-equation or path-equivalence protocol has run |

## Decision Table

| decision | primary criterion status | veto diagnostic status | main uncertainty | next justified action | not concluded |
| --- | --- | --- | --- | --- | --- |
| close mechanics ladder as passed with limits | PASS_WITH_LIMITS | PASS: source hashes unchanged; common starts; four readable 20-step backends; finite log-probs; nonzero moves | mechanics pass does not establish posterior/counterfactual/scientific validity | write posterior/counterfactual authorization packet or stop for PI direction | no final BGS model, branch truth, posterior validity, convergence, counterfactual, shock extraction, QE transmission validation, pydsge-Dynare equivalence, or headline claim |

## Next Authorization Packet

Any next runtime must be authorized under a new contract. The recommended next
packet is:

```text
BGS_POSTERIOR_COUNTERFACTUAL_PROTOCOL_AFTER_D50_MECHANICS
```

Minimum fields:

| field | requirement |
| --- | --- |
| target | decide whether the next target is posterior mechanics, posterior convergence, shock extraction, or counterfactual replication |
| lanes | choose whether to run L68-A only, L68-B only, or both benchmark lanes; activated lanes remain diagnostic unless explicitly authorized |
| source boundary | preserve L68-B as author YAML comparator and L68-A as planning-leading, not final truth |
| runtime ladder | define 50/100/250/500/2500-step ladder or another bounded ladder with stop checks |
| convergence diagnostics | specify R-hat/ESS/trace/multiple seeds or explicitly keep the run mechanics-only |
| posterior diagnostics | acceptance, finite log-probs, prior support, parameter bounds, backend integrity |
| shock/counterfactual diagnostics | only if authorized, specify exact author script target, output variable set, and comparison criterion |
| vetoes | nonfinite backend log-probs, unreadable backend, zero movement, source edit, branch demotion, overclaiming |
| non-claims | no final model, no headline QE, no benchmark validation unless stated criteria pass |
| artifacts | plan, runner, backend summaries, diagnostic tables, close record, PI readout |

## Recommended Next Step

Do not start longer runtime automatically. The next useful action is to write
the posterior/counterfactual protocol and ask for or record explicit
authorization for the next evidence class.

## Non-Claims

```text
NO_SOURCE_EDIT
NO_BRANCH_DEMOTION
NO_FINAL_BGS_MODEL
NO_BRANCH_TRUTH
NO_POSTERIOR_VALIDITY
NO_CONVERGENCE
NO_COUNTERFACTUAL
NO_SHOCK_EXTRACTION
NO_BENCHMARK_ENDOGENOUS_QE_VALIDATION
NO_QE_TRANSMISSION_VALIDATION
NO_PYDSGE_DYNARE_EQUIVALENCE
NO_HEADLINE_QE_CLAIM
```
