# Claude Review Prompt Round 01

Target:

```text
source_led_learner_comprehension_review
```

First line of your response must be exactly `ACCEPT` or `REJECT`.

Review the actual patched files:

```text
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/thesis_snapshot_08.tex
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/thesis_snapshot_08_rendered_text.txt
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/ms08d_source_led_learner_comprehension_pass.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/04_text_extracts/gertler_karadi_2013_qe_1_2_3_pdftotext.txt
```

Reject unless the MS08D repair closes the specific failure mode:

```text
source-derivation annotation stopped before reader learning
```

The standard is not final thesis quality. The standard is whether the repaired Chapter 1 now
continues the human learner workflow: copy GK2013's equation order and notation with attribution,
then expand the compressed source derivation points where a junior macro-finance reader would
otherwise need GK2013 open.

Reject if:

- the repair is only a confusion map, governance artifact, registry row, or review note;
- the repair lacks same-chapter TeX/PDF delta;
- the bank FOC/leverage additions drift into a generic model not controlled by GK2013;
- the household-arbitrage and Calvo additions are unrelated padding;
- source prose is copied verbatim beyond short attributed phrases;
- BGS extension material replaces learning the GK2013 benchmark;
- the verdict claims thesis progress, Snapshot finality, executable validation, or product capability.

Accept only if the same-chapter edits are source-led, improve learner comprehension, preserve
GK2013 order/notation, and keep claims bounded.

Expected output:

```text
ACCEPT or REJECT
brief reasons
remaining non-blocking issues, if any
```
