# Review Prompt: BGS No-Run Candidate-Authoring Protocol R2 Repair

You are Claude acting as a read-only reviewer for Codex. Do not edit files. Return a concise
verdict and actionable defects only.

## Files To Review

```text
docs/plans/reviews/bgs_no_run_candidate_authoring_protocol_2026_06_10/review_round_01_reject.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_no_run_candidate_authoring_protocol_close_record_2026_06_10.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_no_run_candidate_authoring_protocol_2026_06_10.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_candidate_variant_matrix_2026_06_10.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_branch_quarantine_rules_2026_06_10.md
```

## R2 Review Question

Does the close-record repair resolve the R1 defect by stating explicitly that Claude acceptance is
no-run planning acceptance only, not mathematical certification, corrected-model certification,
source-favored-branch certification, runtime readiness, executable-model authorization, or
permission to write `.mod`/YAML artifacts?

## Required Checks

1. Does the close record now state the planning-only review scope directly near the execution
   status?
2. Does the decision table or verification log name that accepted review scope directly?
3. Does the package still avoid authorizing `.mod`, YAML edits, pydsge/Dynare runtime, empirical
   validation, thesis/PDF progress claims, and singleton/corrected BGS model claims?

## Verdict Format

Return exactly one of:

```text
ACCEPT
REJECT
```

Then:

```text
Main defects:
- ...

Required fixes:
- ...

Residual risks:
- ...
```

Do not request runtime tests or model authoring for this review.
