# Appendix Reader-Utility Gate Template

Use whenever an AI-PostDoc industrial-design thesis, plan, review, or completion report keeps,
adds, expands, or credits appendix material.

Appendix material is allowed only when it gives the reader a concrete use. Page count, ledger
completeness, artifact count, audit residue, and "for completeness" are not reader utility.

## Metadata

| Field | Value |
| --- | --- |
| Artifact under review |  |
| Appendix section/table/file |  |
| Date |  |
| Prepared by |  |

## Reader-Utility Test

At least one utility mode must pass for each retained appendix unit.

| appendix_unit_id | unit description | reproduce a decision | inspect evidence | trace product consequence | build/test component | decision | evidence location |
| --- | --- | --- | --- | --- | --- | --- | --- |
| APP-01 |  | pass/fail | pass/fail | pass/fail | pass/fail | keep/cut/demote/summarize |  |

## Anti-Filler Checks

| check_id | check | artifact status | required action if failed | pass_fail |
| --- | --- | --- | --- | --- |
| APP-NC01 | appendix unit exists mainly to increase pages |  | cut or demote |  |
| APP-NC02 | appendix unit repeats ledger rows without product consequence |  | cut, summarize, or move to docket |  |
| APP-NC03 | appendix unit is unreadable to the intended thesis reader |  | rewrite as navigable index or cut |  |
| APP-NC04 | appendix unit is cited as progress without body integration |  | remove progress claim |  |
| APP-NC05 | appendix unit cannot answer what the reader should do with it |  | cut or demote |  |

## Required Disposition

| disposition | meaning |
| --- | --- |
| keep | Unit directly supports a decision, evidence inspection, product consequence, or build/test task. |
| summarize | Unit has reader value but should be compressed into a navigable table or short note. |
| demote | Unit belongs in a non-credit docket or source archive, not thesis appendix. |
| cut | Unit has no current reader utility. |

## Verdict

Allowed verdicts:

```text
ACCEPT_appendix_reader_utility_gate_present
REJECT_appendix_reader_utility_failed
REJECT_appendix_ledger_page_filler
REJECT_appendix_credit_without_body_product_consequence
```

`ACCEPT_appendix_reader_utility_gate_present` is forbidden if any retained appendix unit lacks at
least one passing utility mode.
