# D168 Phase Result

Verdict: `D168_MONOGRAPH_REFRESH_COMPILED_WITH_Q_VECTOR_TIMING_AUDIT`

D168 created a new reader-facing monograph snapshot that integrates the D167
q-vector timing audit into the exact-OBC discussion.

Reader-facing delta:

- The exact-OBC section now states that the exported event vector is the same
  object pydsge passes to the lower-bound selector.
- The text defines the event vector as the pre-transition state tail plus the
  current masked shock.
- The text records that replaying all 74 exported events reproduces all 74
  runtime `(l,k,flag)` tuples, reconstructs all 74 event vectors exactly, and
  matches all 74 family-4 binding margins.
- The numerical-evidence chapter repeats the timing-audit boundary in summary
  form.

Build evidence:

- TeX: `docs/AIpostdoc/thesis_snapshots/bgs_d168_human_monograph_after_q_vector_timing_audit_2026_06_29/bgs_human_derivation_monograph_d168.tex`
- PDF: `docs/AIpostdoc/thesis_snapshots/bgs_d168_human_monograph_after_q_vector_timing_audit_2026_06_29/bgs_human_derivation_monograph_d168.pdf`
- Extracted text: `docs/AIpostdoc/thesis_snapshots/bgs_d168_human_monograph_after_q_vector_timing_audit_2026_06_29/bgs_human_derivation_monograph_d168_pdf_text.txt`
- PDF page count: `202`.
- Compile command: `latexmk -pdf -interaction=nonstopmode -halt-on-error bgs_human_derivation_monograph_d168.tex`.

Objective-delta check:

- D168 is not metadata-only. It adds a timing-source explanation to the
  exact-OBC section and the numerical-evidence chapter.
- Rendered text contains `pre-transition state tail`, `current masked shock`,
  `reproduces all 74 runtime`, and `shifted or ad hoc timing object`.

Nonclaims:

- no full-path Dynare/OccBin validation;
- no validation of official cumulative-mask effect sizes as exact structural
  OBC effects;
- no paper-error accusation;
- no final committee-ready report.
