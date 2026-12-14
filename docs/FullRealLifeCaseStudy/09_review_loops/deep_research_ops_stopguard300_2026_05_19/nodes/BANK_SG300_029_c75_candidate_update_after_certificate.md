# BANK-SG300-029: C.75 Candidate Update After Sign Certificate

Date: 2026-05-19
Operation id: `OP-029`
Selected node: `CH-BANK-C75-SOURCE-GENERATION-PROOF-03`
Primary node: `BANK-SG300-C75`
Target chapter: Banking mechanism
Review target: `documented_candidate_model`

## Research Question

Does the new in-run sign certificate change the C.75 documented candidate status?

## Update

The candidate remains:

```text
documented_candidate_model_ACCEPT_branch_local
```

with strengthened proof support for local sign arithmetic.

## What Changes

- The plus/minus difference is now certified in the Stopguard300 operation record.
- The source-generation proof target is more precise.
- The final typo claim remains blocked.

## What Does Not Change

- No corrected banking model claim.
- No implementation-ready `.mod` claim.
- No final C.75 paper-error claim.

## Backpropagation

Banking readiness improves to:

```text
C75_documented_candidate_with_in_run_sign_certificate_and_source_generation_gap
```
