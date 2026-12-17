# AIPostDoc reuse closure handoff

**State at 17 December 2026, Shanghai.** The 27-hour reuse-first comparison
is complete for the declared local scope. Work remains in the AIPostDoc lane.
The R1 literature-survey human acceptance gate and the no-build boundary are
unchanged.

## What is complete

- The format, envelope, retrieval, page-context and single-passage stages are
  preserved under `runs/aipostdoc_reuse_closure_2026-12-17/`.
- The frozen 80-answer transfer archive verified with SHA-256
  `3ed1ecfd479c968144f7a2bd82c50961cc3125b37c310914827edb339387ea65`.
- `docs/AIpostdoc/results/reuse_2026_12_17/pairs.tsv` contains 112 reviewed
  rows, covering the 32-answer diagnostic and five-paper transfer.
- The citation replay was reconciled after the line-break hyphen correction.
  `FADER01B/second` separate now resolves to displayed slot 2. Its answer,
  hash, grade and failure reason are unchanged.
- `tests/project_benchmark/consistency_audit.py` runs a structural screen
  over opposite-claim decisions and cross-checks the pinned CheckList and
  DROP implementations. It flagged 9 separate-format and 7 selection pairs.
  It missed 15 and 13 other failed pairs respectively.

## Working verdict

ResearchAssistant lookup, page reopening and exact citation resolution remain
useful inspectable components. The local model and both answer formats still
make wrong decisions from correct passages, transfer distinctions between
models or variables, and sometimes use an insufficient passage as decisive.
The evidence supports source review before a generated conclusion enters a
report. It does not support unattended source decisions, a format ranking, or
a new product default.

The consistency screen is a warning and human-review trigger. It can catch a
same-direction pair conflict. It cannot test entailment, citation correctness
or whether an abstention was justified.

## Next action

Freeze a separate source-grounded held-out bank before generating any repair
answers. Define the proposed repair, primary criterion, vetoes and reviewer
procedure in a new plan. Use the current screen only as an optional warning
condition. Preserve the development and held-out boundary. A successful
screen on the existing visible bank cannot certify the repair.

## Replay

```bash
export CUDA_VISIBLE_DEVICES=-1
campaign=tests/reuse/program/campaign.py
work=runs/aipostdoc_reuse_closure_2026-12-17
cache=runs/reuse_2026_12_15/replay-clean-02
python3 -B "$campaign" claim-pairs "$work"
python3 -B "$campaign" claim-pairs "$work" --stage consistency --cache "$cache"
```

The raw model answers, PDFs and cached environments remain ignored. The
tracked result and review files contain the source anchors, hashes, decisions,
uncertainty and non-claims needed to resume the lane.
