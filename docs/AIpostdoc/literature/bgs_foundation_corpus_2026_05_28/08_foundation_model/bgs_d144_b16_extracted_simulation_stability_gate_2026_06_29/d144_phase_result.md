# D144 Phase Result: B16 Extracted-Simulation Stability Gate

Date: 2026-06-29

## Verdict

```text
D144_B16_EXTRACTED_BASELINE_SIMULATION_BLOCKED_WITH_FIRST_NONFINITE_LOCATION
```

D144 localized the D143 independent-counterfactual blocker. B16-local
extraction can produce a one-draw `pars/init/resid/flags` dictionary, but
baseline simulation from that dictionary is not stable enough to run
counterfactual masks.

## Rank-0 Evidence

The top unique draw from the D136 B16 append backend was selected:

- source backend:
  `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d136_b16_strong_tau_continuation_2026_06_28/run/output/d136_b16_strong_tau_seed13222_append4096_4p.h5`;
- log probability: `-1027.862325424956`;
- selected rank: `0`;
- selected step/walker: `97/17`.

Extraction:

- extracted `pars=(1,45)`;
- extracted `init=(1,85)`;
- extracted `resid=(1,185,11)`;
- extracted `flags=(1,)`;
- extraction flag sum: `0`;
- initial state is all finite;
- residual shock path is all finite.

Simulation:

- baseline simulated state shape: `(1,186,85)`;
- simulation flag sum: `1`;
- simulated path is not all finite.

First nonfinite location:

| time index | first state | state index |
| ---: | --- | ---: |
| `141` | `excess_return_b` | `32` |

At the same time index, nonfinite values also appear in leverage and financial
or flexible-price states: `lev`, `lf`, `keff_f`, `capf`, `i_f`, `rkf`, `yf`,
`cf`, `cf_r`, and `rrf`.

The residual shocks around the failure are finite but large at time index
`140`, including:

- `e_u = 7.341987561706289`;
- `e_lk = 2.9907807960457657`;
- `e_cbl = 6.5718647331647135`;
- `e_qe_b = 0.6211688963012093`;
- `e_qe_k = 0.2307440982786181`.

The simulated path is already large by time index `140`; the largest absolute
state value there is about `94.69802513595178`, and the first nonfinite
financial-return/leverage values appear at time index `141`.

## Rank-1 Robustness Attempt

D144 attempted the next unique high-density draw:

- selected rank: `1`;
- log probability: `-1028.357153897362`;
- selected step/walker: `58/45`.

The attempt manifest was written, but the pydsge runtime dumped core before a
result JSON could be written. This means the extraction/simulation path is
fragile beyond the rank-0 nonfinite result. D144 therefore stops the tiny
ladder and does not keep probing the same crash-prone path.

## Interpretation

The independent counterfactual gate is blocked at baseline simulation
stability. This is narrower and more useful than the D140/D143 state:

- D140 showed the public author-output path reproduces the headline
  counterfactual numbers;
- D143 showed B16-local extraction can produce a one-draw result dictionary;
- D144 shows the extracted B16 baseline simulation fails in the financial
  return/leverage block after a large but finite extracted shock episode.

The next repair should inspect the transition equations and OBC branch around
time index `140-141`, especially financial return/leverage states and the large
`e_u`, `e_lk`, and `e_cbl` residual episode.

## Artifacts

| artifact | path |
| --- | --- |
| result JSON | `run/d144_b16_extracted_simulation_localizer_result.json` |
| selected parameters | `run/d144_selected_parameter_vector.tsv` |
| first nonfinite locations | `run/d144_first_nonfinite_locations.tsv` |
| residual window | `run/d144_resid_window_around_failure.tsv` |
| draw summary | `run/d144_draw_summary.tsv` |
| rank-0 arrays | `run/output/d144_b16_one_draw_extract_simulate_arrays.npz` |
| rank-1 attempt manifest | `run/d144_b16_extracted_simulation_attempt_manifest.json` |

## Nonclaims

```text
No independent counterfactual replication.
No counterfactual mask readiness.
No active lamb_cbl repair.
No full BGS truth.
No synthetic correctness.
No committee readiness.
No source YAML/data/model edit.
```

## Next Frontier

```text
D145_B16_EXTRACTED_TRANSITION_FINANCIAL_BLOCK_STABILITY_REPAIR
```

The next step should use the saved rank-0 arrays to replay one transition
around time index `140 -> 141`, inspect the values entering
`excess_return_b`, `lev`, and the flexible-price financial states, and compare
that one-step transition to the author-output path if a comparable public draw
can be found. Do not run counterfactual masks before finite baseline simulation.

