# AI-PostDoc Diplomatic Reviewer-Interrogator Proposal Patch

Date: 2026-06-14

Purpose:

```text
Patch the live proposal so it answers deeper product-killer questions in persuasive narrative form,
not Q&A.
```

Reader model:

```text
Assume the reviewer is nice, professional, cultured, and never openly antagonistic. Write as if two
well-spoken diplomats are negotiating politely while both know every phrase has strategic meaning.
The prose should be warm and professional on the surface, with a hostile-reviewer spine underneath.
```

## Skeptical Audit

The previous product-first rewrite answered the first wave of objections: what is the product, who
uses it, what output appears, and why it is not merely a prompt. The next fatal gap is deeper:

```text
What actually enforces discipline?
Can the agent bypass the gate?
Does this add PI work?
What is the difference from master plans and subplans?
What exactly is buildable first?
What is MCP, AGENTS.md, validator, CLI, and permission harness supposed to do?
```

If these questions are not answered in the main body, the proposal can still die as a polished
governance story.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the proposal answer the deeper reviewer objections in narrative form before the reader has to ask them? |
| baseline | current product-first 18-page proposal after 0.859BF |
| primary criterion | main body includes a human-readable enforcement/product-boundary section that distinguishes records from product, master plans from enforceable state, AGENTS.md from harness control, and PI confirmation from PI clerical burden |
| veto diagnostics | section reads as Q&A, table, governance doctrine, or implementation fog; does not answer bypass/enforcement/PI burden; implies product capability or implementation readiness |
| explanatory diagnostics | PDF build, text extraction, focused term checks, local read |
| not concluded | proposal acceptance, funding readiness, product capability, implementation readiness, BGS correctness, runtime/model-file authorization, `.mod`/YAML authorization |

## Required Artifact Delta

Add an early narrative section, after the five-minute product experience and before the formal
proposal ask, that explains:

```text
text files are storage, not the product
PI gives ordinary instructions; Workbench extracts state
PI confirms boundaries lightly, not by filling forms
AGENTS.md teaches discipline but cannot enforce it
MCP gate exposes state and verdicts
permission/tool harness blocks protected actions
validators reject overclaiming outputs and illegal transitions
master programs advise; Workbench gates transitions
first build controls one narrow tool surface first
```

## Non-Claims

This plan authorizes proposal prose repair and PDF/text rebuild only. It does not authorize product
acceptance, funding readiness, product capability, implementation readiness, runtime/model-file
work, `.mod`/YAML work, BGS correctness, thesis progress, or unsupervised autonomy.
