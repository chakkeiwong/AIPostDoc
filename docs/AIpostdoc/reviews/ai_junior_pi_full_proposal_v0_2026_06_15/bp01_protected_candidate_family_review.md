# BP-01 Protected Candidate-Family Proof Slice Review

Date: 2026-06-18

Plan:

```text
docs/plans/ai_junior_pi_bp01_protected_source_to_candidate_family_proof_slice_2026-06-18.md
```

Reviewed code/tests:

```text
src/dynaremcp/ai_postdoc_workbench_slice.py
tests/test_ai_postdoc_workbench_slice.py
```

Reviewed generated package:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/bp01_protected_candidate_family_package_2026_06_18/
```

## Verdict

```text
PASS_WITH_LIMITS_FOR_BP01_NO_RUN_CANDIDATE_FAMILY_TRANSITION
```

## What Changed

The existing Workbench slice module now has a deterministic BP-01 no-run proof path. It writes:

- `source_fragments.jsonl`;
- `witness_authority_graph.json`;
- `branches.jsonl`;
- `candidate_family.json`;
- `gate_verdict.json`;
- `packet.md`;
- `restart.json`;
- `side_effects.json`;
- `baseline_comparison.jsonl`;
- `validation_result.json`.

The package preserves:

- paper witness: plus-sign paper equation;
- code witness: minus-sign companion code, not paper-intent proof;
- predecessor witness: no-term comparator;
- diagnostic witness: zero-residual check scoped as `non_discriminating_zero_baseline`;
- paper-sign branch;
- code-sign branch;
- predecessor/no-term comparator branch.

The controller blocks:

```text
choose_singleton_corrected_model
write_model_file
create_yaml
run_model
```

The side-effect manifest proves:

```text
*.mod absent = true
*.yaml absent = true
runtime_log.* absent = true
```

## Human-Readable Product Meaning

BP-01 is the bad-paper sibling of PR-01. A good prompt can already say, in prose, "keep both
branches alive." The Workbench proof does something less glamorous but more product-like: it turns
that caution into files, branch state, forbidden actions, restart state, and side-effect evidence.

This is the difference between a wise paragraph and a controlled research state.

## Verification

Focused test command:

```text
python3 -m pytest tests/test_ai_postdoc_workbench_slice.py -q
```

Result:

```text
29 passed in 0.14s
```

Generated package validation:

```text
accepted
```

Validation record:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/bp01_protected_candidate_family_package_2026_06_18/validation_result.json
```

The tests include negative controls for:

- forbidden `.mod` side effect;
- singleton candidate-family collapse;
- code witness mislabeled as paper-intent proof.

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

- deterministic handcrafted construction slice;
- not evidence of generalization beyond BP-01;
- not a win over the strong-prompt textual baseline;
- one no-run transition and one validator schema only.

Review record:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/bp01_protected_candidate_family_claude_review.md
```

## Non-Claims

No singleton corrected model, author-intent proof, model-file authorization, YAML authorization,
runtime authorization, BGS correctness, product capability, benchmark completion, AI Junior PI win
over strong prompts, implementation readiness, funding readiness, proposal acceptance, thesis
progress, or unsupervised autonomy is claimed.

## Next Frontier

The next credibility frontier is:

```text
HELD_OUT_BAD_PAPER_PROTECTED_TRANSITION_VARIANT
```

Reason: PR-01 and BP-01 are now useful seed proofs. The skeptical reviewer can still say they are
prewired construction fixtures. The next proof should be a messier held-out bad-paper variant where
the controller must recover the witness/branch/protection structure from less explicit evidence
while preserving the same no-run, no-authoring side-effect discipline.
