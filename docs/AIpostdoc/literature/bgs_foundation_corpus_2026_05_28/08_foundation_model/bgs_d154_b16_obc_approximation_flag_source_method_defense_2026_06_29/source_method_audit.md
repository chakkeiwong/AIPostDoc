# D154 Source-Method Audit

## Evidence Sources

| source | local path or URL | relevant evidence | D154 interpretation |
| --- | --- | --- | --- |
| D153 flag localization | `../bgs_d153_b16_official_mask_obc_flag_localization_2026_06_29/run/d153_obc_flag_events.tsv` | 41 source-default official-mask flag events; all are flag code `1`; exact candidate count is zero at every flagged event. | The counterfactual paths are finite but not exact-regime validated. |
| pydsge `engine.py` | `/home/chakwong/miniconda3/envs/bgs-pydsge-py38/lib/python3.8/site-packages/pydsge/engine.py` | `find_lk` sets flag `1` when no exact `(l,k)` is found and then uses an approximation; flag `2` is set when no solution reaches `k_max`. | Flag `1` is not a crash, but it is still a no-exact-solution signal. |
| pydsge `tools.py` | `/home/chakwong/miniconda3/envs/bgs-pydsge-py38/lib/python3.8/site-packages/pydsge/tools.py` | `simulate` aggregates flags and returns them as the third return value; with verbose output it warns that no OBC solution was found at least once. | The package exposes the flag as evidence the caller should inspect. |
| pydsge `estimation.py` | `/home/chakwong/miniconda3/envs/bgs-pydsge-py38/lib/python3.8/site-packages/pydsge/estimation.py` | `prep_estim` default horizon is `l_max=3,k_max=16`. | D153 source-default horizon matches installed package defaults and author script usage. |
| Author estimation script | `03_code_and_replication_sources/projectlib_estimation_current_pydsge_raw.py` | Calls `mod.prep_estim(N=350, seed=0, verbose=True)` with default horizons. | Author workflow appears to use package defaults unless saved metadata says otherwise. |
| Author counterfactual script | `03_code_and_replication_sources/projectlib_counterfactuals_raw.py` | Calls `mod.simulate(...)` and binds the third return value to `_`. | Author code ignores flags; this is behavior evidence, not scientific validation. |
| Boehl 2021 OBC paper | `01_primary_foundation_candidates/boehl_2021_efficient_solution_obc.pdf` and text extract | The method constructs expected trajectories as functions of expected OBC spell duration and checks equilibrium conditions; if no equilibrium is found, the method warns or sets an error flag. | Exact-regime verification is central to the method. |
| Boehl-Strobel 2020 ZLB paper | `01_primary_foundation_candidates/boehl_strobel_2020_us_business_cycle_zlb.pdf` and text extract | The ZLB solution searches over transition start and spell length satisfying equilibrium inequalities; the ZLB duration is an economic object. | The flags cannot be dismissed as cosmetic when reporting ZLB counterfactual effects. |
| Guerrieri-Iacoviello 2015 OccBin | `01_primary_foundation_candidates/guerrieri_iacoviello_2015_occbin.pdf` and text extract | OccBin uses a guess-and-verify regime sequence algorithm; the path must verify the occasionally binding constraint. | Standard OBC practice treats regime verification as part of solution evidence. |
| pydsge ReadTheDocs | `https://pydsge.readthedocs.io/en/latest/modules.html` | Public docs list `simulate` and `t_func`; `t_func` has `return_flag` defaulting to true; docs do not state that ignored flags certify counterfactual validity. | Public docs do not provide a defense for ignoring flags. |

## Decision Matrix

| option | support | weakness | verdict |
| --- | --- | --- | --- |
| Treat flagged finite arrays as final BGS counterfactual replication | Author script proceeds after binding flags to `_`; D153 arrays are finite. | pydsge exposes no-solution flags; method papers require regime verification; exact candidate count is zero at flagged events. | Reject for committee-grade effect sizes. |
| Treat flagged finite arrays as author-code approximation reproduction only | Matches author script behavior and pydsge's finite returned arrays. | Must be labeled as approximation/runtime reproduction, not scientific validation. | Accept only with strong nonclaim boundary. |
| Repair or defend the OBC counterfactual path before effect sizes | Supported by pydsge flag semantics and OBC method literature. | Requires another source-backed diagnostic, likely an exact-regime comparator or method defense. | Recommended next node. |

## D154 Verdict

```text
D154_SOURCE_BACKED_OBC_REPAIR_NODE_NOMINATED_BEFORE_EFFECT_SIZE_REPORTING
```

The source-method audit does not prove the BGS paper is wrong. It proves that
our current local evidence is not strong enough to publish official cumulative
counterfactual effect sizes as valid structural counterfactuals.
