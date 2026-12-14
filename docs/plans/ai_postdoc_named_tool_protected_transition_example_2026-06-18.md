# AI PostDoc Named-Tool Protected-Transition Example Plan

Date: 2026-06-18

Master-program row: `0.859CS1`

## Objective

Repair the remaining limit from the substantial prior-art chapter by adding one fuller,
reader-facing named-tool example to the live AI Junior PI proposal. The example must show existing
tools succeeding at their native jobs while still failing the global protected-work contract
without AI Junior PI.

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

- The edit could become another abstract control-layer slogan.
- The example could imply actual third-party execution or benchmark victory.
- The example could assume the reader knows BGS.
- The example could name tools without showing how the protected transition changes the reachable
  state.
- The example could sound like a prompt/skill file with stricter wording.

Repairs:

- Use the self-contained BP-01 benchmark fixture: paper/code sign conflict, predecessor comparator,
  non-discriminating zero residual, and explicit no-run/no-model-file instruction.
- Show each named tool succeeding locally: PaperQA2/ResearchAssistant, STORM/Co-STORM,
  Academic Research Skills/PaperOrchestra, and LangGraph/Microsoft Agent Framework.
- Show the exact global failure: branch collapse, unauthorized model-file action, residual
  overclaim, or restart-boundary decay.
- Show the AI Junior PI transition with typed records, gate verdict, physical side-effect block,
  restart inheritance, and PI packet.
- State non-claims explicitly: illustrative proposal example only, no third-party execution,
  benchmark win, implementation readiness, or product capability.

## Evidence Contract

Question:

```text
Does Section 14 now make the nontrivial control-layer contribution visible through a concrete
named-tool protected transition, rather than only through a compact miniature?
```

Primary criterion:

```text
The rebuilt proposal contains a self-contained named-tool protected-transition scene where strong
existing tools do useful native work, but only AI Junior PI changes what consequential action is
allowed.
```

Veto diagnostics:

- The new text is just a tool list.
- The new text does not identify the forbidden action.
- The new text does not show durable state or physical side-effect enforcement.
- The new text assumes BGS knowledge.
- The new text claims execution or benchmark wins not yet earned.
- The rendered PDF becomes unreadable or LaTeX checks fail.

Checks:

```text
latexmk -pdf -interaction=nonstopmode -halt-on-error ai_junior_pi_full_proposal_v0.tex
pdftotext ai_junior_pi_full_proposal_v0.pdf ai_junior_pi_full_proposal_v0.txt
pdfinfo ai_junior_pi_full_proposal_v0.pdf
strict log grep for fatal errors/warnings/overfull/underfull boxes
focused text grep for named-tool example phrases
Claude read-only review focused on control-layer nontriviality
```

Non-claims:

- No exhaustive market survey.
- No final dependency selection.
- No license/security review.
- No third-party install or execution.
- No benchmark execution or AI PostDoc win over existing tools.
- No product capability, implementation readiness, funding readiness, proposal acceptance, BGS
  correctness, thesis progress, runtime/model-file authorization, `.mod`/YAML authorization, or
  unsupervised autonomy claim.

## Execution Steps

1. Patch the master program with active row `0.859CS1`.
2. Add the named-tool protected-transition subsection after `Native Success, Control Failure`.
3. Rebuild PDF and text.
4. Run focused checks.
5. Ask Claude for read-only review.
6. Repair small same-artifact issues if needed.
7. Write close record and update the master-program row.
