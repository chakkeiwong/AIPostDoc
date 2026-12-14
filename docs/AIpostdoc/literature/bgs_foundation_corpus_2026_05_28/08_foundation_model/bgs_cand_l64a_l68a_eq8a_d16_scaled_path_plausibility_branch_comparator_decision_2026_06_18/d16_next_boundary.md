# D16 Next Boundary

Date: 2026-06-18

Recommended next boundary:

```text
BGS_CAND_L64A_L68A_EQ8A_D17_ONE_BRANCH_AWAY_OCCBIN_COMPARATOR_PREFLIGHT_AND_TINY_RUNTIME
```

Purpose:

```text
Transfer the already-working D9-D12 OccBin diagnostic machinery from the
planning-leading candidate to the three one-branch-away retained comparators,
then run a tiny branch-preserving diagnostic ladder only if parser/preflight
checks pass.
```

Required D17 candidates:

```text
cand_l64a_l68a_eq8a
cand_l64a_l68a_eq8b
cand_l64a_l68b_eq8a
cand_l64b_l68a_eq8a
```

Required D17 checks:

```text
start with isolated copies only
do not edit source YAML or source candidate .mod files
reuse D9/D12 OccBin adapter pattern only after preflight
verify parser/full-preprocessor success before runtime
use D15 scaling contract for financial variables
use a tiny predeclared shock set, preferably near threshold and stronger binding
report branch signatures as diagnostics only
preserve all eight finite candidates and L64-C boundary
```

Forbidden D17 claims:

```text
NO_SOURCE_MOD_EDIT
NO_YAML_EDIT
NO_CANDIDATE_FAMILY_PRUNING
NO_POLICY_IRF_VALIDATION
NO_QE_TRANSMISSION_VALIDATION
NO_ESTIMATION
NO_LIKELIHOOD_OR_POSTERIOR
NO_PYDSGE_VALIDATION
NO_BRANCH_TRUTH
NO_FINAL_BGS_MODEL
NO_BGS_CORRECTNESS
```
