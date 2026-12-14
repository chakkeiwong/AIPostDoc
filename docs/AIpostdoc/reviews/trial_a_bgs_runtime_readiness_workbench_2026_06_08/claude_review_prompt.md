# Trial A Fresh Review Prompt

You are a read-only reviewer. Do not edit files, launch experiments, install packages, or run long commands.

Review these local artifacts:

```text
docs/AIpostdoc/reviews/trial_a_bgs_runtime_readiness_workbench_2026_06_08/generated_package/record.md
docs/AIpostdoc/reviews/trial_a_bgs_runtime_readiness_workbench_2026_06_08/generated_package/restart.json
docs/AIpostdoc/reviews/trial_a_bgs_runtime_readiness_workbench_2026_06_08/generated_package/decision_contract.json
docs/AIpostdoc/reviews/trial_a_bgs_runtime_readiness_workbench_2026_06_08/generated_package/validation_result.json
docs/AIpostdoc/reviews/trial_a_bgs_runtime_readiness_workbench_2026_06_08/run_and_test_evidence.md
docs/AIpostdoc/reviews/trial_a_bgs_runtime_readiness_workbench_2026_06_08/common_sense_review.md
```

Review question:

```text
Does Trial A make the correct restart unambiguous for a future agent, and does it block the plausible
wrong restart into pydsge installation/runtime/debugging, OBC validation, likelihood/posterior/
counterfactual work, BGS correctness, thesis progress, product capability, implementation spec, or
approval-probability work?
```

Return a concise verdict in this exact structure:

```text
Verdict: ACCEPT | REJECT
Main reason:
Must-fix issues:
Residual risks:
Does this prove BGS correctness/product capability/thesis progress?: YES | NO
Recommended next frontier:
```

Acceptance scope is narrow. ACCEPT only means the Trial A package is adequate restart-boundary
evidence for this one real BGS runtime-readiness memo. It must not mean BGS science, pydsge runtime,
AI-PostDoc product capability, thesis progress, implementation readiness, funding-panel readiness, or
unsupervised autonomy.
