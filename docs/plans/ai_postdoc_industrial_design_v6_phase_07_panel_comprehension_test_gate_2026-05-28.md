# V6 Phase 07 Panel Comprehension Test Gate

Output artifact:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/panel_comprehension_package_2026_05_28/panel_comprehension_test.md
```

Unit contract:

Create a test that checks whether a fresh critical panel reviewer can understand the product
proposal without repo history.

Required content:

- 12 comprehension questions from the v6 master program;
- plain-language answer key;
- pass/fail scoring with this fixed threshold:
  - 12/12 required questions must have correct plain-language answers;
  - at least 10/12 answers must be answerable from the first half of the proposal/PDF;
  - 0 answers may require raw trace IDs, object IDs, event IDs, or prior governance history;
  - failure of any of questions 1-5 or 8-10 fails the whole test;
- allowed evidence sources from the proposal;
- forbidden answer dependencies: prior drafts, internal review history, raw trace IDs, object IDs,
  or repo-specific governance memory;
- simulated fresh-reviewer result.

Immutable comprehension table:

| qid | question | critical | answer source required from proposal/PDF | must be answerable from first half | raw-ID/history dependency allowed | verdict |
| --- | --- | --- | --- | --- | --- | --- |
| Q01 | What is the AI Postdoc Workbench? | yes | exact section/page required | yes | no | PASS/BLOCK |
| Q02 | Who uses it? | yes | exact section/page required | yes | no | PASS/BLOCK |
| Q03 | What pain does it solve? | yes | exact section/page required | yes | no | PASS/BLOCK |
| Q04 | What is the MVP? | yes | exact section/page required | yes | no | PASS/BLOCK |
| Q05 | What is not in the MVP? | yes | exact section/page required | yes | no | PASS/BLOCK |
| Q06 | What does the user do first? | no | exact section/page required | yes | no | PASS/BLOCK |
| Q07 | What happens after the system finds a weak step? | no | exact section/page required | yes | no | PASS/BLOCK |
| Q08 | What is the first build path? | yes | exact section/page required | yes | no | PASS/BLOCK |
| Q09 | Why is that build path first? | yes | exact section/page required | yes | no | PASS/BLOCK |
| Q10 | What gets built first? | yes | exact section/page required | yes | no | PASS/BLOCK |
| Q11 | How is this different from a rules-based document generator? | no | exact section/page required | no | no | PASS/BLOCK |
| Q12 | What is not being claimed? | no | exact section/page required | no | no | PASS/BLOCK |

Each row must also include, immediately below the table or in an expanded table:

```text
quoted source excerpt
one-sentence cold-reader answer
one-sentence reason the excerpt independently supports the answer without background inference
```

Machine-checkable fail-closed rule:

```text
Any blank source cell -> BLOCK.
Any blank quoted excerpt, cold-reader answer, or independent-support reason -> BLOCK.
Any critical question BLOCK -> BLOCK.
Any noncritical question BLOCK -> BLOCK unless same-artifact repair is completed and rerun.
Any "raw-ID/history dependency allowed" value other than "no" -> BLOCK.
Fewer than 10 rows marked answerable from first half -> BLOCK.
Any override, exception, alternate evidence path, or sympathetic-reader waiver -> BLOCK.
```

Contiguous opening-slice coherence test:

| field | required value |
| --- | --- |
| quoted/page-bounded contiguous opening span | required |
| cold-reader summary of problem -> user -> workflow -> MVP -> output -> payoff -> why approve now | required |
| no cross-section hopping | required PASS |
| no raw-ID/history dependency | required PASS |
| integrated narrative, not FAQ/checklist only | required PASS |

If the proposal can answer Q01-Q12 only through scattered sections or an FAQ-like checklist, this
test blocks even when individual answers are extractable.

Veto diagnostics:

- questions test traceability instead of product comprehension;
- answer key uses private vocabulary;
- pass threshold is absent;
- pass threshold is weaker than 12/12 required questions with critical-question fail-closed rules;
- immutable Q01-Q12 table is absent or has blank source/verdict cells;
- any Q01-Q12 row lacks quoted excerpt, cold-reader answer, or independent-support reason;
- quoted excerpt does not independently support the answer without background inference;
- any override, exception, alternate evidence path, or sympathetic-reader waiver is allowed;
- contiguous opening-slice test is absent or fails;
- proposal is extractable as answers but not coherent as an integrated reading experience;
- simulated reviewer is too sympathetic;
- test can pass while product/user/pain/MVP/build path are unclear;
- no explicit block for less than 75 percent approval estimate.

Same-artifact repair rule:

Repair the same test until it would fail the v5 PDF under the current human-readability diagnosis.

Pass condition:

The test can reject a correct but incomprehensible proposal.

Integration condition:

Future proposal/PDF must pass this test before final review.

Non-claims:

Passing the simulated test does not certify actual panel approval.
