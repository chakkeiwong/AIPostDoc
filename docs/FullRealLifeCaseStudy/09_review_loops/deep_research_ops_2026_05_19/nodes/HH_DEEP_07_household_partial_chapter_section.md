# HH-DEEP-07 Chapter Section Candidate: Household Block

Date: 2026-05-19
Primary node: `HH-DEEP-01`
Child node: `CH-HH-CHAPTER-PACKAGE-01`
Target chapter: Household block
Target class: `chapter_package`

## Operation Summary

This operation writes a reader-facing partial household chapter section from the admitted household
operations. It is not a final chapter package: the full budget/multiplier derivation and C.57 visual
witness remain blocked. It counts as a chapter-writing operation because it creates new scholarly
exposition with explicit claim statuses, not a controller summary.

## Section Draft

### Household Problem And Timing

The household side of the BGS reconstruction starts from a representative household problem with
external habit, labor disutility, real asset returns, and three savings instruments: one-period
deposits, government bonds, and capital claims. The paper source establishes that these asset
positions are end-of-period stocks and that capital and government-bond positions are subject to
portfolio adjustment costs. This supports the local interpretation of the YAML household portfolio
equations as first-order conditions for asset shares, but it does not by itself certify every
steady-state scaling coefficient.

### Admitted Local Claims

| Claim | Evidence | Status |
| --- | --- | --- |
| C.52 Euler recursion uses the YAML `h/gamma` normalization. | `HH_DEEP_02_euler_recursion_packet.md`; YAML line 27 | `proved_under_marginal_utility_proxy_and_return_sign` |
| Opposite return-sign Euler world is generically wrong. | `HH_DEEP_02_euler_recursion_packet.md` | `rejected` |
| C.55-C.56 are local portfolio-cost FOC candidates. | `HH_DEEP_03_portfolio_budget_boundary_packet.md`; `HH_DEEP_05_budget_source_witness_packet.md` | `source_supported_local_candidate` |
| Household SDF convention constrains banking C.75 sign worlds. | `HH_DEEP_04_sdf_banking_bridge_packet.md` | `cross_chapter_dependency_admitted` |
| C.57 `h/gamma` and `h*gamma` worlds are not generically equivalent. | `HH_DEEP_06_c57_growth_normalization_adjudication.md` | `generic_equivalence_rejected` |

### Blocked Claims

The chapter cannot yet claim a full household primitive derivation. Three gates remain open:

1. the exact nonlinear-to-linear budget multiplier normalization;
2. the loglinear scaling from quadratic portfolio costs to `pac*KH` and `pac*BH`;
3. the rendered visual witness for C.57 before declaring a paper typo or source-text error.

### Economic Interpretation

The household block now provides a coherent partial story. Habit persistence and trend normalization
shape the consumption Euler equation; portfolio adjustment costs make household asset shares respond
to excess returns; and the household SDF convention is upstream of the banking SDF sign decision.
This is enough for partial thesis exposition, but not enough for a final corrected household model.

## Chapter Package Gate Status

| Gate | Status |
| --- | --- |
| model background | `partial_pass` |
| notation table | `partial_pass` |
| assumptions | `partial_pass` |
| derivations/proofs | `partial_pass_local_only` |
| source citations | `partial_pass` |
| competing worlds | `pass` |
| rejected worlds | `pass` |
| implementation implications | `partial_pass` |
| final chapter acceptance | `fail_full_derivation_missing` |

## Chapter Readiness Delta

Household readiness improves to:

```text
partial_household_chapter_section_candidate_with_explicit_gate_failures
```

This chapter section is suitable for a `partial_thesis_candidate` or `frontier_monograph_candidate`.
It is not suitable for a `thesis_grade_candidate`.
