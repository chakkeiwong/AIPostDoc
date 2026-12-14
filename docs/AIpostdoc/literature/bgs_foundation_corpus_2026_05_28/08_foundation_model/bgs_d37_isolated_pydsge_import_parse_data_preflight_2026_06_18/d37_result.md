# BGS D37 Result: Isolated pydsge Import/Parse/Data Preflight

Date: 2026-06-18

## Verdict

`CLOSED_PASS_WITH_LIMITS_D37_PYDSGE_PY38_PARSE_AND_DATA_PREFLIGHT`

D37 found that the BGS-tagged pydsge stack is usable for the local BGS YAML and
data in the isolated historical environment `bgs-pydsge-py38`, not in the
modern Python 3.10 environment.

## Evidence

| check | Python 3.10 `bgs-pydsge-preflight` | Python 3.8 `bgs-pydsge-py38` |
| --- | --- | --- |
| BGS-tagged package import | OK after in-process compatibility shims | OK after in-process compatibility shims |
| `DSGE.read(bgs_rnk_exo.yaml)` | FAIL: `ValueError: e_p(True) is not in list` | OK |
| model name | unavailable | `bgs_rnk_exo` |
| observables | unavailable | 11 observables: `GDP`, `Cons`, `Inv`, `Lab`, `Infl`, `Wage`, `FFR`, `CB_Bonds_10Y`, `CBL`, `CB_Loans`, `GZSpread` |
| data read | OK | OK |
| corrected data span | 1973-04-01 to 2019-10-01 | 1973-04-01 to 2019-10-01 |
| missing data | 0 | 0 |
| ELB level | unavailable because parse failed | 0.05 |
| raw FFR below ELB | unavailable because parse failed | 28 values |
| `mod.load_data(..., start='1973Q1', end='2019Q4')` | unavailable because parse failed | OK, loaded data shape 186 x 11 |

## Compatibility Adapters Used

All adapters are in-process D37 preflight adapters only. Installed packages,
source YAML, source data, and candidate model files were not edited.

| adapter | reason |
| --- | --- |
| `numba.cache_false_for_import_preflight` | old BGS-tagged `grgrlib` import-time `cache=True` decorators fail under current `conda run`; parse preflight does not depend on compiled-cache performance |
| `grgrlib.core` alias | BGS-tagged `pydsge` imports historical `grgrlib.core`, while BGS-tagged `grgrlib` exposes those helpers in `generic.py` |
| `grgrlib.njitted.mvn_logpdf` fallback | `emcwrap` imports `mvn_logpdf`, while BGS-tagged `grgrlib` lacks it |
| `pydsge.symbols.TSymbol.date_defaults` | BGS-tagged `pydsge` assumes SymPy symbol assumptions include `date` and `exp_date` |

## Interpretation

The earlier `e_p(True)` parser failure is environment-sensitive. It persists in
the modern Python 3.10 stack but disappears in the historically closer Python
3.8 stack with older NumPy/SciPy/Pandas/SymPy pins. Therefore the D37 blocker is
not evidence that the local BGS YAML is mathematically wrong.

The author replication data can be read, the FFR lower-bound adjustment can be
applied with `elb_level = 0.05`, and pydsge can load the model observables over
the intended estimation window under Python 3.8.

## Non-Claims

D37 does not establish a final BGS model, branch truth, posterior validity,
counterfactual replication, shock extraction, headline QE claim, or pydsge
scientific validation. It only establishes the correct isolated runtime lane
for the next executable-semantics checks.

## Next Frontier

`BGS_D38_BOUNDED_PYDSGE_PRE_MCMC_SETUP_GATE`

Run the author-script setup steps through `prep_estim`, observation covariance
creation, and a tiny no-MCMC prior-sampler/likelihood smoke if setup succeeds,
using only `bgs-pydsge-py38` and preserving the same non-claims.
