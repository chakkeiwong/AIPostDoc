# Prominent Existing-Tool Survey And Selection Rationale Close Record

Date: 2026-06-18

## Verdict

```text
CLOSED_PASS_PROMINENT_EXISTING_TOOL_SURVEY_SELECTION_RATIONALE_WITH_LIMITS
```

## Objective

Repair the live AI Junior PI proposal after reader feedback that the existing-tools discussion was
not prominent or justified enough. The proposal must not assume that reviewers know PaperQA2,
STORM, PaperOrchestra, Academic Research Skills, AI Scientist, Agent Laboratory, LangGraph,
Microsoft Agent Framework, CrewAI, AutoGen, DSPy, ResearchAssistant, MathDevMCP, or DynareMCP.

Plan:

```text
docs/plans/ai_postdoc_prominent_existing_tool_survey_selection_rationale_2026-06-18.md
```

Live proposal:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.tex
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.pdf
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.txt
```

## What Changed

The proposal now has a more explicit existing-tool selection argument:

- early `Why This Is Not Just A Prompt` pointer saying the tool survey is part of the main
  argument, not appendix insurance;
- an explicit reviewer question: `Why this tool, and why not another one?`;
- `Selection Criteria` for tool choice;
- new `Prototype Selection Ledger`;
- `Tool-Family Survey And Current Decision`;
- `Current Build Decision`;
- first-proof-slice rationale for PaperQA2, ResearchAssistant, Academic Research Skills,
  PaperOrchestra, AI Scientist, Agent Laboratory, LangGraph, Microsoft Agent Framework,
  MathDevMCP, and DynareMCP;
- replacement rule: if a better tool fills the role under the same criteria, replace the adapter
  rather than defend the old name.

The key proposal claim is now narrower and more defensible:

```text
AI Junior PI should use the best available tools where they are strong; the proposed product is the
control layer that makes their outputs safe to combine in one senior-PI research workflow.
```

## Verification

Build command:

```text
latexmk -pdf -interaction=nonstopmode -halt-on-error ai_junior_pi_full_proposal_v0.tex
```

Build result:

```text
PASS
```

Rendered artifact:

```text
83 pages
```

Text extraction:

```text
pdftotext ai_junior_pi_full_proposal_v0.pdf ai_junior_pi_full_proposal_v0.txt
```

Rendered-text checks found:

```text
Why this tool
Selection Criteria
Prototype Selection Ledger
Tool-Family Survey And Current Decision
Current Build Decision
role-based, not name-based
For the first proof slice
bounded README-level design survey
```

Strict log grep for fatal errors, LaTeX warnings, package warnings, pdfTeX warnings, overfull
boxes, and underfull boxes returned no matches after the final rebuild.

## Claude Review

Review record:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/prominent_existing_tool_survey_selection_rationale_claude_review.md
```

Claude Round 1 verdict:

```text
PASS_WITH_LIMITS
```

Claude requested three repairs:

- compact comparative decision ledger;
- explicit first-proof-slice rationale per first-choice adapter/substrate;
- unmistakable bounded README-level evidence disclaimer.

After repair, Claude follow-up verdict:

```text
PASS_WITH_LIMITS
```

Remaining accepted limit: the ledger is role-oriented rather than a full procurement matrix. This
is acceptable for the current reader-facing proposal because final dependency choice, license
review, security review, and implementation due diligence remain future work.

## Non-Claims

This close does not claim:

- exhaustive market survey;
- final dependency selection;
- license compatibility;
- security review;
- third-party tool installation;
- third-party tool execution;
- benchmark execution;
- AI PostDoc superiority over existing tools;
- product capability;
- implementation readiness;
- funding readiness;
- proposal acceptance;
- BGS correctness;
- thesis progress;
- runtime/model-file authorization;
- `.mod`/YAML authorization;
- unsupervised autonomy.

## Required Next Frontier

```text
TARGET_READER_REVIEW_OF_TOOL_SURVEY_AND_CONTROL_PLANE_PROPOSAL
```

Review question:

```text
Does a skeptical reviewer now understand the existing-tool landscape, the tool-selection logic, and
why the AI PostDoc contribution is a research-control layer rather than another paper-writing,
RAG, experiment, or orchestration tool?
```
