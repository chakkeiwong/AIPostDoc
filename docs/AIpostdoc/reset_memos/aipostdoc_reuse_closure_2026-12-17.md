# AIPostDoc reuse closure handoff

**Follow-up.** The [automated review handoff](aipostdoc_review_protocols_2026-12-17.md)
supersedes the proposed recurring reviewer study below. The original archive
and its corrected comparison remain the reference for replay.

**State at 17 December 2026, Shanghai.** The 27-hour reuse-first comparison
is complete for the declared local scope. Work remains in the AIPostDoc lane.
The R1 literature-survey human acceptance gate and the no-build boundary are
unchanged.

The [master](../../plans/aipostdoc_reuse_master_2026-12-15.md) and
[corrected result](../results/aipostdoc_reuse_closure_2026-12-17_result.md)
cover the complete repeat of 14 tool comparisons, 24 retrieval questions,
the format test, single-passage follow-up and 112 reviewed replies.

## Correction to e8faaf95

- The [review table](../results/reuse_2026_12_17/pairs.tsv) corrects
  11 grades without changing any answers. The reversed Gutierrez control
  includes Equation (4) in slot 2. The reader fragment omits the antecedent.
  The four McFadden reader explanations miss or misapply the mixing condition.
  The single-passage test used the short direct control.
- Of 80 replies with decisive evidence, all located the intended passage
  and 15 reached the wrong decision. Kalman passage selection completed
  the six controls, subject to a borderline application check. Neither
  format completed a reader pair for any paper.
- The [screen](../../../tests/project_benchmark/consistency_audit.py)
  flagged 9 of 21 binary pairs with separate fields and 7 of 20 with
  selection. It set aside 15 nonbinary pairs. Thirty unflagged pairs
  fell short, including two with a failing reply.
- The earlier verifier overwrote the preliminary 64-row diagnostic.
  Keep the surviving `consistency-01.json` as historical data only.
  The [replay record](../results/reuse_2026_12_17/README.md) identifies
  the new calculation. All original model predictions are intact.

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

## Original reviewer proposal, superseded

For the next proposed test, freeze new papers and a reviewer rubric before
generating answers. Compare review with and without a conflict warning
on the same answers. Count missed wrong decisions and incorrect challenges
to justified abstentions. Record review time separately. Keep these seven
papers for development. Any confirmatory run requires a separate decision.
The independent whole-report reader verdict and PI decision on R1 remain
outstanding.

## Replay

```bash
export CUDA_VISIBLE_DEVICES=-1
campaign=tests/reuse/program/campaign.py
work=runs/aipostdoc_reuse_closure_2026-12-17
python3 -B "$campaign" claim-pairs
python3 -B "$campaign" claim-pairs "$work"
```

The raw model answers, PDFs and cached environments remain ignored. The
tracked result and review files contain the source anchors, hashes, decisions,
uncertainty and non-claims needed to resume the lane.
