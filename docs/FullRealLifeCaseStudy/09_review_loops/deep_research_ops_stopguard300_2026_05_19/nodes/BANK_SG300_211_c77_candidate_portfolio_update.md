# BANK-SG300-211: C.77 Candidate Portfolio Update

Date: 2026-05-20
Operation id: `OP-211`
Selected node: `CH-BANK-C77-RUNTIME-SOURCE-GENERATION-03`
Primary node: `BANK-SG300-C77`
Operation type: `candidate_model_documentation_operation`
Target chapter: Candidate model portfolio
Review target: `documented_candidate_model`

## Portfolio Update

Add candidate:

```text
DCM-BANK-C77-BANK-HELD-NEW-BANKER-ENTRY-V4
```

Relationship to existing banking candidates:

- complements `DCM-BANK-C71-C76-LOCAL-INCENTIVE-NETWORTH`;
- remains separate from `DCM-BANK-C75-YAML-MINUS-SDF-RATIO`;
- informs but does not promote `DCM-DYN-ITER07B-DIAGNOSTIC-SOURCE-PARITY`.

## Claim Delta

The banking portfolio now has distinct candidates for incentive/net-worth mechanics, SDF/sign
convention, and new-banker entry domain. That is closer to the user's desired "set of reasonable
models" than a single all-or-nothing corrected model.
