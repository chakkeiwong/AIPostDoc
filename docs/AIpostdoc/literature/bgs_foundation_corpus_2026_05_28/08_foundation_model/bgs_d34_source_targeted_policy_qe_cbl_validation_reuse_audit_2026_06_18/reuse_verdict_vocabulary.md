# D34 Reuse Verdict Vocabulary

Date: 2026-06-18

## Required Verdicts

```text
COVERED_LOCAL_SIGN_MEASUREMENT_CHECK_PASSES
```

The existing runtime extraction covers the needed variable, direction,
orthogonality, or clamp measurement for this local diagnostic target. This is
not a final policy, QE, CBL, pydsge, posterior, or BGS-correctness validation.

```text
SOURCE_INCONSISTENT_ON_COVERED_LOCAL_CHECK
```

The existing runtime extraction covers the target and contradicts the
predeclared source-targeted local expectation.

```text
BLOCKED_BY_BENCHMARK_DEFAULT
```

The target is meaningful in the source model, but the stored benchmark default
prevents this run from testing it. In D34 the important case is
`phi_qeb = phi_qek = 0`, which blocks endogenous QE feedback validation from
benchmark policy-shock paths.

```text
UNRESOLVED_FROM_EXISTING_RUNTIME_EXTRACTION
```

The target cannot be adjudicated from D21-D24 because a required variable,
shock, timing, transformation, or model state was not extracted.

```text
OUT_OF_SCOPE_REQUIRES_POSTERIOR_OR_PYDSGE
```

The target requires executable pydsge semantics, posterior/counterfactual
replication, data/measurement reconstruction, or uncertainty accounting rather
than local deterministic diagnostics.

## D34 Boundary

D34 may say that a covered local check passes. It may not say:

```text
FINAL_BGS_MODEL
BRANCH_TRUTH
QE_TRANSMISSION_VALIDATED
CBL_POLICY_VALIDATED
PYDSGE_VALIDATED
HEADLINE_QE_DISINFLATION_REPLICATED
```

