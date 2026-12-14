# D161 Source Witnesses

## pydsge OBC Selector

Source: `/home/chakwong/miniconda3/envs/bgs-pydsge-py38/lib/python3.8/site-packages/pydsge/engine.py`

Relevant line hits:
- `if check_cnst(bmat, bterm, 4, l, k, q) - x_bar < 0:`: lines [322]
- `flag = 1`: lines [289]
- `return 999, 999`: lines [330]

Interpretation:

pydsge accepts an `(l,k)` candidate only if the family-4 binding condition margin is nonnegative. If no candidate is accepted, `bruite_wrapper` returns `999,999`; the caller sets `flag = 1` and enters the approximation fallback.

## Author Counterfactual Masks

Source: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources/projectlib_counterfactuals_raw.py`

Relevant line hits:
- `msk['e_r']['2007Q4':] = 0`: lines [39]
- `msk['e_cbl'][:] = 0`: lines [42]
- `msk['e_qe_b'][:] = 0`: lines [44]
- `msk['e_qe_k'][:] = 0`: lines [46]
- `sim0, (l0,k0), _ = mod0.simulate`: lines [38]

Interpretation:

The author code applies cumulative masks by switching off `e_r` from 2007Q4 and then switching off `e_cbl`, `e_qe_b`, and `e_qe_k` over the stored residual-shock path.
