# D32 Final Endpoint Decision

Date: 2026-06-18

## Endpoint

The justified endpoint after D17-D31 is:

```text
BGS_FINITE_FAMILY_NON_IDENTIFIABILITY_ENDPOINT_WITH_PLANNING_LEADING_CANDIDATE
```

The planning-leading candidate is:

```text
cand_l64a_l68a_eq8a
```

This is not a final BGS model.

## Why This Is The Endpoint

D17-D24 established that the finite candidate family can be evaluated under
covered isolated diagnostics and that branch differences have interpretable
roles:

- L64-B is a major financial stress comparator.
- L68-B is a smaller but real QE/asset-base comparator.
- EQ8-B is an investment-channel comparator.
- The covered diagnostic OBC threshold pattern is branch-invariant across the
  finite family.

D29 then asked whether local source authority can demote the retained branches.
It cannot:

```text
FAIL_TO_DEMOTE_L64B
FAIL_TO_DEMOTE_L64C
FAIL_TO_DEMOTE_L68B
FAIL_TO_DEMOTE_EQ8B
```

D31 then ran the one bounded external freshness probe authorized by D30. Current
public artifacts match the prior 2026-06-10 retrieval and no direct
source-authority resolution was found:

```text
NO_EXTERNAL_SOURCE_AUTHORITY_RESOLUTION_FOUND
CURRENT_PUBLIC_ARTIFACTS_MATCH_PRIOR_RETRIEVAL
```

Therefore a singleton final BGS model is not justified. The scientifically
honest endpoint is a planning-leading candidate plus retained finite comparator
family.

## What Can Be Claimed

```text
The current reconstruction provides a documented planning-leading BGS candidate,
`cand_l64a_l68a_eq8a`, and a retained finite comparator family. Runtime
diagnostics, local source-authority triage, and bounded external-source
freshness checks do not justify pruning the retained branches or claiming a
final singleton BGS model.
```

## What Cannot Be Claimed

```text
NO_BRANCH_TRUTH
NO_FINAL_BGS_MODEL
NO_CANDIDATE_FAMILY_PRUNING
NO_POLICY_IRF_VALIDATION
NO_QE_TRANSMISSION_VALIDATION
NO_CBL_POLICY_VALIDATION
NO_PYDSGE_VALIDATION
NO_BGS_CORRECTNESS_CLAIM
```

## Endpoint Status

```text
CLOSED_PASS_WITH_LIMITS_D32_FINITE_FAMILY_ENDPOINT_PACKAGE_AFTER_FAILED_SOURCE_PROMOTION
```
