# D145 Phase Result: B16 Extracted Transition Financial-Block Stability Repair

Date: 2026-06-29

## Verdict

```text
D145_B16_EXTRACTED_TRANSITION_FAILURE_LOCALIZED_WITH_NEXT_REPAIR_NODE
```

D145 localized the D144 independent-counterfactual blocker to the nonlinear
transition from simulated state `140` with residual shock row `140`. This is
not a counterfactual result and not a committee-readiness pass, but it is a real
narrowing of the blocker.

## Main Evidence

D144 had shown that the extracted B16 rank-0 draw has finite `pars`, `init`,
and `resid`, but baseline simulation first becomes nonfinite at simulated time
`141` in `excess_return_b`.

D145 replayed the relevant transition using the primitive pydsge transition
function:

- the previous transition, state `139` with residual row `139`, remains finite;
- the failing transition, state `140` with residual row `140`, reproduces a
  nonlinear/OBC failure;
- the same state and shock row under `linear=True` is finite;
- state `140` with all shocks zero is finite;
- state `140` with only `e_u`, `e_lk`, and `e_cbl` zeroed is finite;
- state `140` with only `e_u` zeroed is finite.

The failing residual row is finite but extreme:

- `e_u = 7.341987561706289`;
- `e_lk = 2.9907807960457657`;
- `e_cbl = 6.5718647331647135`.

At time `140`, the state is already large but finite. The largest magnitudes are
in the banking block:

- `nu_k = 94.69802513595178`;
- `mu = 67.01438300648228`;
- `nu_b = 65.52577323949274`;
- `lamb_k = 29.172251896459112`;
- `lev = -20.9362865830537`.

The source-equation witnesses are the BGS/B16 financial and shock equations:

- bond spread: `excess_return_b = rb(+1)-rd`;
- loan spread: `excess_return_k = rk(+1)-rd`;
- leverage: `LEV*N_Y*(lev+n) = KB_Y*(q+kb) + QB*BB_Y*(qb+bb)`;
- risk-premium shock process: `u = rho_u*u(-1) + e_u`;
- loan-quality shock process: `lamb_k = rho_lk*lamb_k(-1) + 10*e_lk`;
- central-bank liquidity process: `cbl = rho_cbl*cbl(-1) + e_cbl`.

## Artifacts

| artifact | path |
| --- | --- |
| plan | `docs/plans/bgs_d145_b16_extracted_transition_financial_block_stability_repair_plan_2026_06_29.md` |
| result JSON | `run/d145_b16_transition_financial_block_localizer_result.json` |
| one-step ablation table | `run/d145_one_step_ablation.tsv` |
| watched state window | `run/d145_state_window.tsv` |
| pre-failure state magnitudes | `run/d145_top_state_magnitudes_pre_failure.tsv` |
| shock window | `run/d145_shock_window.tsv` |
| source-equation witnesses | `run/d145_source_equation_witness.tsv` |
| node card | `node_cards/d145_node_001_financial_block_nonfinite_transition.md` |

## Interpretation

The failure is not a simple extraction-shape, state-name, or shock-name
mismatch. It is a nonlinear/OBC financial-block domain failure triggered by a
large finite shock episode, especially `e_u` at time `140`, interacting with an
already stressed banking state.

The next legitimate node is not a counterfactual mask run. It is a bounded
shock-domain/admissibility diagnostic: can the extracted baseline be made
finite by a source-defensible restriction on the extracted shock episode, and
if so what source contract would justify that restriction?

## Nonclaims

```text
No independent counterfactual replication.
No counterfactual mask readiness.
No active lamb_cbl repair.
No full BGS truth.
No synthetic correctness.
No committee readiness.
No source YAML/data/model edit.
No claim that the published BGS result is wrong.
```
