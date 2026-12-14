# Reader-Understanding Contract Template

Purpose: steer MS04-MS06 delta expansion after a thin or unclear foundation-substrate block. This
artifact is non-authoritative. It cannot certify literature, foundation, benchmark, thesis,
Snapshot, executable, readiness, product-capability, or prose progress.

## Identity

| field | value |
| --- | --- |
| Case or paper |  |
| Corpus directory |  |
| Triggering gate | `foundation_substrate_block_gate` |
| Triggering blocker |  |
| Date |  |
| Author/agent |  |
| Certification scope | `non_authoritative_steering_only` |

## Required Contract Rows

| row | answer | pass/fail |
| --- | --- | --- |
| plain-language benchmark mechanism | Explain the selected primary benchmark in 5-10 sentences without repo history, private audit IDs, or governance vocabulary. |  |
| reader prerequisites | Name what a macro-finance/DSGE reader must understand before the project-specific paper appears. |  |
| essential equation families | List equation families needed for understanding, not raw row IDs alone. |  |
| current opacity map | Name which current source-equation/derivation rows are audit residue, summary-only, extension-only, method-only, or missing for explanation. |  |
| future explanation paragraph map | For each proposed family of new units, name the future paragraph or mechanism explanation it will support. |  |
| extension boundary | State what belongs to the primary foundation, macro backbone, project extension, and method/no-run layer. |  |
| educated-outsider two-minute question | Name what a fresh educated reader would still ask after two minutes. |  |
| row-count risk | State how row-count expansion could become ritualized for this lane. |  |
| veto criterion | Block if row count rises while the plain-language mechanism remains unclear. |  |
| non-claim boundary | State that this contract is not thesis prose, foundation prose, model reconstruction, executable validation, benchmark completion, or product capability. |  |

## Required Verdict

One of:

```text
READER_UNDERSTANDING_CONTRACT_READY_FOR_DELTA_PLAN
reader_understanding_contract_missing
reader_understanding_contract_private_vocabulary_only
reader_understanding_contract_treated_as_progress
row_count_rises_but_mechanism_remains_unclear
```

## Next Frontier

If ready:

```text
explanatory_derivation_delta_plan
```

If blocked, repair this contract before adding any new MS04-MS06 rows.
