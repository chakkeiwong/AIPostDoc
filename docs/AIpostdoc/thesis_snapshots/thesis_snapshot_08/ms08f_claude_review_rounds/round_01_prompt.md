# Claude Review Prompt Round 01

Your first output line must be exactly one word:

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
first_year_self_contained_foundation_close_review
```

Review the actual patched files:

```text
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/thesis_snapshot_08.tex
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/thesis_snapshot_08_rendered_text.txt
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/ms08d_source_led_learner_comprehension_close.md
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/ms08e_source_led_dense_closure_polish_close.md
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/ms08f_first_year_self_contained_foundation_close.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/04_text_extracts/gertler_karadi_2013_qe_1_2_3_pdftotext.txt
```

Accept only if:

- MS08F patches the chapter itself, not just the note;
- the rendered Chapter 1 now contains reader-facing notation, mechanism, and equation-dependency scaffolding;
- a first-year macro/finance PhD reader could follow the GK2013 benchmark mechanism without keeping GK2013 open for basic orientation;
- remaining derivation/timing gaps named in the MS08F note were materially improved;
- GK2013 order and notation are preserved;
- the repair does not use BGS/project extensions as the answer to GK2013 opacity;
- the repair does not add raw audit/governance metadata to reader-facing prose;
- the repair does not start executable, empirical, pydsge, MCMC/HMC, posterior, or long likelihood work;
- the repair does not claim Snapshot finality, thesis progress, executable validation, BGS empirical correctness, or product capability.

Reject if:

- the notation/mechanism/dependency maps are sidecar-only rather than in the chapter;
- the chapter remains an accepted annotated study copy but not self-contained enough for a first-year reader;
- the repair is mostly review/gate language rather than reader-facing chapter delta;
- equation padding substitutes for explanation;
- any approval surface implies stronger progress than MS08F permits.

After the first-line verdict, give brief reasons and any remaining non-blocking issues.
