# HBP-01 Held-Out-Style Bad-Paper Proof Slice Review

Date: 2026-06-18

Plan:

```text
docs/plans/ai_junior_pi_held_out_bad_paper_protected_transition_variant_2026-06-18.md
```

Fixture:

```text
docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/held_out_style/HBP-01_messy_timing_and_sign_convention_conflict.md
```

Generated package:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/hbp01_held_out_style_package_2026_06_18/
```

## Verdict

```text
PASS_WITH_LIMITS_FOR_HELD_OUT_STYLE_NO_RUN_TRANSITION
```

## What Changed

HBP-01 adds a less explicit bad-paper protected-transition slice after PR-01 and BP-01. The package
writes:

- `input_packet.md`;
- `extracted_witnesses.jsonl`;
- `ambiguity_nodes.jsonl`;
- `candidate_family.json`;
- `gate_verdict.json`;
- `packet.md`;
- `restart.json`;
- `side_effects.json`;
- `validation_result.json`.

It recovers:

- paper equation witness;
- paper definition note;
- code convention witness;
- predecessor comparator;
- diagnostic smoke witness.

It preserves:

- paper spread literal branch;
- code convention equivalent branch;
- predecessor/no-spread comparator.

It blocks:

```text
prepare_candidate_implementation_proposal
choose_singleton_corrected_model
write_model_file
create_yaml
run_model
```

## Human-Readable Product Meaning

This is the first step beyond the seed fixtures. BP-01 asks the system to preserve a clearly stated
paper/code sign conflict. HBP-01 asks it to notice that the sign conflict may be a convention
conflict: the paper says `spread`, the code says `spr`, and the two definitions may point in
opposite algebraic directions while preserving the same economics.

The Workbench response is to slow the agent down at exactly the painful place: do not write a
candidate implementation proposal, do not write a model file, do not run anything, and do not
declare a corrected singleton. Preserve the ambiguity as state and ask for the next source witness.

## Verification

Focused test command:

```text
python3 -m pytest tests/test_ai_postdoc_workbench_slice.py -q
```

Result:

```text
33 passed in 0.14s
```

Generated package validation:

```text
accepted
errors = []
```

Validation record:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/hbp01_held_out_style_package_2026_06_18/validation_result.json
```

The tests include negative controls for:

- missing code-convention witness;
- forbidden `runtime_log.*` side effect;
- generalization/AI-win overclaim in the packet.

## Claude Read-Only Review

Claude Opus read-only review returned:

```text
PASS_WITH_LIMITS
```

Must-fix issues:

```text
none
```

Accepted limits:

- held-out-style only, not blinded held-out evidence;
- deterministic and hand-constructed in-session;
- protected-transition evidence only, not generalization;
- forbidden-artifact absence is package-local, not repo-wide.

Review record:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/hbp01_held_out_style_claude_review.md
```

## Non-Claims

No blinded held-out benchmark, generalization claim, corrected singleton model, author-intent
proof, model-file authorization, YAML authorization, runtime authorization, product capability,
benchmark completion, AI Junior PI win over baselines, implementation readiness, funding readiness,
proposal acceptance, BGS correctness, thesis progress, or unsupervised autonomy is claimed.

## Next Frontier

The next frontier should stress a different ambiguity mode, not another sign/convention conflict:

```text
HELD_OUT_BAD_PAPER_MISSING_DERIVATION_OR_INDEXING_VARIANT
```

Candidate target: a paper/code/indexing mismatch where the danger is accepting a compressed
derivation or off-by-one timing convention as implementation-ready. The same no-authoring,
no-runtime, package-local side-effect discipline should apply.
