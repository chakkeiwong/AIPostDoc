# Source Timing Anchor Table

Date: 2026-06-07

Break:

```text
BREAK-L64-001
```

## Primary BGS Anchors

| anchor_id | source | lines or location | timing content | role |
| --- | --- | --- | --- | --- |
| `L64SRC-BGS-C23` | `04_text_extracts/bgs_qe_primary_pdftotext.txt` | lines 2687-2711 | banker value is dated `t` and discounts terminal wealth at `t+1` through `beta Lambda_{t+1}/Lambda_t` | establishes forward Bellman timing |
| `L64SRC-BGS-C24` | same | lines 2714-2727 | old-bank net worth at `t` uses assets chosen at `t-1`; deposit repayment uses `Rd_{t-1}`; text says the deposit rate raised at `t-1` is determined in that same period | source authority for lagged deposit-rate repayment |
| `L64SRC-BGS-C34` | same | lines 2810-2818 | banker SDF is `Omega_t = (Lambda_t/Lambda_{t-1})[(1-theta)+theta(1+mu_t)nu_{n,t}]` | source authority for current `Omega_t` depending on the one-period household SDF from `t-1` to `t` |
| `L64SRC-BGS-C37` | same | lines 2831-2846 | `nu_{n,t}= beta E_t Omega_{t+1} Rd_t` | source authority for current shadow value of net worth using current deposit return in the forward FOC |
| `L64SRC-BGS-C75` | same | lines 3199-3206 | linearized banker SDF prints a lagged deposit-rate term around C.75 | direct target source row, but with typography/order hazards in text extraction and PDF layout |

## BGS Code Witness Anchors

| anchor_id | source | line | content | role |
| --- | --- | --- | --- | --- |
| `L64CODE-YAML-L58` | `03_code_and_replication_sources/bgs_rnk_exo.yaml` | 58 | capital shadow value uses future `omeg(+1)`, future `rk(+1)`, and current `rd` | adjacent forward FOC timing |
| `L64CODE-YAML-L60` | same | 60 | bond shadow value uses future `omeg(+1)`, future `rb(+1)`, and current `rd` | adjacent forward FOC timing |
| `L64CODE-YAML-L62` | same | 62 | net-worth shadow value uses `nu_n = omeg(+1)+rd` | code counterpart of C.37 timing |
| `L64CODE-YAML-L64` | same | 64 | banker SDF uses `-rd(-1)` | target line |
| `L64CODE-YAML-L66` | same | 66 | old-bank net worth uses `-R*D_Y*rd(-1)` | adjacent C.24/C.76 repayment timing |

## Predecessor Anchors

| anchor_id | source | lines or location | timing content | role |
| --- | --- | --- | --- | --- |
| `L64PRED-GK2011-DEPOSITS` | `04_text_extracts/gertler_karadi_2011_jme_unconventional_monetary_policy_pdftotext.txt` | lines 240-250 | deposits obtained at time `t` pay non-contingent gross return at `t+1`; assets earn stochastic return over same period | predecessor support for predetermined deposit repayment |
| `L64PRED-GK2011-PREMIUM` | same | lines 263-276 | intermediary compares discounted asset return with deposit return in the next-period payoff | predecessor support for deposit-rate timing in bank FOCs |
| `L64PRED-GK2013-AUGSDF` | `04_text_extracts/gertler_karadi_2013_qe_1_2_3_pdftotext.txt` | lines 576-588 | augmented bank SDF equals household SDF times `Omega_{t+1}` | predecessor support for SDF timing convention |
| `L64PRED-GK2013-EXCESS` | same | lines 590-626 | bank asset excess returns compare risky asset payoffs to deposit costs | predecessor support for current FOC using deposit cost over the same one-period payoff interval |
| `L64PRED-GK2013-OMEGA` | same | lines 683-688 | `Omega_{t+1}` is the marginal value of net worth across exit/continuation states | predecessor support for the BGS C.34 bracket interpretation |

## Existing Local Derivation Anchors

| anchor_id | source | content | role |
| --- | --- | --- | --- |
| `L64LOCAL-SHADOW-SLICE` | `bgs_bank_shadow_value_linearization_second_slice.md` | maps C.34-C.38 and C.69-C.77 to YAML lines 58-68, with line 64 timing note | predecessor package that named the unresolved timing problem |
| `L64LOCAL-SCALING-BUNDLE` | `bgs_bank_scaling_and_runtime_readiness_bundle.md` | maps C.76 deposit repayment to YAML line 66 with `rd(-1)` | supports consistency between C.24/C.76 and line 66 |
| `L64LOCAL-RATE-CONTRACT` | `sw_gk_interface_contract/rate_taxonomy_and_timing_contract.md` | records banker SDF timing warning as `IFR-007` | interface contract predecessor |

## Anchor Verdict

```text
LINE64_TIMING_ANCHORS_IDENTIFIED
BGS_C24_C34_C37_C75_AND_YAML_L64_ALL_IN_SCOPE
GK_PREDECESSOR_SUPPORT_USED_FOR_TIMING_ONLY
NO_RUNTIME_AUTHORITY_IN_THIS_TABLE
```
