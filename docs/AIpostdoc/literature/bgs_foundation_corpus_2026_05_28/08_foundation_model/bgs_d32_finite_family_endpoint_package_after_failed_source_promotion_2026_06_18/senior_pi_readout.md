# Senior PI Readout: D32 Endpoint

Date: 2026-06-18

## Bottom Line

We do not have a final singleton BGS model. We have a finite family of eight
retained candidate reconstructions and one planning-leading candidate:

```text
cand_l64a_l68a_eq8a
```

That candidate is the best implementation/debug target under the current source
hierarchy and diagnostics, but it is not certified as branch truth.

## Why We Stop This Branch-Promotion Loop

The work after the D27 final debug report asked whether the remaining branches
could be demoted.

Local source authority in D29 could not demote:

```text
L64-B
L64-C
L68-B
EQ8-B
```

The bounded external freshness probe in D31 found no new public source
authority, erratum, revised source, repository rationale, or author-code
explanation that resolves the ambiguity.

So the honest endpoint is non-identifiability with a planning-leading
candidate, not a final corrected BGS model.

## What This Means For Debugging

The next useful debugging block is no longer "find the true branch" from the
same evidence. It is to choose and execute a validation target:

```text
BGS_POLICY_QE_CBL_VALIDATION_CONTRACT
```

That means turning the BGS paper's policy/QE/CBL claims into explicit expected
signs, variables, shock paths, and veto diagnostics, then checking whether the
planning-leading candidate and retained comparators can pass those tests.

## Guardrails

```text
NO_FINAL_BGS_MODEL
NO_BRANCH_TRUTH
NO_CANDIDATE_FAMILY_PRUNING
NO_BGS_CORRECTNESS_CLAIM
```

D32 is a good endpoint for the source-ambiguity loop. It is not the end of model
validation.
