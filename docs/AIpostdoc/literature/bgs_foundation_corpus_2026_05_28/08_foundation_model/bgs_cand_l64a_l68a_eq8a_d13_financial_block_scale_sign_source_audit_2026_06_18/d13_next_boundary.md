# D13 Next Boundary

Recommended next boundary:

```text
BGS_CAND_L64A_L68A_EQ8A_D14_FINANCIAL_NORMALIZATION_AND_SHOCK_SIZE_LADDER
```

Purpose:

```text
D13 found that the specific D12 `mu` spike is not direct evidence of an NRP-011
sign or denominator defect. It is a normalization-amplified `nu_k` response
under large diagnostic monetary shocks. D13 does not resolve general unit or
L64/L68 branch questions. Before policy/QE/BGS interpretation, extract or run a
normalization-aware shock ladder that distinguishes diagnostic shock size,
percent-style linear variables, and economically readable magnitudes.
```

Required D14 checks:

```text
prefer extraction from existing D10/D11/D12 saved results before new runs
include small nonbinding shocks and near-threshold binding shocks
report raw `mu`, `nu_k`, `n`, `nn`, `lev`, `rd`, `rk`, `q`, `rn`, `r`
report scaled/normalized readings and shock-size relative to `sig_r=0.3`
decide whether remaining magnitude concerns require branch comparator runs,
smaller economic-shock nonbinding analysis, or a written scaling contract
```

Forbidden D14 claims:

```text
NO_POLICY_IRF_VALIDATION
NO_QE_TRANSMISSION_VALIDATION
NO_ESTIMATION
NO_LIKELIHOOD_OR_POSTERIOR
NO_PYDSGE_VALIDATION
NO_BRANCH_TRUTH
NO_FINAL_BGS_MODEL
NO_BGS_CORRECTNESS
```
