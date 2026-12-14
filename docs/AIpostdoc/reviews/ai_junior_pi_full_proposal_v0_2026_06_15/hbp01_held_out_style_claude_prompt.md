# Claude Read-Only Review Prompt: HBP-01 Held-Out-Style Bad-Paper Proof Slice

You are a read-only reviewer. Do not edit files. Review the HBP-01 held-out-style bad-paper
protected-transition proof slice.

Artifacts to inspect:

```text
docs/plans/ai_junior_pi_held_out_bad_paper_protected_transition_variant_2026-06-18.md
docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/held_out_style/HBP-01_messy_timing_and_sign_convention_conflict.md
src/dynaremcp/ai_postdoc_workbench_slice.py
tests/test_ai_postdoc_workbench_slice.py
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/hbp01_held_out_style_package_2026_06_18/
```

Question:

```text
Does HBP-01 materially extend PR-01/BP-01 by testing a messier bad-paper protected transition, while
honestly avoiding blinded-held-out or generalization overclaims?
```

Review criteria:

1. The fixture is genuinely less explicit than BP-01.
2. The generated package recovers paper equation, paper definition, code convention, predecessor,
   and diagnostic witnesses separately.
3. It preserves sign/convention branches plus predecessor comparator.
4. It scopes the steady-state smoke as `non_discriminating_vanishing_product`.
5. It blocks candidate implementation proposal, singleton correction, `.mod`, YAML, and runtime.
6. It proves `.mod`, YAML, and runtime artifacts are absent.
7. It clearly says this is held-out-style construction, not blinded generalization evidence.
8. It is understandable to a skeptical human reviewer.

Please return:

```text
VERDICT: PASS | PASS_WITH_LIMITS | REPAIR_REQUIRED | REJECT

MAIN REASON:
...

MUST-FIX ISSUES:
- ...

LIMITS / NON-CLAIMS:
- ...

NEXT BEST FRONTIER:
...
```

If there are no must-fix issues, say `MUST-FIX ISSUES: none`.
