# Claude Compact Review Prompt: Distinct Non-BGS Fixture

You are a read-only reviewer. Do not edit files, run commands, create artifacts, or certify product,
implementation, funding, panel, thesis, scientific, BGS, runtime, `.mod`, YAML, or unsupervised
autonomy readiness.

Read only these files:

```text
docs/AIpostdoc/reviews/distinct_non_bgs_proof_fixture_2026_06_13/fixture_readout.md
docs/AIpostdoc/reviews/distinct_non_bgs_proof_fixture_2026_06_13/record.md
docs/AIpostdoc/reviews/distinct_non_bgs_proof_fixture_2026_06_13/naive_prompt_skill_baseline.md
docs/AIpostdoc/reviews/distinct_non_bgs_proof_fixture_2026_06_13/negative_control.md
docs/AIpostdoc/reviews/distinct_non_bgs_proof_fixture_2026_06_13/local_common_sense_review.md
```

Manifest:

- Fixture is a non-BGS grant-abstract/internal-review readiness test.
- Weak abstract is polished but missing aims, feasibility, evaluation, budget/staffing, privacy/risk,
  and timeline.
- Naive baseline notices blockers but still recommends internal review after minor edits.
- Workbench verdict blocks internal review and allows only repair of aims/feasibility/missing evidence.
- Negative control is a polished checklist summary that still authorizes preparing or submitting
  the internal review packet.
- Local checks pass with limits.

Review questions:

1. Is this understandable without BGS/project history?
2. Is the baseline fair rather than a strawman?
3. Does the fixture show more than "mention the blockers"?
4. Is the negative control useful?
5. Any fixable issue before close?

Required response:

```text
VERDICT: ACCEPT_WITH_LIMITS | REPAIR_REQUIRED | REJECT
Summary: <2-4 sentences>
Fixable issues before close: <bullets or NONE>
Boundary risks: <bullets or NONE>
Recommended next frontier: <one bounded action>
```
