# OBC-DEEP-06 Packet: OBC Fixture Badge Matrix

Date: 2026-05-19
Operation id: `OP-081`
Primary node: `DATA-OBC-DEEP-01`
Selected node: `CH-OBC-FIXTURE-BADGE-MATRIX-01`
Target chapter: OBC and diagnostic implementation semantics
Target class: `mod_candidate_promotion`

## Operation Summary

This operation turns the three diagnostic OBC `.mod` branches into a badge matrix. The goal is not
to promote any branch to runtime readiness. The goal is to state exactly what each branch proves,
what it fails closed on, and why none can stand in for pydsge OBC runtime validation.

## Source Witnesses

- YAML constrained-rate source:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:139-144,205`.
- Placeholder branch:
  `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter09-obc-placeholder/branch_report.md`.
- Product-zero branch:
  `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter09-obc-product/branch_report.md`.
- Literal-max branch:
  `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter09-obc-max/branch_report.md`.
- Prior typed inspector schema:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard150_2026_05_19/nodes/OBC_DEEP_04_typed_inspector_acceptance_schema.md`.

## Badge Matrix

| Badge | Placeholder `r=rn` | Product-zero equality | Literal `max(x_bar,rn)` | Promotion implication |
| --- | --- | --- | --- | --- |
| parse/source preservation | `pass` | `pass` | `pass_source_text` | all three are diagnostic artifacts, not correctness claims |
| timing classification | `pass` | `pass` | `pass` | `rn` state timing can be inspected without OBC runtime |
| arithmetic residual smoke | `pass_interior_fail_constrained` | `pass_static` | `blocked_unsupported_call` | residual evidence is branch-specific and cannot promote runtime |
| inequality semantics | `not_encoded` | `blocked_missing_inequalities` | `implicit_in_max_but_runtime_blocked` | typed inequality metadata is mandatory |
| regime selection | `hidden` | `blocked` | `semantic_only` | no branch supplies trusted regime selection |
| QE-gap preservation | `fails_as_global_equality` | `preserves_gap_symbolically` | `preserves_gap_by_semantic_target` | nonzero feedback worlds require explicit gap status |
| OBC runtime | `blocked` | `blocked` | `blocked` | no implementation-ready `.mod` claim allowed |

## Claim Status Delta

| Claim | Status |
| --- | --- |
| one OBC fixture dominates the other two | `rejected` |
| placeholder branch is admissible as pydsge-style source witness | `admitted_with_runtime_limit` |
| product-zero branch is admissible as arithmetic complementarity diagnostic | `admitted_with_inequality_limit` |
| literal-max branch is admissible as semantic benchmark | `admitted_fail_closed_runtime_blocked` |
| OBC runtime badge | `blocked` |

## `.mod` Candidate Delta

The OBC branch portfolio is now ranked as diagnostic evidence, not as implementation readiness:

1. `bgs-branch-iter09-obc-placeholder`: best source-placeholder witness.
2. `bgs-branch-iter09-obc-product`: best arithmetic complementarity witness.
3. `bgs-branch-iter09-obc-max`: best semantic benchmark and parser fail-closed witness.

No branch is eligible for `implementation_ready_mod` promotion without a typed runtime inspector or
trusted pydsge runtime trace.

## Chapter Readiness Delta

OBC readiness improves to:

```text
obc_fixture_portfolio_badged_runtime_promotion_blocked
```

The chapter can now teach a reader why the three OBC candidate worlds are complementary diagnostic
objects rather than competing final implementations.
