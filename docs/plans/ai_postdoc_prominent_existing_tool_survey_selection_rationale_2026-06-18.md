# AI PostDoc Prominent Existing-Tool Survey And Selection Rationale Plan

Date: 2026-06-18

## Objective

Patch the live proposal so the existing-tools discussion is prominent, explicit, and decision
oriented. A reviewer should not have to know PaperQA2, STORM, PaperOrchestra, Academic Research
Skills, AI Scientist, Agent Laboratory, LangGraph, Microsoft Agent Framework, CrewAI, AutoGen, or
DSPy in advance.

The proposal must explain:

- what each relevant tool family is;
- why the selected candidates are among the best first candidates for this proposal's purpose;
- what the project will adopt, adapt, benchmark, monitor, or avoid rebuilding;
- why none of these tools alone settles the AI PostDoc product question;
- how the decision changes the build plan.

Live proposal:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.tex
```

## Skeptical Plan Audit

Verdict:

```text
PASS_TO_EXECUTE_WITH_SCOPE_LIMITS
```

Risks:

- A tool survey can become a dry market map that slows the proposal.
- The proposal can sound like it has already selected dependencies without installation, license
  review, or benchmark execution.
- The phrase "best" can overclaim; the correct claim is "best first candidates for our purpose
  after bounded README-level review."
- A reviewer may reject the proposal if tool decisions are not justified.
- A reviewer may miss the tool survey if it remains late and unadvertised.

Plan repair:

- Add an early executive-summary pointer: this proposal does not reinvent public tools; it surveys
  them and integrates the best candidates where appropriate.
- Upgrade the existing-tools section from narrative landscape to selection rationale.
- Use reader-facing prose with a compact decision table only where it saves cognitive effort.
- State selection criteria explicitly.
- Keep limits and non-claims visible.

## Evidence Contract

Question:

```text
Can the proposal make the existing-tool survey and selection logic prominent enough that a skeptical
reviewer understands what tools are being considered, why those tools are chosen, and what AI
PostDoc still contributes?
```

Primary criterion:

```text
The rebuilt PDF contains an early pointer and a later prominent section with explicit selection
criteria, candidate descriptions, decisions, rationales, and limits.
```

Veto diagnostics:

- The proposal still only lists tool names.
- The proposal assumes the reviewer already knows the tools.
- The proposal says "best" without criteria.
- The proposal hides the review in an appendix-like location without early signposting.
- The proposal claims final dependency selection, superiority, or benchmark wins without evidence.

Non-claims:

- No external tool was installed or executed.
- No license compatibility decision.
- No final dependency selection.
- No benchmark execution or AI PostDoc win.
- No product capability, implementation readiness, funding readiness, proposal acceptance, BGS
  correctness, thesis progress, runtime/model-file authorization, `.mod`/YAML authorization, or
  unsupervised autonomy claim.

## Planned Edits

1. Patch the executive summary / product thesis area with a visible paragraph pointing to the
   existing-tool survey and selection rationale.
2. Patch `Existing Tools, Reuse, And The "Is This Just X?" Test` into a more explicit selection
   review:
   - selection criteria;
   - tool-family descriptions;
   - decision and rationale for each candidate family;
   - "why not sufficient alone" explanation;
   - build consequence.
3. Rebuild PDF.
4. Extract text and verify the relevant phrases are present.
5. Write close record and patch master plan.

## Next Frontier

```text
TARGET_READER_REVIEW_OF_TOOL_SURVEY_AND_CONTROL_PLANE_PROPOSAL
```
