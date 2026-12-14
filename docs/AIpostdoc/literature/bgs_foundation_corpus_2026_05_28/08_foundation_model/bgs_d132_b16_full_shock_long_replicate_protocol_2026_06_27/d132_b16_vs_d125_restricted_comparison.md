# D132 B16 Versus D125 Restricted Comparison

Date: 2026-06-28

## D132 Gate Verdict

```text
D132_B16_FULL_SHOCK_REPORT_CANDIDATE_WITH_LIMITS
```

## D132 B16 Replicates

| label                         | seed  | steps | walkers | finite | acceptance | max tau  | min steps/(50 tau) | best log prob |
| ----------------------------- | ----- | ----- | ------- | ------ | ---------- | -------- | ------------------ | ------------- |
| d132_b16_tau_ext1_64w12288_4p | 13221 | 12288 | 64      | True   | 0.1864     | 300.5922 | 0.8176             | -1027.7427    |
| d132_b16_tau_ext2_64w12288_4p | 13222 | 12288 | 64      | True   | 0.1882     | 281.6845 | 0.8725             | -1027.8706    |

## D132 Gate Table

| gate                     | status | evidence                                  |
| ------------------------ | ------ | ----------------------------------------- |
| replicate count >= 2     | pass   | 2                                         |
| finite and moving        | pass   | True                                      |
| acceptance above floor   | pass   | True                                      |
| tau reportable           | pass   | True                                      |
| best log-prob spread     | pass   | 0.1278                                    |
| watched-parameter spread | pass   | 0.0790                                    |
| tau strong/convergence   | fail   | explanatory only; not a convergence claim |

## D125 Restricted Comparator

D125 verdict: `D125_TWO_LONG_REPLICATE_RESTRICTED_REPORT_GATE_PASS_WITH_NONCLAIMS`.

D125 decision:

| check                            | status |
| -------------------------------- | ------ |
| finite both                      | pass   |
| acceptance both                  | pass   |
| tau reportable both              | pass   |
| parameter spread ok              | pass   |
| restricted report gate candidate | pass   |

## Comparator Interpretation

D132 nominates B16 as the strongest current report candidate, with explicit limits. It still does not repair active lamb_cbl, full Section 5 BGS truth, posterior convergence, shock extraction, counterfactuals, or QE/CBL headline replication.

The comparison is deliberately narrow: it compares B16 reportability to the
validated restricted report endpoint. It does not compare economic
counterfactuals, posterior moments, QE/CBL headlines, or active-CBL truth.

## Artifact Manifest

| artifact | path |
| --- | --- |
| D132 result JSON | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d132_b16_full_shock_long_replicate_protocol_2026_06_27/run/d132_b16_thread_limited_long_replicate_result.json` |
| D132 replicate TSV | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d132_b16_full_shock_long_replicate_protocol_2026_06_27/run/d132_b16_thread_limited_replicate_summary.tsv` |
| D132 parameter TSV | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d132_b16_full_shock_long_replicate_protocol_2026_06_27/run/d132_b16_thread_limited_parameter_summary.tsv` |
| D132 watched spread TSV | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d132_b16_full_shock_long_replicate_protocol_2026_06_27/run/d132_b16_thread_limited_watched_spread_summary.tsv` |
| D125 comparator JSON | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d125_thread_limited_runtime_acceleration_and_contract_decision_2026_06_27/run/d125_two_long_replicate_comparison_result.json` |
| D125 replicate TSV | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d125_thread_limited_runtime_acceleration_and_contract_decision_2026_06_27/run/d125_two_long_replicate_summary.tsv` |

## Failed Gates

```text
none
```

## Worst Watched Spread

```text
{
  "median_max": "0.4046734916476218",
  "median_min": "0.3976052990274554",
  "median_spread": "0.007068192620166391",
  "median_spread_over_pooled_sd": "0.07896223414539447",
  "parameter": "rho_r",
  "pooled_sd": "0.0895135845213246",
  "replicate_medians": "0.3976053,0.40467349",
  "replicates": "2"
}
```
