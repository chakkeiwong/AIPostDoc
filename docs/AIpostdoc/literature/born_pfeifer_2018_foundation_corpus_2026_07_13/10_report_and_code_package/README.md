# Born-Pfeifer Table 4 Reader Report And Code Package

Status: `R5_REVIEWED_COMPLETE_WITH_LIMITS`

This package is the reader-facing output of the second-paper Audit-Replicate
pilot. It preserves the distinction between source/result alignment, numerical
validity, and scientific interpretation. It does not claim exact author-runtime
replication, independent welfare validation, or that either composite definition
is unqualifiedly correct.

## Read First

- Report PDF: `born_pfeifer_table4_replication_note.pdf`
- Report source: `born_pfeifer_table4_replication_note.tex`
- Extracted text: `born_pfeifer_table4_replication_note_pdf_text.txt`
- Manifest: `package_manifest.json`
- Validation result: `package_validation.json`
- Reader readback: `reader_readback.md`

## Verify Without Running Models

From the repository root:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 \
  docs/AIpostdoc/literature/born_pfeifer_2018_foundation_corpus_2026_07_13/\
  10_report_and_code_package/verify_born_pfeifer_table4_package.py --check
```

The verifier checks the durable corpus, Table 2 result, source and implementation
hashes, accepted preflight certificate, full runtime manifest and result, all 16
case validations, the 32 printed-precision same-slope cells, 80 definition-delta
rows, report anchors, and explicit nonclaims. It never launches Octave, Dynare,
or a retrieved model.

## Evidence Boundary

The report uses the 2016 working paper, 2018 supplement, 2025 corrigendum,
Gali Chapter 6 comparator, dedicated mapping code, current welfare code, and
historical pre-correction welfare code. The file named
`00_seed_papers/born_pfeifer_2018_published_article.pdf` is retained as an
access record only; it is not treated as a PDF equation source.

Table 2 has 28/28 printed-cell matches and maximum slope residual
`1.734723475976807e-18`. The full generated-copy Table 4 runtime has 16/16
accepted composite cases, maximum root residual `7.0516105177276245e-09`, and
32/32 corrected same-slope printed-cell matches. The Gali cross-weight branch is
reported as a numerical comparator, not ranked by distance to a table produced
for the same-slope branch.

## Reproduction Inputs

The immutable runtime evidence is under:

```text
08_foundation_model/runs/table4_two_definition_dynare5_2026_07_13/
  preflight_v2/
  full_v1/
```

The run manifest binds CPU-only intent with `CUDA_VISIBLE_DEVICES=-1` and
declares expected Dynare 5.0 and Octave 6.4.0 versions. It does not bind
observed tool-version command output, so exact runtime-version identity remains
unverified package metadata. The one-shot runtime authority is consumed.
Re-running the model is outside this package's verification command and is not
authorized by this phase.

## Review State

The package passed local validation, rendered readback, and independent
read-only material review after one focused reproducibility-wording repair.
The review record is
`docs/reviews/audit_replicate_born_pfeifer_r5_report_package_review_2026_07_14.md`.
Reviewer agreement is evidence for this package boundary, not independent
welfare proof or authority for publication or product/default promotion.

## Nonclaims

- exact author-runtime replication;
- independent welfare validity;
- either definition's unique normative correctness;
- corrigendum error as final truth;
- global Calvo/Rotemberg equivalence;
- universal paper replication;
- final scientific truth;
- publication acceptance; and
- product readiness.
