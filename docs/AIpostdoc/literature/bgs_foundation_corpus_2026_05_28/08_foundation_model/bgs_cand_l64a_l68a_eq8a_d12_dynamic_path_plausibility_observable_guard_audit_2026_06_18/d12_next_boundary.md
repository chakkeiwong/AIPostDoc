# D12 Next Boundary

Recommended next boundary:

```text
BGS_CAND_L64A_L68A_EQ8A_D13_FINANCIAL_BLOCK_SCALE_SIGN_SOURCE_AUDIT
```

Purpose:

```text
D12 shows the OccBin/ZLB interface remains valid, but the broad dynamic path audit blocks on the
financial block. The largest overall response is `mu`, and the largest watched response is bank
net worth `n`. Before further runtime interpretation, audit the NRP-011 to NRP-017 financial block
scale, sign, units, and source mapping, especially `mu`, `nu_k`, `lamb_k`, `omeg`, `n`, `nn`, and
the L64/L68 branch-dependent rows.
```

Required D13 checks:

```text
stay in document/runtime-audit mode; no source YAML edit and no source .mod edit
inspect source/YAML rows NRP-011--NRP-017 and baseline derivation notes
map `mu`, `MU`, `nu_k`, `lamb_k`, `omeg`, `n`, `nn`, `lev` units and normalizations
compare D12 impact signs/magnitudes against financial block equations
decide whether the blocker is a scale/unit issue, L64/L68 branch issue, shock-size artifact,
or acceptable diagnostic magnitude with a documented explanation
```

Possible D13 verdicts:

```text
D13_FINANCIAL_BLOCK_SCALE_SIGN_AUDIT_PASS_WITH_LIMITS
D13_FINANCIAL_BLOCK_SCALE_UNIT_BLOCKER
D13_L64_BRANCH_RECHECK_REQUIRED
D13_L68_BRANCH_RECHECK_REQUIRED
D13_SHOCK_SIZE_ARTIFACT_CLASSIFIED
```

Forbidden D13 claims:

```text
NO_POLICY_IRF_VALIDATION
NO_QE_TRANSMISSION_VALIDATION
NO_ESTIMATION
NO_LIKELIHOOD_OR_POSTERIOR
NO_PYDSGE_VALIDATION
NO_BRANCH_TRUTH_WITHOUT_SOURCE_AUDIT
NO_FINAL_BGS_MODEL
NO_BGS_CORRECTNESS
```

