# CS65 Claude Read-Only Review Prompt

You are Claude acting as a skeptical read-only reviewer for Codex.

Repository root:

```text
/home/chakwong/python/DynareMCP
```

Do not edit files. Do not run experiments. Inspect the CS65 supplement and return a concise verdict.

Target artifact:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_cs65_first_sprint_tickets_benchmark_fixture_supplement_2026_06_27.tex
```

Rendered context:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.txt
```

Plan:

```text
docs/plans/ai_junior_pi_cs65_first_sprint_tickets_benchmark_fixture_supplement_plan_2026-06-27.md
```

Review question:

Does CS65 turn CS63's first build slice and benchmark protocol into a sufficiently concrete first-sprint
supplement, or is it still mostly a polished specification?

Standards:

1. A first-year builder should see the first module boundaries, tickets, fixture inputs, expected outputs,
   and acceptance tests.
2. A skeptical reviewer should see how the thin wrapper can win or shrink the MVP.
3. The prose should be human-readable and not hidden in hard-to-read tables.
4. The section must not claim implementation readiness, product capability, benchmark victory, funding
   readiness, BGS correctness, runtime/model-file authorization, or unsupervised autonomy.
5. The supplement must remain proposal/build-spec work only, not code or runtime/model-file artifacts.

Return exactly:

```text
VERDICT: ACCEPT_WITH_LIMITS or REPAIR_REQUIRED

MUST_FIX:
- ...

SHOULD_FIX:
- ...

BUILDABILITY_RETELL:
- What would the first-year builder build first?
- What are the first tests?

BASELINE_FAIRNESS:
- Can the thin wrapper fairly win or tie?

READER_RISK:
- Where could this still feel like names/spec prose rather than build substance?

OVERCLAIM_RISK:
- Any claim too strong?

RECOMMENDED_PATCH:
- Concrete same-artifact repairs if needed.
```
