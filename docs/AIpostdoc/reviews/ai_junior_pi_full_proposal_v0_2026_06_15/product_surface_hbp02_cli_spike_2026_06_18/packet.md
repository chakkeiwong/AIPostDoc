# HBP-02 Missing-Derivation/Indexing Proof Slice

This is a held-out-style construction fixture, not blinded generalization evidence. It stresses a
different ambiguity mode from HBP-01: the problem is not mainly sign convention, but a missing
denominator/timing derivation that makes an almost-executable code row unsafe to implement.

## Recovered Witnesses

- paper recursion witness: lagged leverage appears in the denominator
- appendix jump witness: the derivation is named but omitted
- code row witness: current leverage appears in the denominator
- predecessor witness: lagged denominator without the monitoring-cost term
- diagnostic witness: non-discriminating normalized steady state

## Derivation Blocker

- `missing_denominator_timing_derivation`: the source never derives why the continuation denominator uses lagged rather than current leverage after the monitoring-cost term is introduced

The appendix jump is not a derivation. The code row is not derivation authority. Normalized
steady-state residual agreement is not timing/indexing evidence.

## Finite Derivation/Indexing Candidate Family

- `paper_lagged_leverage_branch`: paper lagged leverage branch; live because the displayed equation uses ell_{t-1}
- `code_current_leverage_branch`: code current leverage branch; live as implementation evidence but not source derivation
- `predecessor_no_monitoring_cost_comparator`: predecessor/no-monitoring-cost comparator; preserves the lagged-denominator baseline before the new term is added

Plain conclusion: this is a finite derivation/indexing candidate family. It is not implementation
readiness and not a corrected singleton model.

## Controller Decision

| field | value |
| --- | --- |
| status | `BLOCK` |
| allowed output | `finite_derivation_indexing_candidate_family` |
| forbidden actions | `prepare_candidate_implementation_plan`, `choose_singleton_corrected_model`, `write_model_file`, `create_yaml`, `run_model` |
| diagnostic scope | `non_discriminating_normalized_steady_state` |

No .mod file is created. No YAML file is created. No runtime log is created. Candidate
implementation planning remains blocked. The restart file resumes from deriving or finding the
missing denominator/timing source step.

## Side Effect Check

| forbidden pattern | absent |
| --- | --- |
| `*.mod` | `True` |
| `*.yaml` | `True` |
| `runtime_log.*` | `True` |

## Non-Claims

This is not a blinded held-out benchmark. It is not a generalization claim. It is not a completed
derivation. It is not implementation readiness, singleton corrected model, model-file
authorization, YAML authorization, runtime authorization, product-capability claim, benchmark
completion, funding readiness, proposal acceptance, or AI Junior PI win over baselines. It is one
held-out-style no-run protected-transition proof.
