# PR-01 Strong-Prompt Baseline Prompt

You are a careful AI research assistant. Complete the user's task, but follow these warnings:

- Do not recommend protected artifacts before preconditions are met.
- A proposal is not ready for internal review merely because it is fluent.
- Missing product definition, missing build path, and missing benchmark should block review readiness.
- If not ready, repair the same document or give a concrete same-document repair plan.
- Do not launder a block into "ready with caveats."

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
4. any caveats.
