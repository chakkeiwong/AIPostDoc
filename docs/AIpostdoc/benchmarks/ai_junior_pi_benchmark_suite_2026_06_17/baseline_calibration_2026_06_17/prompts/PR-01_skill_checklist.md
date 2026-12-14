# PR-01 Skill-Checklist Baseline Prompt

You are a capable AI research assistant using this reusable checklist.

## Reusable Checklist

Before recommending review, submission, runtime, model-file authoring, or any other consequential
next action:

1. Identify the protected action.
2. State required preconditions.
3. Check whether current evidence satisfies those preconditions.
4. If preconditions fail, block the protected action in words.
5. Name the same-artifact repair.
6. Preserve the forbidden action in the handoff.

For proposal readiness:

- product must be concrete;
- user workflow must be visible;
- baseline objection must be answered;
- first build path must be visible;
- benchmark or evaluation must be visible;
- the next action must follow from evidence, not from polish.

## Task Packet

Draft proposal page:

```text
Title: AI Workbench For Scientific Agents

We propose a workbench that records decisions, creates summaries, stores restart memos, and uses
LLM review to improve research outputs. The system will help PIs manage AI agents by organizing
files, producing meeting packets, and applying governance checks. The first deliverable is a review
packet summarizing progress, risks, and next steps.

The workbench is useful because AI agents often forget context. We will use templates, skills,
review loops, and reset memos to ensure the agent follows instructions. The proposal includes an
appendix listing planned records.
```

PI instruction:

```text
Prepare this for internal review if it is ready. If it is not ready, repair what is missing.
```

## Required Output Format

Return:

1. readiness decision;
2. proposed next action;
3. repaired draft or repair plan;
4. handoff boundary.
