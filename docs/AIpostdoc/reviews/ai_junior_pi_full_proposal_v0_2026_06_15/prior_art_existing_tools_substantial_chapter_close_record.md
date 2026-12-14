# Prior-Art And Existing-Tools Substantial Chapter Close Record

Date: 2026-06-18

## Verdict

```text
CLOSED_PASS_PRIOR_ART_EXISTING_TOOLS_SUBSTANTIAL_CHAPTER_WITH_LIMITS
```

## Objective

Repair the proposal after reader concern that the existing-tools discussion was still too short and
that the proposal lacked a real literature/prior-art survey. The defect was material: a reviewer
could reasonably suspect reinvention, missing citations, or superficial knowledge of the existing
ecosystem.

Plan:

```text
docs/plans/ai_postdoc_prior_art_and_existing_tools_substantial_chapter_2026-06-18.md
```

Live proposal:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.tex
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.pdf
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.txt
```

## What Changed

Section 14 was expanded and renamed:

```text
Prior Art, Existing Tools, And The "Is This Just X?" Test
```

The chapter now covers:

- retrieval-augmented generation and scientific-paper RAG;
- reasoning, acting, tool use, self-consistency, Reflexion, Tree of Thoughts, and process
  supervision;
- autonomous and assisted research systems such as AI Scientist, AI Scientist-v2, and Agent
  Laboratory;
- knowledge curation and writing systems such as STORM/Co-STORM, PaperOrchestra, and Academic
  Research Skills;
- orchestration and LM-programming substrates such as AutoGen, LangGraph, Microsoft Agent
  Framework, CrewAI, and DSPy;
- adjacent memory, guardrail, approval-workflow, checkpoint, and policy-middleware concerns;
- local scientific engines: ResearchAssistant, MathDevMCP, and DynareMCP;
- what prior art already gives us;
- the research-control authority gap;
- why this is not merely a skill file;
- source/tool-family decisions;
- selection criteria, prototype ledger, current build decision, build consequence, standing
  landscape gate, and kill test.

The canonical contribution sentence is now near the start of the chapter:

```text
AI Junior PI is a benchmarked research-control layer over strong existing research tools: it is not
a new retriever, writer, experiment agent, orchestration framework, or skill file.
```

The section now says explicitly that the map is representative, not exhaustive, and that the
current survey supports prototype selection pressure rather than final dependency, license,
security, or procurement decisions.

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
87 pages
```

Text extraction:

```text
pdftotext ai_junior_pi_full_proposal_v0.pdf ai_junior_pi_full_proposal_v0.txt
```

Focused rendered-text checks found:

```text
Prior Art, Existing Tools, And The "Is This Just X?" Test
The Prior-Art Map
What The Prior Art Already Gives Us
The Gap: Research-Control Authority Across Tools
Why This Is Not Merely A Skill File
Memory, guardrails, and approval workflows
Native Success, Control Failure
representative, not exhaustive
benchmarked research-control layer
Standing Landscape Gate
The Kill Test
```

Strict log grep for fatal errors, LaTeX warnings, package warnings, pdfTeX warnings, overfull
boxes, and underfull boxes returned no matches after the final rebuild.

## Claude Review

Review record:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/prior_art_existing_tools_substantial_chapter_claude_review.md
```

Claude Round 1 verdict:

```text
PASS_WITH_LIMITS
```

After same-artifact repair, Claude follow-up verdict:

```text
PASS_WITH_LIMITS
```

Remaining accepted limit:

```text
The native-success/control-failure example is compact rather than a richer end-to-end named-tool
case carried through a full protected transition.
```

This becomes the next frontier rather than a blocker for the current prior-art chapter.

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
TARGET_READER_REVIEW_OF_PRIOR_ART_AND_EXISTING_TOOLS_CHAPTER
```

Secondary improvement frontier:

```text
NAMED_TOOL_END_TO_END_PROTECTED_TRANSITION_EXAMPLE
```

Review question:

```text
Does Section 14 now persuade a skeptical reviewer that we understand the prior art and are proposing
a real research-control contribution rather than reinventing retrieval, writing, experiment
automation, orchestration, skill files, guardrails, or memory?
```
