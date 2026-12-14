# AI PostDoc Prior-Art And Existing-Tools Substantial Chapter Plan

Date: 2026-06-18

## Objective

Expand the live AI Junior PI proposal so the existing-tools/prior-art discussion is no longer a
short defensive patch. It must become a substantial, reader-facing chapter that teaches the
reviewer the relevant landscape, cites primary sources or official repositories, and explains why
AI PostDoc is not reinventing the wheel.

Live proposal:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.tex
```

## Skeptical Plan Audit

Verdict:

```text
PASS_TO_EXECUTE_WITH_SCOPE_LIMITS
```

Material risks:

- A short name-drop survey will not satisfy a skeptical reviewer.
- A long tool catalogue can become boring and defensive.
- Prior-art claims may become stale or overbroad if they rely on memory instead of primary
  sources.
- The proposal could imply final dependency selection, license clearance, or benchmark wins.
- Omitting core agent/RAG/reasoning literature could create the impression that the team does not
  know the field.

Plan repair:

- Use primary sources and official repositories where available.
- Separate prior-art families by research job, not by tool popularity.
- State what we adopt, adapt, benchmark, or avoid rebuilding.
- Explain the remaining product gap in each family: research-control authority across tools.
- Keep the chapter human-readable and persuasive rather than turning it into a dry bibliography.

## Evidence Contract

Question:

```text
Can the proposal show enough command of prior art and existing tools that a reviewer no longer
feels the team is reinventing, omitting, or casually name-dropping the field?
```

Primary criterion:

```text
The rebuilt proposal contains a substantial prior-art/existing-tools chapter with source-linked
discussion of foundational agent/RAG literature, autonomous-science systems, literature/writing
tools, orchestration frameworks, and local scientific engines, plus explicit reuse/comparison
decisions.
```

Veto diagnostics:

- The chapter still only lists names.
- It assumes the reviewer knows the tools.
- It claims final tool choice or superiority without benchmark/license evidence.
- It does not explain why AI PostDoc still has a nontrivial role.
- It reads like defensive compliance rather than proposal substance.

Non-claims:

- No exhaustive market survey.
- No final dependency selection.
- No license/security review.
- No third-party install or execution.
- No benchmark execution or AI PostDoc win over existing tools.
- No product capability, implementation readiness, funding readiness, proposal acceptance, BGS
  correctness, thesis progress, runtime/model-file authorization, `.mod`/YAML authorization, or
  unsupervised autonomy claim.

## Planned Edits

1. Patch the master plan with an active prior-art chapter row.
2. Replace/expand the current existing-tools section with a longer proposal-grade prior-art
   chapter.
3. Rebuild PDF and extract text.
4. Run focused rendered-text and LaTeX-log checks.
5. Ask Claude for a read-only skeptical review.
6. Repair small same-artifact issues if needed, then write close record and update master plan.

## Required Next Frontier

```text
TARGET_READER_REVIEW_OF_PRIOR_ART_AND_EXISTING_TOOLS_CHAPTER
```
