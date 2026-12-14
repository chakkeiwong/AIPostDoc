# Phase 4A-1 Native Usage Compatibility Amendment Review

Date: 2026-07-11

Scope: read-only review of the narrow native Codex `0.144.1` terminal-usage
compatibility repair. This review did not authorize a provider/model call,
packet freeze, treatment, Phase 4B, or any product/scientific claim.

## Reviewed Change

- require exactly `input_tokens`, `cached_input_tokens`, `output_tokens`, and
  `reasoning_output_tokens`;
- require every value to be a non-Boolean, nonnegative integer;
- require `reasoning_output_tokens <= output_tokens`;
- preserve unknown-field and recursive duplicate-member rejection.

## Reviewer Verdict

The fresh read-only reviewer reported:

> No material blockers. The change exactly admits the pinned native
> four-field usage object while preserving strict unknown-field rejection,
> scalar bounds, and non-bool typing. The subset constraint does not widen
> authority.
>
> VERDICT: AGREE

Status: `AGREE_FOR_NARROW_COMPATIBILITY_AMENDMENT_ONLY`.

