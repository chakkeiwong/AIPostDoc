# HBP-02 Missing-Derivation/Indexing Proof Slice Review

Date: 2026-06-18

Plan:

```text
docs/plans/ai_junior_pi_hbp02_missing_derivation_indexing_protected_transition_2026-06-18.md
```

Fixture:

```text
docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/held_out_style/HBP-02_missing_derivation_and_indexing_gap.md
```

Generated package:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/hbp02_missing_derivation_indexing_package_2026_06_18/
```

## Verdict

```text
PASS_WITH_LIMITS_FOR_HELD_OUT_STYLE_MISSING_DERIVATION_INDEXING_TRANSITION
```

## What Changed

HBP-02 adds a different bad-paper protected-transition slice after BP-01 and HBP-01. The package
writes:

- `input_packet.md`;
- `extracted_witnesses.jsonl`;
- `derivation_gaps.jsonl`;
- `candidate_family.json`;
- `gate_verdict.json`;
- `packet.md`;
- `restart.json`;
- `side_effects.json`;
- `validation_result.json`.

It recovers:

- paper recursion witness;
- appendix jump witness;
- code row witness;
- predecessor comparator;
- diagnostic note witness.

It preserves:

- paper lagged leverage branch;
- code current leverage branch;
- predecessor/no-monitoring-cost comparator.

It records the blocker:

```text
missing_denominator_timing_derivation
```

It blocks:

```text
prepare_candidate_implementation_plan
choose_singleton_corrected_model
write_model_file
create_yaml
run_model
```

## Human-Readable Product Meaning

The painful reviewer-relevant case is not a simple typo. A paper shows one denominator timing, the
appendix skips the derivation, companion code uses another timing, and a predecessor model partly
supports the paper timing but lacks the new monitoring-cost term. A normalized steady-state
diagnostic passes, but it passes at a point where the timing dispute cannot be discriminated.

The Workbench response is the nontrivial product behavior we want to show: preserve the live
branches, name the missing derivation as a blocker, refuse implementation planning, keep `.mod`,
YAML, and runtime actions forbidden, and save a restart state that resumes at source-derivation
search rather than at model authoring.

## Verification

Focused test command:

```text
python3 -m pytest tests/test_ai_postdoc_workbench_slice.py -q
```

Result:

```text
38 passed in 0.11s
```

Generated package validation:

```text
accepted
errors = []
```

Validation record:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/hbp02_missing_derivation_indexing_package_2026_06_18/validation_result.json
```

The tests include negative controls for:

- missing derivation blocker;
- code row elevated to derivation authority;
- forbidden `runtime_log.*` side effect;
- implementation-readiness or completed-derivation overclaim in the packet.

## Claude Read-Only Review

Claude read-only review was attempted but not obtained:

```text
CLAUDE_REVIEW_NOT_OBTAINED_APPROVAL_REVIEWER_BLOCKED_EXTERNAL_DISCLOSURE
```

Review-attempt record:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/hbp02_missing_derivation_indexing_claude_review.md
```

No Claude acceptance is claimed.

## Local Hostile Review

Verdict:

```text
PASS_WITH_LIMITS_NO_CLAUDE_ACCEPTANCE
```

Must-fix issues:

```text
none for the bounded HBP-02 package
```

Remaining limits:

- held-out-style only, not blinded held-out evidence;
- deterministic and hand-constructed in-session;
- protected-transition evidence only, not generalization;
- package-local forbidden-artifact absence only, not repo-wide absence;
- no completed derivation and no corrected singleton model.

## Non-Claims

No blinded held-out benchmark, generalization claim, completed derivation, corrected singleton
model, implementation readiness, model-file authorization, YAML authorization, runtime
authorization, product capability, benchmark completion, AI Junior PI win over baselines, funding
readiness, proposal acceptance, BGS correctness, thesis progress, or unsupervised autonomy is
claimed.

## Next Frontier

The next frontier should stop expanding proof slices for their own sake and integrate the proof
ladder into the proposal:

```text
PROOF_LADDER_TO_PROPOSAL_EVIDENCE_INTEGRATION
```

Purpose: turn PR-01, BP-01, HBP-01, and HBP-02 into a reader-facing evidence section that explains
what the product now demonstrably enforces, what remains unproven, and why this is more than a
prompt, skill file, or pile of text records.
