# Hansen (1985) Reader Report And Code Package

This package preserves the first fresh non-BGS Audit-Replicate pilot. Its
scientific status is:

```text
BEST_AVAILABLE_RECONSTRUCTION_WITH_SAME_OBJECT_SUPPORT
```

The result is not exact replication. It uses a reviewed modern first-order
reconstruction and a generated-copy Dynare 5 execution of pinned third-party
code. Hansen's original finite-neighborhood algorithm, random stream,
initialization, and author runtime remain unrecovered.

## Read First

- Report PDF: `hansen_1985_replication_note.pdf`
- Report source: `hansen_1985_replication_note.tex`
- Extracted readback text: `hansen_1985_replication_note_pdf_text.txt`
- Manifest: `package_manifest.json`
- Validation result: `package_validation.json`
- Reader readback: `reader_readback.md`

## Verify Existing Evidence

Run from the repository root:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 docs/AIpostdoc/literature/hansen_1985_foundation_corpus_2026_07_13/10_report_and_code_package/verify_hansen_pilot_package.py --check
```

This does not rerun the scientific simulation. It checks source hashes, both
canonical run manifests and every artifact they cover, exact implementation
hashes, scientific verdict fields, all ten batch timing signs, package paths
and hashes, and reader-facing report anchors. Every unrounded pooled timing
value is checked with an absolute-only tolerance: `rel_tol=0.0` and
`abs_tol=1e-14`; validation output includes a regression probe for that
contract.

## Focused Tests

Phase 3 independent reconstruction:

```bash
CUDA_VISIBLE_DEVICES=-1 PYTHONDONTWRITEBYTECODE=1 python3 docs/AIpostdoc/literature/hansen_1985_foundation_corpus_2026_07_13/08_foundation_model/generated_reference/test_hansen_first_order_reconstruction.py
```

Phase 4 generated-copy Dynare 5 cross-check:

```bash
CUDA_VISIBLE_DEVICES=-1 PYTHONDONTWRITEBYTECODE=1 python3 docs/AIpostdoc/literature/hansen_1985_foundation_corpus_2026_07_13/08_foundation_model/generated_dynare5/test_hansen_dynare5_crosscheck.py
```

## Canonical Scientific Runs

Phase 3 uses Python 3.11, NumPy 2.1.3, and SciPy 1.17.1. Phase 4 additionally
uses Octave 6.4.0 and Debian Dynare 5.0. Both are CPU-only; set
`CUDA_VISIBLE_DEVICES=-1` before importing numerical frameworks.

The exact commands, environments, seeds, wall times, source hashes, output
hashes, and nonclaims are in:

- `../08_foundation_model/runs/phase03_first_order_cpu_2026_07_13/full/run_manifest.json`
- `../08_foundation_model/runs/phase04_dynare5_same_object_2026_07_13/full/run_manifest.json`

The Phase 4 canonical command performs two fresh fixed executions and requires
all 9 core scientific payload hashes to match. Its manifest covers 13 final
artifacts and binds the exact harness and test-file hashes.

## Build The Report

From this directory:

```bash
latexmk -pdf -interaction=nonstopmode -halt-on-error hansen_1985_replication_note.tex
pdftotext -layout hansen_1985_replication_note.pdf hansen_1985_replication_note_pdf_text.txt
```

Rebuild `package_manifest.json` only after the intended package files are final:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 verify_hansen_pilot_package.py --write-manifest
```

## Scientific Boundary

The package supports the claim that beginning-of-period production capital
fits Hansen's reported output-capital correlations materially better than
current end-of-period code capital under the reviewed modern first-order
contract. It does not prove a paper typo, code error, original-method identity,
final scientific truth, universal controller capability, product readiness, or
publication acceptance.
