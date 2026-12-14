# Fresh Panel Reviewer Model

## Unit Contract

Define the fresh critical panel reviewer whose comprehension controls v6 proposal promotion.

## Reviewer Background

The reviewer is product/design/research literate. They understand graduate-level research
workflows, research-software proposals, MVP boundaries, evidence, and risk. They are not a repo
insider.

## What The Reviewer Does Not Know

The reviewer does not know:

- the v2-v5 governance history;
- BGS repair lineage;
- previous thesis snapshots or prior review targets;
- raw trace IDs, object IDs, event IDs, or object-version chains;
- the meaning of PATH-A before it is translated as the first local build path;
- why the reset memo exists.

## Review Behavior

The reviewer reads quickly and skeptically. They penalize jargon, hidden assumptions, vague value,
and artifacts that are technically traceable but not understandable. Their question is not "does
the repo contain enough governance?" Their question is:

```text
Would I approve this as a serious industrial product design proposal?
```

## Unaided Approval Questions

The reviewer must be able to answer without background memory:

1. What is the AI Postdoc Workbench?
2. Who uses it?
3. What pain does it solve?
4. What is the MVP?
5. What is outside the MVP?
6. What does the user do first?
7. What happens after the system finds a weak step?
8. What is the first build path and why?
9. What gets built first?
10. How is this different from a rules-based document generator?
11. What evidence supports the product design?
12. What is not being claimed?

## Rejection Triggers

The reviewer rejects the proposal if:

- they cannot state the product in two plain sentences;
- the opening depends on internal IDs or repo history;
- user pain is vague or absent;
- the MVP and non-MVP boundary are unclear;
- the proposal reads like compliance or document governance rather than a product;
- the first build path is missing or unbuildable;
- the document-generator distinction is not explicit;
- risks are sanitized or non-claims are used as a substitute for value;
- the estimated approval probability is below 75 percent;
- implementation readiness, production readiness, PATH-A code existence, BGS correctness, or
  corrected-model status is claimed.

## Diagnostic Checklist

| veto check | result | evidence |
| --- | --- | --- |
| reviewer too sympathetic or insider-like | PASS | model says reviewer knows no repo history, raw IDs, prior targets, or reset context |
| reviewer can rely on repo history | PASS | all approval questions must be answerable unaided |
| reviewer tests only traceability | PASS | central decision asks whether to approve a serious industrial product design proposal |
| rejection triggers absent | PASS | rejection triggers listed above |
| no 75 percent approval target | PASS | rejection trigger blocks estimates below 75 percent |

## Same-Artifact Repair Log

```text
No repair required after local diagnostic. The model is deliberately critical and can reject a
technically correct but human-unreadable proposal.
```

## Final Verdict

```text
PASS
```

## Non-Claims

This reviewer model does not certify actual panel approval.
