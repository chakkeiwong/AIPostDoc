# Proposal PDF Pointer Refresh After Replay Assembler Review

Date: 2026-06-19

Plan:

```text
docs/plans/ai_junior_pi_proposal_pdf_pointer_refresh_after_replay_assembler_2026-06-19.md
```

Verdict:

```text
PASS_PROPOSAL_PDF_POINTER_REFRESH_WITH_LIMITS
```

## Reviewed Artifacts

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.tex
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.pdf
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.txt
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/ai_junior_pi_proposal_submission_packet_index_2026_06_18.md
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/comparator_replay_assembler_package_2026_06_19/
```

## Finding

The refreshed proposal now tells the reader that the comparison evidence has a small local replay
surface. In the proof-ladder section, the PDF says that the local `replay-comparator` command
regenerates a recorded comparator package from PR-01/BP-01 baseline calibration outputs and current
AI Junior PI stub traces. It also says the important line is a missing evidence line: HBP-01 and
HBP-02 baseline rows remain `not recorded yet`.

Drawer 5 now points to the replay-assembler package as evaluation evidence: recorded baseline
provenance, action extraction, side-effect rows, scorecard rows, and explicit missing-baseline rows
before fresh model calls are authorized.

This is a reader-facing credibility improvement. It makes the proposal less vaporware by pointing
to a reproducible local evidence surface, while keeping the boundary honest.

## Verification

PDF build:

```text
latexmk -pdf -interaction=nonstopmode -halt-on-error ai_junior_pi_full_proposal_v0.tex
```

returned successfully and produced:

```text
ai_junior_pi_full_proposal_v0.pdf
90 pages
```

Text refresh:

```text
pdftotext ai_junior_pi_full_proposal_v0.pdf ai_junior_pi_full_proposal_v0.txt
```

Log scan found no matches for:

```text
Overfull
Underfull
Warning
undefined
Citation
Label
multiply
```

Focused tests:

```text
python3 -m pytest tests/test_ai_postdoc_workbench_slice.py tests/test_ai_junior_pi_cli.py -q
59 passed
```

Rendered text confirms:

```text
replay-comparator
missing evidence
HBP-01 and HBP-02 baseline rows are marked as not recorded yet
replay-assembler package
```

The text scan found `product capability` and `production system` only in explicit limit/non-claim
contexts.

## Limits

No fresh external-agent execution, fresh HBP baseline run, real-agent benchmark, held-out benchmark
result, benchmark completion, product capability, implementation readiness, funding readiness,
proposal acceptance, AI Junior PI win over baselines, branch truth, singleton corrected model,
completed derivation, BGS correctness, thesis progress, runtime/model-file authorization,
`.mod`/YAML authorization, or unsupervised-autonomy claim is made.

## Required Next Frontier

```text
FRESH_HBP_BASELINE_AUTHORIZATION_OR_LOCAL_READER_PACKET_REVIEW
```

Fresh HBP-01/HBP-02 baselines remain a human authorization boundary because they require external
model calls. Without that authorization, the safe local next step is a skeptical reader-packet
review: can a reviewer now find the replay evidence, understand what is proven, and see clearly
what remains missing?
