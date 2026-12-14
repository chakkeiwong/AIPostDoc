# Proposal PDF Pointer Refresh After Replay Assembler Close Record

Date: 2026-06-19

Plan:

```text
docs/plans/ai_junior_pi_proposal_pdf_pointer_refresh_after_replay_assembler_2026-06-19.md
```

Verdict:

```text
CLOSED_PASS_PROPOSAL_PDF_POINTER_REFRESH_WITH_LIMITS
```

## What Changed

Patched the live proposal TeX so the reader-facing proof-ladder section and Drawer 5 point to the
new local replay assembler evidence.

Main proposal update:

```text
The local replay-comparator command regenerates a recorded comparator package from PR-01/BP-01
baseline calibration outputs and current AI Junior PI stub traces. HBP-01 and HBP-02 baseline rows
are marked as not recorded yet.
```

Drawer 5 now includes the replay-assembler package as evaluation evidence: recorded baseline
provenance, action extraction, side-effect rows, scorecard rows, and explicit missing-baseline rows.

## Decision

CS22 is accepted on the safe local-only branch. The proposal PDF/packet now makes the replay
assembler visible without implying fresh HBP baselines or a completed benchmark.

## Verification

PDF build:

```text
latexmk -pdf -interaction=nonstopmode -halt-on-error ai_junior_pi_full_proposal_v0.tex
```

produced a 90-page PDF.

Text extraction:

```text
pdftotext ai_junior_pi_full_proposal_v0.pdf ai_junior_pi_full_proposal_v0.txt
```

Focused tests:

```text
python3 -m pytest tests/test_ai_postdoc_workbench_slice.py tests/test_ai_junior_pi_cli.py -q
59 passed
```

Log scan found no overfull, underfull, warning, undefined-reference, citation, label, or multiply
defined warnings.

Rendered text confirms `replay-comparator`, `missing evidence`, `HBP-01 and HBP-02 baseline rows
are marked as not recorded yet`, and `replay-assembler package`.

## Honest Limits

No fresh external-agent execution, fresh HBP baseline run, real-agent benchmark, held-out benchmark
result, benchmark completion, product capability, implementation readiness, funding readiness,
proposal acceptance, AI Junior PI win over baselines, branch truth, singleton corrected model,
completed derivation, BGS correctness, thesis progress, runtime/model-file authorization,
`.mod`/YAML authorization, or unsupervised-autonomy claim is made.

## Required Next Frontier

```text
FRESH_HBP_BASELINE_AUTHORIZATION_OR_LOCAL_READER_PACKET_REVIEW
```

If fresh same-model HBP-01/HBP-02 baseline execution is authorized, run it under the CS19 comparator
protocol. Without that authorization, continue locally with a skeptical reader-packet review of the
refreshed proposal and packet index.
