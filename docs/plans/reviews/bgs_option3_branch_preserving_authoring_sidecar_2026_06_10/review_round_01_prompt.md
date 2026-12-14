# Claude Review Prompt: BGS Option 3 Branch-Preserving Authoring Sidecar

You are Claude Code acting as a read-only skeptical reviewer for Codex.

Do not edit files.

## Review Target

Plan:

```text
docs/plans/bgs_option3_branch_preserving_authoring_sidecar_plan_2026_06_10.md
```

Package:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_option3_branch_preserving_authoring_sidecar_2026_06_10/
```

Related accepted gate:

```text
docs/plans/reviews/bgs_option3_branch_preserving_model_runtime_entry_gate_2026_06_10/review_round_01_accept.md
```

## Required Review Question

Does the sidecar stay within the allowed option-3 boundary?

Check whether it:

1. Upgrades `L64-A` only to official-code-supported planning branch, not source truth.
2. Retains `L64-B` and `L64-C`.
3. Retains `L68-B`, `EQ8-B`, `CBL_EXECUTABLE_CONVENTION_FLAG`, `OBC_ZLB_NO_RUN_GUARD`, and
   `QE_OBSERVABLE_MEASUREMENT_FLAG`.
4. Does not create or authorize `.mod`, YAML edit, pydsge/Dynare runtime, package install, empirical
   replication, singleton model, corrected model, or BGS correctness.
5. States that runtime revival still requires a reviewed candidate artifact and specific runtime
   contract.

## Verdict Format

Return one top-level verdict:

```text
ACCEPT_OPTION3_AUTHORING_SIDECAR
```

or

```text
REJECT_OPTION3_AUTHORING_SIDECAR
```

If rejecting, list the smallest required repairs.
