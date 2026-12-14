# D54-A Result: Dual-Output 100-Step Benchmark Posterior Ladder

Date: 2026-06-19

Plan:
`docs/plans/bgs_d54a_dual_output_4h_posterior_ladder_and_final_report_gap_execution_plan_2026_06_19.md`

Result JSON:
`run/d54a_dual_output_100step_result.json`

## Bottom Line

```text
PASS_WITH_LIMITS_D54A_100STEP_TWO_LANE_POSTERIOR_LADDER_MECHANICS
```

D54-A passed the declared 100-step benchmark posterior-ladder mechanics gate.
It produced both required outputs:

1. a bounded two-lane runtime verdict for the official L68-B benchmark and the
   planning-leading L68-A benchmark; and
2. a final-report gap matrix for D55-D57.

This is not posterior validity, not convergence, not a parameter-estimate
result, and not a final BGS model claim.

## Output A: Runtime Verdict

| diagnostic | value |
| --- | --- |
| runner classification | `D54A_PASS_WITH_LIMITS_POSTERIOR_LADDER_MECHANICS_AND_DIAGNOSTICS` |
| contract pass | `true` |
| wall time | 10022.338779 seconds |
| source YAML unchanged | `true` |
| source data unchanged | `true` |
| declared package-local diffs only | `true` |
| activated lanes excluded | `true` |
| common finite starts | 108 after 133 attempts |
| rejected common-start attempts | 25 |
| setup dimensions | 54 for both lanes |
| common observables | 11 |
| benchmark phi contract | `phi_qeb = phi_qek = 0.0` for both benchmark lanes |

| lane | role | backend | finite log-probs | accepted moves | acceptance | sampler seconds |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| `l68b_benchmark` | official YAML / author-code comparator | `100 x 108 x 54` | 10800 / 10800 | 1520 | 0.14074074 | 4634.927209 |
| `l68a_benchmark` | planning-leading branch-preserving variant | `100 x 108 x 54` | 10800 / 10800 | 2001 | 0.18527778 | 5173.281016 |

## Explanatory Diagnostics

| lane | first-20 mean log-prob | last-20 mean log-prob | last-minus-first | zero-accept walkers | rough status |
| --- | ---: | ---: | ---: | ---: | --- |
| `l68b_benchmark` | -40610.64811554712 | -9360.831587323912 | 31249.816528223208 | 0 | explanatory only |
| `l68a_benchmark` | -40616.376103413284 | -5971.034596846908 | 34645.34150656637 | 0 | explanatory only |

The log-probability windows show movement toward higher log-probability regions
in both lanes, and no stored log-probabilities were nonfinite. These diagnostics
are useful runtime-ladder evidence, but they are not formal convergence
diagnostics.

## Decision Table

| decision | primary criterion status | veto diagnostic status | main uncertainty | next justified action | not concluded |
| --- | --- | --- | --- | --- | --- |
| accept D54-A 100-step two-lane benchmark ladder as mechanics evidence | PASS_WITH_LIMITS | PASS: source hashes unchanged; benchmark lanes only; activated lanes excluded; common starts; both backends readable; all stored log-probs finite; nonzero movement | 100 steps are still too short for posterior validity, convergence, scientific parameter estimates, shock extraction, counterfactuals, or final model truth | D55 pydsge-Dynare alignment certificate or non-certificate, then D56 shock/counterfactual authorization gate, then D57 final report assembly | no final BGS model, branch truth, posterior validity, convergence, parameter estimate, shock extraction, counterfactual replication, QE headline validity, or pydsge-Dynare equivalence |

## Runtime Scaling

D54-A took about 2.78 hours total. The L68-B official comparator lane took
about 77.25 minutes; the L68-A planning-leading lane took about 86.22 minutes.
This supports treating any 250-step or 500-step continuation as a separate
timed worker block, not as an incidental chat command.

## Non-Claims

```text
NO_POSTERIOR_VALIDITY
NO_CONVERGENCE
NO_PARAMETER_ESTIMATE
NO_SHOCK_EXTRACTION
NO_COUNTERFACTUAL
NO_BENCHMARK_ENDOGENOUS_QE_VALIDATION
NO_QE_TRANSMISSION_VALIDATION
NO_PYDSGE_DYNARE_EQUIVALENCE
NO_BRANCH_TRUTH
NO_FINAL_BGS_MODEL
NO_HEADLINE_QE_CLAIM
```

## Next Frontier

```text
BGS_D55_PYDSGE_DYNARE_ALIGNMENT_CERTIFICATE_OR_NON_CERTIFICATE
```

D55 should decide whether the pydsge posterior-ladder evidence can be aligned
with the Dynare candidate evidence, or whether the final report must carry an
explicit non-certificate boundary.
