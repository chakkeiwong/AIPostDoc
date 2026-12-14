# D262 Phase Result: D261 OBC Timing Report Integration

Date: 2026-06-30

## Verdict

```text
D262_D261_OBC_TIMING_INTEGRATED_PDF_COMPILED
```

## Result

The D176 committee-readable monograph now includes the D261 timing-shift
exact-OBC result in the OBC/effect-size blocker discussion.

The refreshed PDF compiles to 229 pages and states that:

- shifting official shock masks by up to two quarters does not rescue
  exact-OBC validation;
- the best aggregate shift reduces official-mask flagged events from `56` to
  `54`;
- zero-exact-candidate events also fall only from `56` to `54`;
- only one of four official masks improves, and zero of four masks is rescued;
- the OBC/effect-size blocker still needs a timing-aware comparator or a
  defended approximation or infeasibility certificate.

## Evidence

Compiled PDF:

```text
docs/AIpostdoc/thesis_snapshots/bgs_d176_committee_report_after_synthetic_and_obc_2026_06_29/bgs_human_derivation_monograph_d176.pdf
```

Extracted text:

```text
docs/AIpostdoc/thesis_snapshots/bgs_d176_committee_report_after_synthetic_and_obc_2026_06_29/bgs_human_derivation_monograph_d176_pdf_text.txt
```

Build command:

```text
latexmk -pdf -interaction=nonstopmode -halt-on-error bgs_human_derivation_monograph_d176.tex
```

## Nonclaims

D262 does not claim exact OBC validation, structural QE/CBL effect-size
validation, committee-grade regeneration closure, final BGS replication,
paper-error evidence, or publication-grade posterior/known-truth validation.
