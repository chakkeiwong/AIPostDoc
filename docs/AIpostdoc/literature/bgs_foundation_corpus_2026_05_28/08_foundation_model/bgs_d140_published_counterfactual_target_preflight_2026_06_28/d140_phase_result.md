# BGS D140 Published Counterfactual Target Preflight Result

Date: 2026-06-28

Verdict:

```text
D140_COUNTERFACTUAL_TARGET_REPRODUCED_FROM_PUBLIC_AUTHOR_OUTPUTS_WITH_LIMITS
```

## Question

D140 asked whether Goal 2 could advance from the conservative D139B verdict
(`published_claim_unverified_under_current_reconstruction`) to a more precise
target-specific answer for the BGS headline LSAP counterfactual claims.

The target was the public author-code path behind the headline claims that
LSAPs lowered annual inflation by about 0.9 percentage point, raised investment
by nearly 8 percent, and lowered consumption by about 1.2 percent.

## Source-Faithful Runtime

The public author script `counterfactuals.py` was used as the computational
specification. D140 did not run a new posterior, did not edit source YAML/data
or model files, and did not use a local substitute counterfactual definition.

Runtime command:

```bash
timeout 7200 /home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d140_published_counterfactual_target_preflight_2026_06_28/run/d140_counterfactual_author_path_preflight.py --sample-cap 0
```

The diagnostic loaded:

- `output/bgs_final0_meta.npz`
- `output/bgs_final0_res.npz`

The large sampler file `bgs_final0_sampler.h5` was not downloaded because the
author counterfactual script uses the stored result dictionary, not the sampler
file, for this path.

## Evidence

| item | result |
| --- | --- |
| model load | `DSGE.load(..., force_parse=False)` passed |
| estimation setup | `mod0.load_estim()` passed |
| stored result load | `mod0.load_rdict()` passed |
| stored draws | `2000` |
| stored result shapes | `pars=(2000,66)`, `init=(2000,85)`, `resid=(2000,87,11)`, `flags=(2000,)` |
| author shocks | `e_z`, `e_u`, `e_g`, `e_i`, `e_r`, `e_p`, `e_w`, `e_lk`, `e_qe_b`, `e_qe_k`, `e_cbl` |
| paper window used by author script | `2004Q4` through the end of the data, locally `2019Q4` |
| full runtime wall time | `409.692544` seconds |

Artifact paths:

- `run/d140_counterfactual_author_path_preflight.py`
- `run/counterfactual_preflight_result.json`
- `run/counterfactual_summary_stats.tsv`
- `run/author_code_dependency_table_d140.tsv`
- `run/author_output_shape_table.tsv`
- `run/large_output_availability_table_d140.tsv`
- `run/d140_compatibility_shim_report.tsv`

## Headline Mapping

The author-code all-LSAP counterfactual is the sequential mask from baseline
`sim0` to `sim4`, where CBL, QE-bond, and QE-capital shocks are switched off in
the same order as the public `counterfactuals.py` script.

| published headline target | D140 source-faithful author-output number | matching status |
| --- | ---: | --- |
| annual inflation falls by about `0.9` | `-0.89652922667113` | matches within rounding |
| investment rises by nearly `8` percent | `7.944702638945252` | matches within rounding |
| consumption falls by about `1.2` percent | `-1.1551950065782763` | matches within rounding |

The D140 numbers are from:

- inflation: `ALL_author_obs_window_oim0_minus_oim4`, observable `Infl`, annualized by factor `4`;
- investment: `ALL_author_state_window_sim0_minus_sim4`, state `i`;
- consumption: `ALL_author_state_window_sim0_minus_sim4`, state `c`.

## Caveats

This result is strong evidence that the public author outputs and public
counterfactual script reproduce the paper's headline magnitudes. It is not an
independent proof that the BGS model is uniquely correct.

The full runtime reported OBC/nonlinear simulation flags for `8/2000` draws in
the no-monetary-shock-after-2007Q4 path and `8/2000` draws in the no-CBL path.
The baseline, no-CBL-no-QE-bond, and no-CBL-no-QE-bond-no-QE-capital paths
reported zero flags. This should be documented as a numerical caveat, but it
does not create a paper-challenge dossier by itself because the author script
does not treat those flags as a headline veto and the headline magnitudes are
replicated.

## Decision

D140 closes Goal 2's exact headline-counterfactual branch as:

```text
paper_result_replicated_for_counterfactual_target_from_public_author_outputs
```

The correct senior-PI conclusion is therefore not "the published headline
result is wrong." The correct conclusion is that our earlier D139B caution was
appropriate, and the next report should say that the public author code/output
path reproduces the three headline counterfactual magnitudes, while separate
questions about model design, active `lamb_cbl`, full-54 restoration, unique BGS
truth, and independent Dynare reconstruction remain outside this D140 claim.

## Nonclaims

D140 does not claim:

- source YAML/data/model edits;
- unbounded posterior or MCMC convergence;
- independent Dynare reproduction of the author counterfactual;
- unique BGS truth;
- active `lamb_cbl` model-design repair;
- full Section 5/full-54 restoration;
- that every BGS modeling choice is correct;
- that a published-result challenge is justified.
