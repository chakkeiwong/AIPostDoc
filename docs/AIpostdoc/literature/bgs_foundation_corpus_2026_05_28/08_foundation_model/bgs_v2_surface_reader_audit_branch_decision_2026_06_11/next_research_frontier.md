# Next Research Frontier

Date: 2026-06-11

## Recommended Larger Next Unit

```text
L64A_SDF_DEPENDENCY_PROPAGATION_DERIVATION_PACKET
```

This should be a larger no-runtime packet, not a one-file checkpoint. It should propagate the
selected first-expansion branch through the SDF-dependent rows:

```text
NRP-012 shadow value of capital assets
NRP-013 shadow value of long bonds
NRP-014 shadow value of net worth
NRP-015A banker SDF branch row
NRP-016 old-bank net worth timing context
```

It must also repair the review-noted derivation limit:

```text
FULLY_REDERIVE_CONTINUATION_BRACKET_TERM
```

The current first-expansion packet inherits the bracket linearization from prior artifacts. The
next packet should show the derivative of

```text
(1 - theta) + theta (1 + mu_t) nu_{n,t}
```

under the local scaled-deviation convention, then map the result to:

```text
theta * NU_N * ((1 + MU) * nu_n + MU * mu)
```

## Required Outputs For The Next Unit

| output | purpose |
| --- | --- |
| `sdf_dependency_source_sequence.md` | source-led C.34/C.35/C.36/C.37/C.75/C.76 sequence |
| `l64a_dependency_derivation.md` | propagate L64A through NRP-012 to NRP-016 |
| `l64b_stress_derivation_notes.md` | record where printed-positive branch creates or avoids contradictions |
| `l64c_fallback_boundary.md` | specify when unresolved placeholder remains necessary |
| `branch_promotion_table.md` | decide whether L64A remains first expansion after dependency propagation |
| `review_and_close_record.md` | local and Claude review, with no-runtime boundary |

## Still Blocked

```text
NO_MOD_AUTHORING
NO_YAML_EDIT
NO_PYDSGE_OR_DYNARE_RUNTIME
NO_SINGLETON_BGS_MODEL
NO_BRANCH_TRUTH_CERTIFIED
```
