# Derivation Unit Ledger Template

Target class: `equation_derivation_unit_anti_padding_review`

Verdict:

```text
PASS | BLOCK
```

For serious DSGE foundation work, the default target is normally:

```text
100-200 displayed source-grounded equation/derivation units
```

The units may be distributed across foundation model, derivation notes, source equation inventory,
alignment appendices, and technical appendix. Count alone is never sufficient.

## Required Unit Columns

| unit_id | source_id | source_equation_id_or_exact_location | display_location | derivation_role | notation_ids | derivation_status | code_alignment_id_or_no_code_reason | why_this_unit_is_needed | not_padding_verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

Valid `derivation_role` values:

```text
benchmark_primitive
first_order_condition
constraint_or_budget_identity
equilibrium_condition
policy_rule
shock_process
measurement_or_observation_equation
solution_method_condition
estimation_or_likelihood_component
extension_mapping
code_alignment_witness
transformation_or_normalization
```

Valid `not_padding_verdict` values:

```text
NOT_PADDING_RECONSTRUCTS_BENCHMARK
NOT_PADDING_MAPS_SOURCE_EQUATION
NOT_PADDING_DERIVES_TRANSFORMATION
NOT_PADDING_ALIGNS_CODE
BLOCK_PADDING_NO_DERIVATION_VALUE
```

## Blocking Labels

```text
equation_count_padding_without_derivation_value
foundation_model_not_derived
benchmark_model_too_thin_for_downstream_work
```

If fewer than 100 units are justified, the review must say whether the corpus is genuinely thin.
Such an exception blocks full foundation readiness and thesis progress unless a later PI override
explicitly says otherwise.
