# BGS Extension Derivation Closure Audit

Date: 2026-05-25

Target class:

```text
bgs_extension_derivation_closure_review
```

## Files Under Review

- `bgs_extension_derivation_closure_plan.md`
- `bgs_extension_derivation_notes.md`
- `derivation_obligation_ledger.md`
- BGS PDF text witnesses from pages 52-58 and 71-72.
- `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml`

## Proposed Status Changes

| derivation_id | old_status | proposed_status | basis | overclaim guard |
| --- | --- | --- | --- | --- |
| DER-020 | pending | complete_for_source_to_foundation_mapping | BGS C.39-C.40, YAML `rn` and `r=rn`, PF-001 FEQ-NK-004-007 | no pydsge runtime semantics certified |
| DER-022 | pending | complete_for_source_to_code_mapping | BGS C.42-C.43/C.94-C.95, YAML GDP-share scaling | no runtime/posterior/counterfactual claim |
| DER-023 | pending | complete_for_source_to_foundation_mapping_with_code_caveat | BGS Appendix I I.1-I.2, YAML endogenous QE rules, PF-001 notional-gap interpretation | coefficient normalization caveat retained |
| DER-016 | blocked | blocked_after_source_reinspection | C.52 source witness seen, primitive habit derivation still absent | source witness not promoted to primitive derivation |
| DER-019 | blocked | blocked_after_source_reinspection | C.52 maps to habit row, growth/RANK-H2M route unresolved | not solved |
| DER-024 | blocked | blocked_after_source_reinspection | C.69-C.77 and YAML banking lines seen, primitive/timing/domain derivation absent | not solved |

## NC01-NC10 Applicability

This is not a prose-bearing approval surface for displayed thesis equations. It is approval-capable
only for derivation status updates. If later used to bless foundation or thesis prose, the live
prose artifact must still carry NC01-NC10 rows and equation-level metadata.

## Verdict Before Claude

```text
codex_pre_review_verdict = PASS_FOR_TARGETED_DERIVATION_STATUS_UPDATE
```

## Remaining Blockers

```text
DER-016/DER-019 habit primitive and growth-normalization derivation
DER-024 banking primitive/page/timing/domain derivation
runtime validation for pydsge/Dynare remains not attempted
likelihood/posterior readiness remains false
```

