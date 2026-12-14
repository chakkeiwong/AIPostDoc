# AI PostDoc Unified Tool Workbench Design Survey Plan

Date: 2026-06-18

## Objective

Write a substantial, human-readable design survey for the AI PostDoc proposal with the new product
thesis:

```text
AI PostDoc is a unified research control plane that wraps the best available external tools, the
current DynareMCP/MathDevMCP/ResearchAssistant stack, and new Workbench control primitives into a
coherent junior-PI workflow.
```

The survey is not a neutral market map. It asks what product should be built.

## Skeptical Plan Audit

Verdict:

```text
PASS_TO_EXECUTE_WITH_SCOPE_LIMITS
```

Material risks:

- The survey could become a dry table dump that does not help the proposal.
- The word "wrapper" can sound trivial if the document does not explain why tool routing,
  evidence authority, protected actions, restart state, and human decision packets are hard.
- The survey could overpromote local tools instead of adopting the best external tools.
- The survey could overclaim source inspection as exhaustive market due diligence.
- External agent frameworks such as LangGraph, Microsoft Agent Framework, CrewAI, AutoGen, and
  DSPy may already solve orchestration/state pieces that should be reused or benchmarked.
- Domain systems such as PaperQA2, STORM/Co-STORM, PaperOrchestra, Academic Research Skills, AI
  Scientist, and Agent Laboratory overlap strongly with claimed AI PostDoc functions.

Plan repair:

- Organize by product function and control-plane responsibility, not by tool list.
- Treat local and external tools symmetrically: use the best tool available.
- Define what AI PostDoc owns: task contract, evidence authority, routing, protected side effects,
  restart state, branch preservation, adapter contracts, evaluation, and PI packet synthesis.
- Define what it should delegate: literature RAG, knowledge exploration, paper assembly,
  experiment search, general agent orchestration primitives, proof/algebra checks, DSGE/model
  diagnostics, and source management where existing tools are strong.
- Include no-go conditions and adoption consequences.

## Evidence Contract

Question:

```text
Given the external tools and local MCPs available, what should AI PostDoc actually build, borrow,
wrap, benchmark, or avoid rebuilding?
```

Comparators and sources:

- external research tools: AI Scientist v1/v2, Academic Research Skills, PaperOrchestra, PaperQA2,
  STORM/Co-STORM, Agent Laboratory;
- external orchestration/programming tools: LangGraph, Microsoft Agent Framework, CrewAI, AutoGen,
  DSPy;
- local tools: DynareMCP, MathDevMCP, ResearchAssistant as described in local plans/docs and
  available MCP/tool surfaces.

Primary criterion:

```text
The survey lets a proposal reviewer and first-year builder understand why AI PostDoc should be a
unified research control plane, which existing tools it should leverage, what remains nontrivial,
and how the first implementation should route work through adapters.
```

Veto diagnostics:

- The survey says "we build everything."
- The survey says "just wrap tools" without nontrivial control-plane mechanisms.
- The survey compares only against weak prompts and ignores strong frameworks.
- The survey lacks a concrete build implication.
- The survey is not understandable to a human reader.

Non-claims:

- No external tool was installed or run.
- No license compatibility decision is final.
- No final dependency choice is made.
- No AI PostDoc superiority is claimed.
- No product capability, implementation readiness, funding readiness, proposal acceptance, BGS
  correctness, thesis progress, runtime/model-file authorization, `.mod`/YAML authorization, or
  unsupervised-autonomy claim is made.

## Planned Artifact

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/unified_tool_workbench_design_survey_2026_06_18.md
```

## Execution Result

Status:

```text
CLOSED_PASS_DESIGN_SURVEY_WITH_LIMITS
```

The survey now includes:

- a bounded README-level source pass over AI Scientist v1/v2, PaperQA2, STORM/Co-STORM, Agent
  Laboratory, Academic Research Skills, PaperOrchestra, LangGraph, Microsoft Agent Framework,
  CrewAI, AutoGen, and DSPy;
- a product thesis that AI PostDoc should be a unified research control plane rather than another
  universal research agent;
- explicit adoption, adaptation, benchmark, and build decisions;
- adapter tiers for recorded baselines, file/CLI adapters, and native workflow adapters;
- the central distinction between workflow mechanics supplied by external frameworks and
  research-control semantics that AI PostDoc must define;
- proposal consequences for reframing local Workbench primitives as the connective authority
  layer around external and local domain engines.

Limits:

- no tool was installed or executed;
- no license compatibility or dependency selection is final;
- no exhaustive market survey is claimed;
- no product capability, implementation readiness, benchmark win, funding readiness, proposal
  acceptance, BGS correctness, runtime/model-file authorization, `.mod`/YAML authorization, or
  unsupervised-autonomy claim is made.

## Next Frontier

After the survey, patch the master plan and use the survey as substrate for a proposal reframe:

```text
AI_POSTDOC_UNIFIED_CONTROL_PLANE_PROPOSAL_REFRAME
```

The proposal reframe should add or repair a major section:

```text
AI PostDoc As A Unified Research Control Plane
```

That section should explain, in human proposal prose, that the product is not a local-tools pride
project and not a thin wrapper. It is the control layer that lets PaperQA2, STORM, PaperOrchestra,
Academic Research Skills, AI Scientist, Agent Laboratory, orchestration frameworks, ResearchAssistant,
MathDevMCP, DynareMCP, and frontier coding agents work inside one senior-PI research contract.

Claude read-only review accepted the survey with limits. The next proposal rewrite must avoid
becoming a longer tool catalogue. It should include:

- one concrete scenario;
- one short architecture figure;
- one benchmark/baseline table;
- one before/after comparison showing how AI PostDoc changes the reachable research state relative
  to direct use of a strong external tool.
