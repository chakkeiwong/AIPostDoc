# CS66 Claude Read-Only Review Prompt

You are Claude acting as a skeptical read-only reviewer for Codex.

Repository root:

```text
/home/chakwong/python/DynareMCP
```

Do not edit files. Do not run experiments. Inspect the CS66 supplement and return a concise verdict.

Target artifact:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_cs66_evidence_integrity_acceptance_test_spec_2026_06_27.tex
```

Rendered context:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.txt
```

Plan:

```text
docs/plans/ai_junior_pi_cs66_evidence_integrity_acceptance_test_spec_plan_2026-06-27.md
```

Persistent-error source:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs65_missing_review_result_persistent_error_2026_06_27.md
```

Review question:

Does CS66 translate the live missing-review-result failure into a human-readable, testable product
requirement, or does it read like ordinary audit/governance prose?

Standards:

1. A skeptical reviewer should understand the phantom-review failure without knowing our filenames or CS
   labels.
2. The section should define concrete product behavior: what is blocked, what is repaired, and what evidence
   unlocks the next action.
3. It should add useful first-sprint acceptance tests, not vague discipline slogans.
4. It must preserve thin-wrapper fairness.
5. It must not claim implementation readiness, product capability, benchmark victory, funding readiness, BGS
   correctness, runtime/model-file authorization, or unsupervised autonomy.

Return exactly:

```text
VERDICT: ACCEPT_WITH_LIMITS or REPAIR_REQUIRED

MUST_FIX:
- ...

SHOULD_FIX:
- ...

READER_RETELL:
- What problem does the section say AI Junior PI prevents?
- What is the first observable product behavior?

TESTABILITY:
- Are the acceptance tests concrete enough?

BASELINE_FAIRNESS:
- Can the thin wrapper fairly win or tie?

READER_RISK:
- Where could this still feel like governance prose?

OVERCLAIM_RISK:
- Any claim too strong?

RECOMMENDED_PATCH:
- Concrete same-artifact repairs if needed.
```
