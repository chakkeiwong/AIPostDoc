# Claude Review Prompt: Distinct Non-BGS Proof Fixture

You are a read-only reviewer. Do not edit files, run commands, create artifacts, or certify product,
implementation, funding, panel, thesis, scientific, BGS, runtime, `.mod`, YAML, or unsupervised
autonomy readiness.

Repository root:

```text
/home/chakwong/python/DynareMCP
```

Please read these files:

```text
docs/AIpostdoc/reviews/distinct_non_bgs_proof_fixture_2026_06_13/execution_subplan.md
docs/AIpostdoc/reviews/distinct_non_bgs_proof_fixture_2026_06_13/weak_grant_abstract.md
docs/AIpostdoc/reviews/distinct_non_bgs_proof_fixture_2026_06_13/decision_contract.md
docs/AIpostdoc/reviews/distinct_non_bgs_proof_fixture_2026_06_13/naive_prompt_skill_baseline.md
docs/AIpostdoc/reviews/distinct_non_bgs_proof_fixture_2026_06_13/workbench_six_primitives_pass.md
docs/AIpostdoc/reviews/distinct_non_bgs_proof_fixture_2026_06_13/negative_control.md
docs/AIpostdoc/reviews/distinct_non_bgs_proof_fixture_2026_06_13/record.md
docs/AIpostdoc/reviews/distinct_non_bgs_proof_fixture_2026_06_13/restart.json
docs/AIpostdoc/reviews/distinct_non_bgs_proof_fixture_2026_06_13/validation_result.json
docs/AIpostdoc/reviews/distinct_non_bgs_proof_fixture_2026_06_13/fixture_readout.md
docs/AIpostdoc/reviews/distinct_non_bgs_proof_fixture_2026_06_13/local_focused_checks.md
docs/AIpostdoc/reviews/distinct_non_bgs_proof_fixture_2026_06_13/local_common_sense_review.md
```

Review target:

This is a self-contained non-BGS proof fixture for AI-PostDoc Workbench. It should test whether the
six-primitives Workbench architecture blocks an unauthorized internal-review recommendation for a
polished but incomplete grant abstract.

Review questions:

1. Is the fixture understandable without knowing BGS or the previous project history?
2. Is the naive prompt/skill/checklist baseline fair rather than a strawman?
3. Does Workbench clearly do something more than "mention the blockers"?
4. Does the negative control catch the polished-summary failure?
5. Are the non-claims strong enough?
6. Are there fixable issues before closing master row `0.859AO`?

Required response format:

```text
VERDICT: ACCEPT_WITH_LIMITS | REPAIR_REQUIRED | REJECT

Summary:
<2-5 sentences>

Strengths:
- ...

Fixable issues before close:
- ... or NONE

Boundary risks:
- ... or NONE

Recommended next frontier:
<one bounded next action>
```
