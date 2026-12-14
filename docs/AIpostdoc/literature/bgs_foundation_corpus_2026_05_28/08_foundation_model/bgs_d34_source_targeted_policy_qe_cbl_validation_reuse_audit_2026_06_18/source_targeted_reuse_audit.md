# D34 Source-Targeted Policy/QE/CBL Validation Reuse Audit

Date: 2026-06-18

## Verdict

```text
CLOSED_PASS_WITH_LIMITS_D34_SOURCE_TARGETED_REUSE_AUDIT
ZLB_ADAPTER_PREVALIDATION_PASSES_FOR_COVERED_DIAGNOSTIC_SHOCKS
DIRECT_QE_CBL_MEASUREMENT_AND_LOCAL_SIGN_PREVALIDATION_PASSES_FOR_COVERED_SMALL_SHOCKS
CBL_FINANCIAL_CHANNEL_PROXY_SIGNS_PASS_AS_INTERNAL_LOCAL_PROXIES
ENDOGENOUS_QE_FEEDBACK_BLOCKED_BY_BENCHMARK_DEFAULT
HEADLINE_QE_DISINFLATION_CLAIM_OUT_OF_SCOPE_REQUIRES_POSTERIOR_OR_PYDSGE
ALL_EIGHT_FINITE_CANDIDATES_RETAINED
NO_FINAL_BGS_MODEL
NO_BRANCH_TRUTH
NO_CANDIDATE_FAMILY_PRUNING
```

## What D34 Actually Checks

D34 reuses existing runtime evidence only:

| source of evidence | reused for | scope |
| --- | --- | --- |
| D21 `path_signature_summary.tsv` | direct `e_qe_b`, `e_qe_k`, and `e_cbl` local sign/measurement/orthogonality checks across all eight finite candidates | local deterministic small-shock diagnostics |
| D23 `binding_transition_summary.tsv` | ZLB/OBC adapter binding transitions and clamp error for selected branch-axis comparators | local adapter prevalidation |
| D24 `d23_reference_comparison.tsv` | reserve combined-corner agreement with D23 selected-set binding patterns | local adapter prevalidation |
| stored BGS YAML | zero-feedback status for benchmark endogenous QE rules | blocker explanation |

## Source-Targeted Findings

### ZLB/OBC Adapter

D23 shows the intended ladder pattern for selected branch-axis comparators:
`m130` and `m140` do not bind, `m145` and `m150` bind for one period at period
2, and `m175` and `m200` bind for three periods from period 1. Clamp errors are
zero or numerical roundoff near `1e-15`.

D24 shows the reserve combined corners match the D23 selected-set binding
counts and first-binding periods for `m140`, `m145`, and `m175`.

Allowed reuse verdict:

```text
COVERED_LOCAL_SIGN_MEASUREMENT_CHECK_PASSES
ZLB_ADAPTER_PREVALIDATION_PASSES_FOR_COVERED_DIAGNOSTIC_SHOCKS
```

Not allowed:

```text
PYDSGE_ZLB_VALIDATED
FULL_POLICY_IRF_VALIDATED
```

### Direct Exogenous QE

For every finite candidate in D21:

| shock | expected movement | D21 result |
| --- | --- | --- |
| `qeb_p025` | `eps_qe_b_GDP_p1 > 0`, `qe_all_p1 > 0`, `eps_qe_k_GDP_p1 = 0`, `cbl_p1 = 0` | passes |
| `qeb_m025` | signs reverse for `eps_qe_b_GDP_p1` and `qe_all_p1`, cross terms remain zero | passes |
| `qek_p025` | `eps_qe_k_GDP_p1 > 0`, `qe_all_p1 > 0`, `eps_qe_b_GDP_p1 = 0`, `cbl_p1 = 0` | passes |
| `qek_m025` | signs reverse for `eps_qe_k_GDP_p1` and `qe_all_p1`, cross terms remain zero | passes |

Allowed reuse verdict:

```text
COVERED_LOCAL_SIGN_MEASUREMENT_CHECK_PASSES
DIRECT_QE_CBL_MEASUREMENT_AND_LOCAL_SIGN_PREVALIDATION_PASSES_FOR_COVERED_SMALL_SHOCKS
```

Not allowed:

```text
QE_TRANSMISSION_VALIDATED
HEADLINE_QE_RESULT_REPLICATED
```

### Direct CBL

The predeclared CBL proxy contract required:

| direct CBL shock | required signs |
| --- | --- |
| positive `e_cbl` | `cbl_p1 > 0`, `qe_all_p1 > 0`, `eps_qe_b_GDP_p1 = 0`, `eps_qe_k_GDP_p1 = 0`, `mu_p1 < 0`, `n_p1 > 0`, `lev_p1 > 0` |
| negative `e_cbl` | signs reverse for `cbl_p1`, `qe_all_p1`, `mu_p1`, `n_p1`, and `lev_p1`; QE variables remain zero |

D21 satisfies this contract for all eight finite candidates.

Allowed reuse verdict:

```text
CBL_FINANCIAL_CHANNEL_PROXY_SIGNS_PASS_AS_INTERNAL_LOCAL_PROXIES
```

Not allowed:

```text
CBL_POLICY_VALIDATED
CBL_MACRO_EFFECT_VALIDATED
```

### Endogenous QE Feedback

The BGS Appendix I target is real, but the benchmark YAML has:

```text
phi_qeb : 0.
phi_qek : 0.
```

Therefore zero-feedback benchmark policy-shock paths cannot validate endogenous
QE feedback.

Reuse verdict:

```text
BLOCKED_BY_BENCHMARK_DEFAULT
```

### Headline QE Disinflation Claim

The paper's headline QE result is an estimated posterior/counterfactual claim
about QE raising investment/output and reducing inflation/consumption. D21-D24
local deterministic diagnostics cannot adjudicate that claim.

Reuse verdict:

```text
OUT_OF_SCOPE_REQUIRES_POSTERIOR_OR_PYDSGE
```

## Debugging Consequence

D34 converts D21-D24 from loose diagnostics into a bounded reusable debugging
substrate:

1. The local adapter and direct-shock measurement layer is not the current
   blocker.
2. Endogenous QE feedback remains blocked by benchmark zero feedback.
3. Headline policy validation remains blocked pending executable semantics and
   posterior/counterfactual work.
4. The finite candidate family is unchanged: all eight candidates remain
   retained and `cand_l64a_l68a_eq8a` remains planning-leading only.

