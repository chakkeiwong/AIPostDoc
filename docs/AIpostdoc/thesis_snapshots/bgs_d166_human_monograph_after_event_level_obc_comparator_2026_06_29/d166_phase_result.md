# D166 Phase Result

Verdict: `D166_HUMAN_MONOGRAPH_REFRESH_COMPILED_WITH_EVENT_LEVEL_OBC_EVIDENCE`

D166 created a new reader-facing monograph snapshot from D159 and integrated
the D160--D165 event-level OBC evidence into the body of the report.

Reader-facing delta:

- Preface now states that the event-level check strengthens the exact-OBC
  boundary without accusing the paper.
- The main exact-OBC section now explains the 145 official-mask flag events,
  the 74 binding-dominant events, the five selector inequalities, and the
  independent zero-exact-candidate scan.
- The numerical-evidence chapter now repeats the same result in shorter form
  for readers who jump directly to replication evidence.
- The claim ladder and committee-readiness gap list now include the D160--D165
  event-level evidence.

Build evidence:

- TeX: `docs/AIpostdoc/thesis_snapshots/bgs_d166_human_monograph_after_event_level_obc_comparator_2026_06_29/bgs_human_derivation_monograph_d166.tex`
- PDF: `docs/AIpostdoc/thesis_snapshots/bgs_d166_human_monograph_after_event_level_obc_comparator_2026_06_29/bgs_human_derivation_monograph_d166.pdf`
- Extracted text: `docs/AIpostdoc/thesis_snapshots/bgs_d166_human_monograph_after_event_level_obc_comparator_2026_06_29/bgs_human_derivation_monograph_d166_pdf_text.txt`
- PDF page count: `202`.
- `latexmk -pdf -interaction=nonstopmode -halt-on-error bgs_human_derivation_monograph_d166.tex` completed successfully.

Objective-delta check:

- D166 is not metadata-only. The TeX body delta adds the event-level OBC
  explanation after the D157 horizon result, in the claim class section, in
  the numerical evidence chapter, and in the committee-readiness gap list.
- Rendered text contains `74 binding-dominant`, `zero exact candidates`,
  `inactive family-1`, and `author-output approximation objects`.

Nonclaims:

- no final committee-ready submission;
- no full-path Dynare/OccBin counterfactual validation;
- no validation of official cumulative-mask effect sizes as exact structural
  OBC effects;
- no paper-error accusation;
- no source YAML/data/model/package edits;
- no unbounded posterior/MCMC.
