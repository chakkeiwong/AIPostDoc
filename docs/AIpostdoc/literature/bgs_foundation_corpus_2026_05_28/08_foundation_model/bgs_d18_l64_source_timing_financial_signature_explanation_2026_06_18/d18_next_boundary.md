# D18 Next Boundary

Date: 2026-06-18

Recommended next boundary:

```text
BGS_D19_ALL_EIGHT_OCCBIN_INTERACTION_LADDER_WITH_L64_HOTSPOT
```

Purpose:

```text
Use the D17 adapter and D15 scaling contract across all eight finite candidates
to test whether the L64 financial hotspot persists alone or interacts with
L68/EQ8 branch corners.
```

Required D19 checks:

```text
copy D6 candidates into isolated D19 package only
reuse D17 adapter transfer contract
use a small predeclared shock set, likely m145 and m175
extract binding counts, clamp errors, macro maxima, financial maxima, and
per-shock mu/n/lev ratios
cluster candidates by L64/L68/EQ8 dynamic signatures
preserve all eight finite candidates and L64-C boundary
do not claim branch truth, policy IRF validation, QE validation, or BGS correctness
```

Forbidden D19 claims:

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
