# D105 Phase Close Record

Date: 2026-06-26

## Verdict

```text
D105_DUAL_QE_SORTED_ROOT_IMPROVES_SURFACE
```

D105 continued after D104 by testing the closest source-backed delta from the
bond-QE sorted-root repair: the parallel capital/loan QE AR(2) root block
(`rootk1/rootk2 -> rho_qe_k1/rho_qe_k2`). The diagnostic kept the D75-D pydsge
model, data, priors, and runtime size fixed, changing only the package-local
coordinate wrapper.

This is a phase close only. It is not overall BGS completion.

## Main Evidence

| item | result |
| --- | --- |
| finite log probabilities | `8192/8192` |
| accepted moves | `2821` |
| D103 global raw smoke R-hat max | `1.6163023460378547` |
| D105 global raw smoke R-hat max | `1.6163023460378547` |
| D105 minus D103 global max | `0.0` |
| D103 `rootk2` R-hat | `1.5002440806321924` |
| D105 `rootk2` R-hat | `1.383040348164824` |
| `rootk2` improvement | `0.11720373246736848` |
| capital-QE coordinate R-hat max | `1.4870706184397073` |
| top residual blocker | `sig_i`, R-hat `1.6163023460378547` |

## Interpretation

D105 supports carrying the dual-QE sorted-root wrapper forward for mechanics
diagnostics. It fixed the capital-QE root-label symptom that D104 identified
without making the global surface worse.

But D105 does not solve the model. The global surface remains blocked because
`sig_i` remains the top residual diagnostic, and the investment/nominal-policy
family was already the top residual family in D104. The correct next move is
not more QE-root sorting or a blind longer sampler rung. The next frontier is:

```text
D106_INVESTMENT_NOMINAL_POLICY_SOURCE_AUDIT_AND_RUNTIME_DELTA
```

## Nonclaims

```text
No posterior convergence.
No posterior validity.
No source YAML/data/model edit.
No final BGS truth.
No final code/doc gate pass.
No shock extraction.
No counterfactual.
No overall project completion.
```
