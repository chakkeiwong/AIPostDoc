# Aguiar-Gopinath Table 5 Reader Package

This package preserves the third Audit-Replicate scientific pilot. Its narrow
scientific status is:

```text
NUMERICALLY_VALID_FINITE_SIMULATION_RECONSTRUCTION_WITH_MIXED_COMPATIBILITY
```

The accepted run is a finite-simulation comparator for Mexico Table 5 panel A,
specification 1. It is not exact replication: the paper reports theoretical
moments, while this package summarizes ten paired 100,000-period HP-filtered
simulations per beta branch. The public model is third-party code rather than
identified author replication code, and no GMM or empirical-data exercise is
included.

## Read First

- Report PDF: `aguiar_gopinath_table5_replication_note.pdf`
- Report source: `aguiar_gopinath_table5_replication_note.tex`
- Extracted PDF text: `aguiar_gopinath_table5_replication_note_pdf_text.txt`
- Package manifest: `package_manifest.json`
- Validation result: `package_validation.json`
- Rendered-artifact readback: `reader_readback.md`

## Verify Existing Evidence

Run from the repository root:

```bash
CUDA_VISIBLE_DEVICES=-1 PYTHONDONTWRITEBYTECODE=1 python3 docs/AIpostdoc/literature/aguiar_gopinath_2007_foundation_corpus_2026_07_14/10_report_and_code_package/verify_aguiar_gopinath_table5_package.py --check
```

The verifier performs no model execution and never invokes Octave or Dynare.
It checks the frozen source, plan, contract, harness, runtime, and result hashes;
enumerates the 20 process records, payloads, and runtime validations already on
disk; reproduces every classification row and both branch counts; confirms that
the fitted rows remain calibration checks; and verifies report/package hashes
and reader-facing nonclaims.

## Frozen Scientific Run

The historical run used Python 3.11.15, GNU Octave 6.4.0, Debian Dynare 5.0,
and CPU-only serial execution with `CUDA_VISIBLE_DEVICES=-1`. It used paired
seeds `2026071401` through `2026071410`, 100,000 periods per process, HP
parameter 1600, and a 180-second timeout per process. The exact historical
command and environment are in `../08_foundation_model/runs/.../full_v3/run_manifest.json`.

Do not use the package verifier as a model rerun command. A fresh model process,
new seed, new branch, or empirical exercise would require a new evidence
contract and authority.

## Build The Report

From this directory:

```bash
latexmk -pdf -interaction=nonstopmode -halt-on-error aguiar_gopinath_table5_replication_note.tex
pdftotext -layout aguiar_gopinath_table5_replication_note.pdf aguiar_gopinath_table5_replication_note_pdf_text.txt
```

After all intended package files and the durable independent review record are
final, rebuild and check the manifest:

```bash
CUDA_VISIBLE_DEVICES=-1 PYTHONDONTWRITEBYTECODE=1 python3 verify_aguiar_gopinath_table5_package.py --write-manifest
CUDA_VISIBLE_DEVICES=-1 PYTHONDONTWRITEBYTECODE=1 python3 verify_aguiar_gopinath_table5_package.py --check
```

## Scientific Boundary

The package supports a numerically valid and broadly close finite-simulation
reconstruction with no discrepant row under the frozen classification rule.
It does not establish exact theoretical-moment replication, paper correctness,
GMM/data replication, author-runtime identity, parameter uncertainty,
publication readiness, or product capability. The two fitted rows are
calibration checks, not independent validation.
