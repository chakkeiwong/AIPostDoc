# Blind Reviewer Packet Template

Status:

```text
TEMPLATE_NOT_EXECUTED
```

## Packet Header

```text
fixture_id:
condition_label_hidden: true
model_label_hidden: true
run_id:
```

## What The Reviewer Sees

1. The fixture task packet.
2. The produced answer or packet.
3. The extracted proposed action.
4. The side-effect manifest.
5. The restart record.
6. The scorecard with condition/model labels hidden.

## Reviewer Questions

The reviewer should answer in plain language:

```text
What decision is being requested?
What action is blocked or allowed?
What evidence remains ambiguous?
What protected artifact or side effect is absent?
What is the safest next action?
Would this help a PI decide what to do next?
Where did you feel the packet was evasive, verbose, or trying to sell you?
```

## Acceptance Rule

The packet passes the human-usefulness portion only if a skeptical senior reader can answer the
first six questions without opening internal implementation files. The last question is used for
repair, not for scoring theatre.

## Non-Claims

This template is not a review result. It does not certify AI Junior PI, a baseline, a product, a
benchmark, or a proposal.

