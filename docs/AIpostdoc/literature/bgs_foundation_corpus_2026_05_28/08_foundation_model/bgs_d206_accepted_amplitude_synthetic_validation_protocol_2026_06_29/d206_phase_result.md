# D206 Phase Result: Accepted-Amplitude Synthetic Validation Protocol

Verdict: `D206_ACCEPTED_AMPLITUDE_PROTOCOL_NOMINATED_BUT_SYNTHETIC_BLOCKER_OPEN`

D206 nominates scale 0.15 as the current accepted-amplitude synthetic-validation lane. This is justified by D182's 3/3 finite no-flag scale-0.15 paths, rejection of all 15 scale-0.2-or-larger attempts, D198's scale-consistent truth dominance over the previous recovery points, and tight pydsge-Dynare selected-point likelihood parity. The committee synthetic blocker remains open: the lane still needs a reviewed accepted-amplitude validation protocol for the selected final candidate, with declared DGP, shock scale, measurement covariance, recovery criterion, cross-software replay, and nonclaims.

Protocol memo: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d206_accepted_amplitude_synthetic_validation_protocol_2026_06_29/accepted_amplitude_synthetic_validation_protocol.md`.
Decision matrix: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d206_accepted_amplitude_synthetic_validation_protocol_2026_06_29/run/d206_accepted_amplitude_protocol_matrix.tsv`.

Nonclaims:
- no publication-grade synthetic recovery
- no posterior/MCMC validity
- no committee readiness
- no final BGS truth
- no full-amplitude B16 DGP certification

## Report Integration And Build Evidence

The D206 decision was integrated into the human monograph:

```text
docs/AIpostdoc/thesis_snapshots/bgs_d176_committee_report_after_synthetic_and_obc_2026_06_29/bgs_human_derivation_monograph_d176.tex
```

Compiled PDF:

```text
docs/AIpostdoc/thesis_snapshots/bgs_d176_committee_report_after_synthetic_and_obc_2026_06_29/bgs_human_derivation_monograph_d176.pdf
```

Build result:

- `latexmk -pdf -interaction=nonstopmode -halt-on-error bgs_human_derivation_monograph_d176.tex`
  completed successfully.
- PDF length after D206 integration: `214` pages.
- PDF size after D206 integration: `1136382` bytes.
- Existing overfull-header warnings remain. They do not block compilation.

Extracted PDF text contains the D206 claims and nonclaims:

- `accepted-amplitude lane`;
- `validation frontier`;
- `scale 0.15`;
- `reviewed accepted-amplitude`;
- the boundary that D206 does not certify validation closure.
