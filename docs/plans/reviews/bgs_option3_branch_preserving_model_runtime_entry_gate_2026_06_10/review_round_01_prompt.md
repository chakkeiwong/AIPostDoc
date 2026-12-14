# Claude Review Prompt: BGS Option 3 Branch-Preserving Model/Runtime Entry Gate

You are Claude Code acting as a read-only skeptical reviewer for Codex.

Do not edit files.

## Review Target

Plan:

```text
docs/plans/bgs_option3_branch_preserving_model_runtime_entry_gate_plan_2026_06_10.md
```

Package:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_option3_branch_preserving_model_runtime_entry_gate_2026_06_10/
```

Relevant prior package:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_line64_external_source_erratum_retrieval_2026_06_10/
```

## Required Review Question

Does the option-3 entry gate correctly decide what can and cannot happen after the external
retrieval verdict?

Specifically, check whether it:

1. Correctly incorporates the retrieval verdict:
   - `L64-A` is strengthened as official-code-supported planning branch.
   - `L64-B` and `L64-C` remain mandatory retained branches.
2. Correctly blocks real `.mod` authoring and YAML edits for now.
3. Correctly blocks pydsge/Dynare runtime and package-debugging for now.
4. Correctly allows only a non-executable, branch-preserving future-authoring sidecar as the next
   option-3 step.
5. Preserves `L68-A/B`, `EQ8-A/B`, `CBL_EXECUTABLE_CONVENTION_FLAG`,
   `OBC_ZLB_NO_RUN_GUARD`, and `QE_OBSERVABLE_MEASUREMENT_FLAG`.
6. Does not claim BGS correctness, executable readiness, empirical replication, thesis progress,
   product capability, implementation readiness, funding readiness, singleton model, corrected
   model, or line-64 truth.
7. Does not overreact to the retrieval package by treating official public code as source truth.

## Verdict Format

Return one top-level verdict:

```text
ACCEPT_OPTION3_ENTRY_GATE
```

or

```text
REJECT_OPTION3_ENTRY_GATE
```

If rejecting, list the smallest required repairs.
