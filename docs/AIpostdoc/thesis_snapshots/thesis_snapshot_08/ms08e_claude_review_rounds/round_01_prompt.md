# Claude Review Prompt Round 01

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

Review the actual patched files:

```text
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/thesis_snapshot_08.tex
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/thesis_snapshot_08_rendered_text.txt
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/ms08e_source_led_dense_closure_polish.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/04_text_extracts/gertler_karadi_2013_qe_1_2_3_pdftotext.txt
```

Review scope:

The master/subplan now formalize `MS08E source-led dense-closure polish`.
This review should judge only whether the same-chapter closure polish was
executed correctly after MS08D.

Accept only if:

- the repair patches the chapter itself, not just the MS08E note;
- the patched sections are remaining dense GK2013 closure sections;
- the long-yield, policy, and equilibrium closure additions are source-led and
  improve reader comprehension;
- the repair preserves GK2013 order and notation;
- it does not use BGS/project extensions as the answer to GK2013 closure
  opacity;
- it does not start executable, empirical, pydsge, MCMC/HMC, posterior, or
  long likelihood work;
- it does not claim thesis progress, Snapshot finality, executable validation,
  or product capability.

Reject if:

- the pass is review-only or memo-only;
- it reopens the whole chapter without targeting named closure sections;
- it adds equation padding or generic textbook derivation;
- it copies source prose verbatim beyond short attributed phrases;
- it drifts into BGS extensions or empirical claims.

After the first-line verdict, give brief reasons and any remaining
non-blocking issues.
