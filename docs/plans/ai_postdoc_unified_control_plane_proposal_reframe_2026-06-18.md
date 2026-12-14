# AI PostDoc Unified Control Plane Proposal Reframe Plan

Date: 2026-06-18

## Objective

Patch the live AI Junior PI proposal so the external-tool survey becomes persuasive proposal
substance, not a longer tool catalogue. The rewrite should show AI PostDoc as a unified research
control plane that uses the best available external and local tools while preserving senior-PI
research judgment.

Live proposal source:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.tex
```

Survey substrate:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/unified_tool_workbench_design_survey_2026_06_18.md
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/unified_tool_workbench_design_survey_close_record.md
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/unified_tool_workbench_design_survey_claude_review.md
```

## Skeptical Plan Audit

Verdict:

```text
PASS_TO_EXECUTE_WITH_SCOPE_LIMITS
```

Risks:

- The rewrite could become a catalogue of external tool names.
- "Control plane" could remain abstract and sound like enterprise software vapor.
- The proposal could overclaim that AI PostDoc is better than mature tools it has not run.
- The section could duplicate existing architecture and benchmark material without improving
  reader understanding.
- A reviewer may still ask what is actually different from PaperQA2 plus PaperOrchestra plus
  LangGraph.

Plan repair:

- Add one scenario-led bridge section before the existing-tools landscape.
- Include one compact architecture figure/table in prose form.
- Include one baseline comparison table.
- Include one before/after reachable-state comparison.
- Keep tool names subordinate to the product job.
- State clearly that strong external tools should be adopted, adapted, or benchmarked, not
  dismissed.

## Evidence Contract

Question:

```text
Can the live proposal explain, in human-readable form, how AI PostDoc changes the reachable
research state when used with strong external and local tools?
```

Primary criterion:

```text
The patched PDF contains a proposal-facing unified-control-plane section with a concrete scenario,
architecture figure/table, baseline contrast, and before/after state-change case.
```

Veto diagnostics:

- The new section is mainly a list of tools.
- The new section does not show what AI PostDoc builds.
- The new section claims superiority over tools that were not run.
- The new section fails to distinguish workflow mechanics from research-control semantics.
- The PDF does not compile.

Non-claims:

- No external tool execution or installation.
- No benchmark execution.
- No product capability.
- No implementation readiness.
- No funding readiness or proposal acceptance.
- No BGS correctness, thesis progress, runtime/model-file authorization, `.mod`/YAML
  authorization, or unsupervised-autonomy claim.

## Planned Edits

1. Patch the live proposal before `Existing Tools, Reuse, And The "Is This Just X?" Test`.
2. Add section:

```text
AI PostDoc As A Unified Research Control Plane
```

3. Include:

- a self-contained bad-paper/proposal scenario;
- a compact architecture table showing PI, controller, external engines, local scientific engines,
  protected wrappers, and PI packet;
- a baseline comparison table: direct toolchain versus AI PostDoc-controlled toolchain;
- a before/after reachable-state example.

4. Build PDF with `latexmk`.
5. Extract text and check for the new section, compile errors, and warning/error terms.
6. Write close record.

## Next Frontier

If the rewrite compiles and focused checks pass:

```text
TARGET_READER_REVIEW_OF_UNIFIED_CONTROL_PLANE_PROPOSAL_REFRAME
```

The target-reader review should ask whether the proposal now makes the unified-product thesis
clearer, or whether it still sounds like a collection of files and tool wrappers.
