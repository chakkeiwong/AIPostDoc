# D167 Phase Result

Verdict: `D167_Q_VECTOR_TIMING_SOURCE_AUDIT_PASS`

D167 audited the timing convention behind the D163 event vectors.

Self-check:
- events checked: `74`
- all q reconstructions match: `True`
- max q reconstruction error: `0.0`
- all runtime `(l,k,flag)` tuples match: `True`
- all family-4 binding margins match: `True`
- self-check pass: `True`

Interpretation:

The D163 `q` vectors are source-faithful to pydsge's OBC selector timing: they equal the pre-transition state tail plus the current masked shock, which pydsge passes into `find_lk` as the selector state `s`.

Artifacts:
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d167_q_vector_timing_source_audit_2026_06_29/d167_source_witnesses.md`
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d167_q_vector_timing_source_audit_2026_06_29/run/d167_q_vector_timing_event_replay.tsv`
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d167_q_vector_timing_source_audit_2026_06_29/run/d167_q_vector_timing_source_audit_selfcheck.json`

Nonclaims:
- no full-path Dynare/OccBin validation
- no validation of official effect sizes
- no final committee-ready report
