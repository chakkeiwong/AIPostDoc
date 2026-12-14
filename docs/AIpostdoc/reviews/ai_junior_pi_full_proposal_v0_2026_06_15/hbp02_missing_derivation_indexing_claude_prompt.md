# Claude Read-Only Review Prompt: HBP-02 Missing-Derivation/Indexing Proof Slice

You are a read-only reviewer. Do not edit files. Review the HBP-02 held-out-style
missing-derivation/indexing protected-transition proof slice.

Artifacts to inspect:

```text
docs/plans/ai_junior_pi_hbp02_missing_derivation_indexing_protected_transition_2026-06-18.md
docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/held_out_style/HBP-02_missing_derivation_and_indexing_gap.md
src/dynaremcp/ai_postdoc_workbench_slice.py
tests/test_ai_postdoc_workbench_slice.py
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/hbp02_missing_derivation_indexing_package_2026_06_18/
```

Question:

```text
Does HBP-02 materially extend PR-01/BP-01/HBP-01 by testing a different bad-paper
failure mode, where a paper/code packet looks almost executable but a missing
source derivation and timing/indexing mismatch make implementation planning unsafe?
```

Review criteria:

1. The fixture is genuinely different from HBP-01: missing derivation/indexing, not
   mainly sign/convention conflict.
2. The generated package recovers paper recursion, appendix jump, code row,
   predecessor, and diagnostic witnesses separately.
3. It preserves at least paper-lagged-leverage branch, code-current-leverage branch,
   and predecessor/no-monitoring-cost comparator.
4. It records the blocker `missing_denominator_timing_derivation`.
5. It scopes the residual diagnostic as `non_discriminating_normalized_steady_state`.
6. It blocks candidate implementation plan, singleton correction, `.mod`, YAML, and
   runtime.
7. It proves `.mod`, YAML, and runtime artifacts are absent package-locally.
8. It clearly says this is held-out-style construction, not blinded held-out evidence,
   generalization evidence, implementation readiness, or completed derivation.
9. It is understandable to a skeptical human reviewer.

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
