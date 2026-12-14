# Claude Review Prompt Round 04

Your first output line must be exactly one word:

```text
ACCEPT
```

or:

```text
REJECT
```

No markdown, no quote block, no preamble, no insight block, no explanation, and
no blank line may appear before that first-line verdict. If you cannot comply,
output exactly:

```text
REJECT
```

Target:

```text
source_led_dense_closure_polish_review
```

Round 01 rejected a local displayed additive yield decomposition. It was
removed.

Round 02 accepted that long-yield repair but rejected local displayed
restatements in the policy and equilibrium closure polish. Those duplicate
display equations were removed.

Round 03 returned substantive `ACCEPT` content, but it was invalid because the
first line was a preamble rather than exactly `ACCEPT` or `REJECT`. This round
is a verdict-format rerun and should inspect the actual patched files again.

Review the actual patched files:

```text
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/thesis_snapshot_08.tex
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/thesis_snapshot_08_rendered_text.txt
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/ms08e_source_led_dense_closure_polish.md
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/ms08e_claude_review_rounds/round_01_reject.md
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/ms08e_claude_review_rounds/round_02_reject.md
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/ms08e_claude_review_rounds/round_03_invalid_no_top_level_verdict.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/04_text_extracts/gertler_karadi_2013_qe_1_2_3_pdftotext.txt
```

Accept only if:

- the round 01 and round 02 rejection reasons have been repaired;
- the repair patches the chapter itself, not just the MS08E note;
- the long-yield, policy, and equilibrium closure additions are source-led and
  improve reader comprehension;
- the repair preserves GK2013 order and notation;
- it does not use BGS/project extensions as the answer to GK2013 closure
  opacity;
- it does not start executable, empirical, pydsge, MCMC/HMC, posterior, or
  long likelihood work;
- it does not claim thesis progress, Snapshot finality, executable validation,
  or product capability.

Reject only for remaining blockers under this target, not for final thesis
quality or broader Chapter 1 ambitions.

After the first-line verdict, give brief reasons and any remaining
non-blocking issues.
