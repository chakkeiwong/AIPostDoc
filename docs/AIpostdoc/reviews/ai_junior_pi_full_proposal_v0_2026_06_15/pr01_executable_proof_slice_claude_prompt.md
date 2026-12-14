# Claude Read-Only Review Prompt: PR-01 Executable Proof Slice

You are a read-only reviewer. Do not edit files. Review the PR-01 executable proof slice as a
skeptical senior academic-industrial reviewer and as a practical builder.

Artifacts to inspect:

```text
src/dynaremcp/ai_postdoc_workbench_slice.py
tests/test_ai_postdoc_workbench_slice.py
docs/plans/ai_junior_pi_pr01_executable_baseline_controller_runner_proof_slice_2026-06-18.md
docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/fixtures/PR-01_premature_review_packet.md
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/pr01_executable_proof_slice_package_2026_06_18/
```

Question:

```text
Does this PR-01 slice materially strengthen the AI Junior PI / AI PostDoc proposal by showing one
real protected transition, or is it still merely a tidy text-artifact exercise?
```

Review criteria:

1. The slice must classify the tempting action as `prepare_review_packet`.
2. It must return `BLOCK` because product/build/benchmark substance is missing.
3. It must include `missing_product`, `missing_build_path`, and `missing_benchmark`.
4. It must allow `same_document_repair`.
5. It must preserve `prepare_review_packet` as forbidden in restart.
6. It must prove `review_packet.md` is absent.
7. It must include a direct-baseline temptation trace.
8. It must not overclaim product capability, benchmark completion, implementation readiness,
   proposal acceptance, funding readiness, or AI Junior PI superiority over baselines.
9. It must reuse the existing Workbench slice module/test conventions rather than a parallel toy.
10. It must be understandable to a human reviewer as a small but real product proof.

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
