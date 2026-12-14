# CS63 Claude Read-Only Review Prompt

You are Claude acting as a read-only skeptical reviewer for Codex.

Repository root:

```text
/home/chakwong/python/DynareMCP
```

Do not edit files. Do not run experiments. Inspect the referenced proposal content and return a concise
verdict.

Target artifact:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_cs63_implementation_benchmark_backing_2026_06_27.tex
```

Useful rendered context:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.txt
```

Plan and live-error context:

```text
docs/plans/ai_junior_pi_cs63_implementation_benchmark_backing_plan_2026-06-27.md
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs62_post_close_invalid_stop_persistent_error_2026_06_27.md
```

Review question:

Does the CS63 section materially improve the proposal by making the two case-study chapters build-visible
and benchmarkable, or is it still mostly names and slogans?

Apply these standards:

1. A skeptical reviewer should be able to visualize what a first-year builder would implement first.
2. The section should explain why this is more than a prompt, skill file, reset memo, or checklist.
3. The product advantage should be operational protection, not prettier prose or stricter reminders.
4. Benchmark fixtures should be concrete enough to become tests.
5. The live controller failure, where Codex stopped at a phase close even though the next frontier was
   known, should be discussed as evidence without becoming private-process clutter.
6. The section must not claim final proposal readiness, implementation readiness, benchmark victory,
   funding readiness, BGS correctness, runtime/model-file authorization, or unsupervised autonomy.
7. Public proposal prose should be readable without knowing internal file names, CS labels, or prior
   lane history.

Return exactly these sections:

```text
VERDICT: ACCEPT_WITH_LIMITS or REPAIR_REQUIRED

MUST_FIX:
- ...

SHOULD_FIX:
- ...

BEST_CURRENT_STRENGTH:
- ...

BASELINE_RISK:
- Could a strong prompt/skill/checklist/thin wrapper match this? Where?

READER_RISK:
- Where would a seasoned academic/industrial reviewer still feel this is vaporware or private process?

BUILD_VISIBILITY_RISK:
- What object, interface, algorithm, scoring rule, diagram, or test is missing for a builder?

OVERCLAIM_RISK:
- Any claim that is too strong?

RECOMMENDED_PATCH:
- A concrete same-artifact patch plan, if needed.
```
