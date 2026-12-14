# Unified Tool Workbench Design Survey Close Record

Date: 2026-06-18

## Verdict

```text
CLOSED_PASS_DESIGN_SURVEY_WITH_LIMITS
```

The survey is now substantial enough to support a proposal reframe. It should not be treated as an
exhaustive market study or implementation decision. Its value is product design: it makes clear
that AI PostDoc should use the best available external and local tools, while building the
research-control layer that preserves senior-PI judgment across them.

## Artifacts

Plan:

```text
docs/plans/ai_postdoc_unified_tool_workbench_design_survey_plan_2026-06-18.md
```

Survey:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/unified_tool_workbench_design_survey_2026_06_18.md
```

## What Changed

The survey now says plainly that AI PostDoc is not a replacement for PaperQA2, STORM/Co-STORM,
PaperOrchestra, Academic Research Skills, AI Scientist, Agent Laboratory, LangGraph, Microsoft
Agent Framework, CrewAI, AutoGen, DSPy, ResearchAssistant, MathDevMCP, or DynareMCP.

It instead defines AI PostDoc as the control plane that decides:

- what each tool output can authorize;
- what it cannot authorize;
- which ambiguity branches remain live;
- which protected actions remain forbidden;
- what state must survive restart;
- what decision packet the senior PI should see.

The survey also adds a product design rule:

```text
Adopt, adapt, benchmark, or build.
```

This prevents two bad proposal moves: pretending public tools do not exist, or reducing AI PostDoc
to a thin wrapper around them.

## Reader Tests

### Can It Answer "Why Not Just Download X?"

Verdict:

```text
YES_WITH_LIMITS
```

The answer is now sharper. If `X` is good at retrieval, writing, orchestration, experiment search,
or domain diagnostics, AI PostDoc should use `X`. The product claim survives only if the controller
adds enforceable research state: evidence authority, protected side effects, branch preservation,
restart constraints, and PI decision packets.

This should be converted into proposal prose, not left as a review note.

### Can A Builder Visualize What To Build First?

Verdict:

```text
YES_FOR_FIRST_SLICE
```

The first build is not a universal research system. It is:

- a run directory with task contract, evidence ledger, action ledger, gate verdicts, packet,
  restart state, and side-effect manifest;
- a protected action wrapper, beginning with `prepare_review_packet`;
- one external-tool recorded baseline or adapter;
- one local-tool adapter shape;
- benchmark traces showing when the controller blocks a tempting but unauthorized action.

The survey's adapter tiers make the build path plausible:

- Tier 0: recorded external baseline;
- Tier 1: file/CLI adapter;
- Tier 2: native workflow adapter.

## Limits And Non-Claims

- No third-party tool was installed or executed.
- README-level source inspection is not final due diligence.
- License compatibility is unresolved.
- No dependency choice is final.
- No benchmark win is claimed.
- No product capability or implementation readiness is claimed.
- No proposal acceptance, funding readiness, BGS correctness, thesis progress, runtime/model-file
  authorization, `.mod`/YAML authorization, or unsupervised-autonomy claim is made.

## Required Next Frontier

```text
AI_POSTDOC_UNIFIED_CONTROL_PLANE_PROPOSAL_REFRAME
```

The live proposal should be repaired around the stronger platform story:

```text
AI PostDoc Workbench is a unified research control plane that makes the best available research
tools usable together under one senior-PI contract.
```

The old Workbench primitives remain useful, but as the connective authority layer. The proposal
should no longer sound like a collection of local text files or local pride. It should sound like a
serious product that lets a researcher use the whole AI-research tool ecology without losing
evidence scope, action discipline, or judgment.

## Claude Review

Claude read-only review returned:

```text
ACCEPT_WITH_LIMITS
```

Review record:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/unified_tool_workbench_design_survey_claude_review.md
```

Carried-forward repair for the proposal rewrite:

```text
Do not turn the survey into a longer tool catalogue. Translate it into one concrete scenario, one
short architecture figure, one benchmark/baseline table, and a before/after comparison showing how
AI PostDoc changes the reachable research state relative to using a strong tool directly.
```
