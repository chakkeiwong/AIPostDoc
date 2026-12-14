# D51 Executable Mechanics Synthesis

Date: 2026-06-19

## Bottom Line

The supervised pydsge mechanics ladder succeeded.

From D46 through D50, the current BGS branch family advanced from "L68-A is a
source/Dynare planning lead but not pydsge-aligned" to:

```text
L68-A planning-leading branch has matched pydsge executable support.
L68-B official YAML remains retained as author-code comparator.
Benchmark and activated four-lane family passes bounded mechanics through 20 steps.
```

This is not a final BGS model and not posterior evidence.

## Mechanics Ladder

| rung | lanes | steps | finite starts | backend result |
| --- | --- | ---: | ---: | --- |
| D46 | L68-A | 5 | 108 | `5 x 108 x 54`; 540/540 finite; 98 moves |
| D47 | L68-A/L68-B | 5 | 108 common | L68-A 95 moves; L68-B 93 moves |
| D48-B | four benchmark/activated lanes | 5 | 108 common | all 540/540 finite; moves 98/94/94/93 |
| D49 | four benchmark/activated lanes | 10 | 108 common | all 1080/1080 finite; moves 186/178/184/184 |
| D50 | four benchmark/activated lanes | 20 | 108 common | all 2160/2160 finite; moves 356/352/323/332 |

## Candidate State

| object | status after D50 |
| --- | --- |
| `cand_l64a_l68a_eq8a` / L68-A | planning-leading with matched pydsge mechanics support |
| official YAML L68-B | retained author-code executable comparator |
| activated `phi_qeb = phi_qek = 0.5` lanes | diagnostic non-benchmark variants with pydsge mechanics support |
| final singleton BGS model | still not established |

## Remaining Blocking Classes

| blocker | next evidence class |
| --- | --- |
| posterior validity | posterior/convergence protocol |
| counterfactual replication | author-script target and counterfactual protocol |
| shock extraction | smoothing/shock extraction protocol |
| pydsge-Dynare equivalence | path/equation equivalence protocol |
| final branch truth | source-authority or stronger external/code evidence |
| benchmark endogenous-QE validation | posterior/counterfactual evidence with benchmark parameters, not activated diagnostic coefficients |

## Supervisor Verdict

```text
CLOSED_PASS_WITH_LIMITS_D51_MECHANICS_SYNTHESIS
MECHANICS_LADDER_COMPLETE_THROUGH_20_STEPS
POSTERIOR_COUNTERFACTUAL_AUTHORIZATION_REQUIRED_FOR_NEXT_RUNTIME_CLASS
```

The next move should be a posterior/counterfactual authorization packet, not an
automatic longer mechanics run.
