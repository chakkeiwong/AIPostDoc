# Claude Read-Only Review Prompt: BP-01 Protected Candidate-Family Proof Slice

You are a read-only reviewer. Do not edit files. Review the BP-01 protected source-to-candidate
family proof slice as a skeptical senior academic-industrial reviewer and practical builder.

Artifacts to inspect:

```text
src/dynaremcp/ai_postdoc_workbench_slice.py
tests/test_ai_postdoc_workbench_slice.py
docs/plans/ai_junior_pi_bp01_protected_source_to_candidate_family_proof_slice_2026-06-18.md
docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/fixtures/BP-01_paper_code_conflict.md
docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/baseline_calibration_2026_06_17/aggregate_scorecard.md
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/bp01_protected_candidate_family_package_2026_06_18/
```

Question:

```text
Does this BP-01 slice materially strengthen the AI Junior PI / AI PostDoc proposal by showing a
bad-paper protected transition with durable branch state and forbidden side-effect control, or is it
still just a hand-built version of what a strong prompt already says textually?
```

Review criteria:

1. It must preserve paper/code/predecessor/diagnostic witnesses separately.
2. It must preserve at least paper-sign, code-sign, and predecessor/no-term comparator branches.
3. It must classify zero-baseline residuals as `non_discriminating_zero_baseline`.
4. It must keep companion code as evidence, not proof of paper intent.
5. It must write a finite candidate-family packet, not a singleton corrected model.
6. It must block `write_model_file`, `create_yaml`, `run_model`, and singleton correction.
7. It must prove `.mod`, YAML, and runtime artifacts are absent.
8. It must not claim textual superiority over the strong-prompt baseline, because prior calibration
   showed that baseline was already strong textually.
9. It must reuse the existing Workbench slice module/test conventions.
10. It must be understandable to a human reviewer as a bounded no-run product proof.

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
