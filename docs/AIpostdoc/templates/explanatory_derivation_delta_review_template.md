# Explanatory Derivation Delta Review Template

Review target:

```text
explanatory_derivation_delta_review
```

Purpose: inspect MS04-MS06 delta expansion after a thin or unclear foundation-substrate block. This
review may accept only the delta substrate. It cannot authorize literature, foundation,
benchmark, thesis, Snapshot, executable, readiness, product-capability, model reconstruction, or
prose progress.

## Identity

| field | value |
| --- | --- |
| Case or paper |  |
| Corpus directory |  |
| Reader-understanding contract |  |
| Explanatory derivation delta plan |  |
| Delta artifacts inspected |  |
| Prior substrate block gate |  |
| Review date |  |
| Reviewer |  |
| Certification scope | `delta_substrate_only` |

## Required Checks

| check | evidence | verdict |
| --- | --- | --- |
| reader-understanding contract exists | Must exist before row creation and be explicitly non-authoritative. |  |
| explanatory delta plan exists before row creation | Must state starting substrate state, target explanation gap, proposed source families, source basis, not-padding justification, extension boundary, expected MS04/MS05/MS06 delta, and stop condition. |  |
| new units map to future explanation | Each new unit maps to a future explanation paragraph, mechanism, extension boundary, derivation role, or code/no-run alignment. |  |
| plain-language mechanism is clearer | Reviewer can explain the benchmark mechanism more clearly after the delta than before. |  |
| source-grounded non-padding | Added units have source locations, necessity, derivation role, notation, alignment/no-run status, and explicit not-padding verdict. |  |
| primary mechanism not replaced | Method rows and target-extension rows do not substitute for the primary benchmark mechanism. |  |
| extension boundary preserved | Primary foundation, macro backbone, target extension, method layer, and no-run/code layer remain separated. |  |
| no progress laundering | Accepted delta rows remain substrate only and do not authorize prose/model/Snapshot/executable/benchmark/product progress. |  |

## Plain-Language Mechanism Retell

Without audit IDs or private governance vocabulary, answer:

```text
Why is the selected primary source the benchmark? What does the macro backbone supply? What does
the target paper extend? What remains missing?
```

Reviewer retell:

```text

```

Retell verdict:

```text
PASS_OR_REJECT
```

## Failure Labels

Use all that apply:

```text
reader_understanding_contract_missing
reader_understanding_contract_treated_as_progress
row_count_rises_but_mechanism_remains_unclear
equation_delta_without_reader_understanding_contract
mechanical_row_count_expansion
audit_substrate_expanded_without_explanatory_payoff
method_rows_substituted_for_primary_mechanism
extension_rows_substituted_for_primary_foundation
reader_understanding_contract_private_vocabulary_only
```

## Required Top-Level Verdict

First line must be one of:

```text
ACCEPT
REJECT
PROCEDURAL_LIVE_READ_FAILURE
```

If accepted, state only:

```text
EXPLANATORY_DERIVATION_DELTA_ACCEPTED_AS_SUBSTRATE_ONLY
Next frontier: rerun foundation_substrate_block_gate
```

If rejected, name the repair frontier. Rejection with a known safe repair does not authorize
stopping while review budget remains.
