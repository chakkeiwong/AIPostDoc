# Claude Review Prompt Round 02

Your first line must be exactly one word:

```text
ACCEPT
```

or:

```text
REJECT
```

No preamble before the verdict.

Target:

```text
source_led_dense_closure_polish_review
```

Round 01 rejected only the long-yield repair because it introduced a local
displayed additive reading. That display has been removed. The long-yield
polish now stays inside GK2013 eq. (27)'s product decomposition
`\Psi_{t+j}R^{bn*}_{t+j}`.

Review the actual patched files:

```text
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/thesis_snapshot_08.tex
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/thesis_snapshot_08_rendered_text.txt
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/ms08e_source_led_dense_closure_polish.md
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/ms08e_claude_review_rounds/round_01_reject.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/04_text_extracts/gertler_karadi_2013_qe_1_2_3_pdftotext.txt
```

Accept only if:

- the round 01 rejection has been repaired;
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

Reject if the long-yield section still contains a locally invented displayed
decomposition or if the pass remains review-only/memo-only.

After the first-line verdict, give brief reasons and any remaining
non-blocking issues.
