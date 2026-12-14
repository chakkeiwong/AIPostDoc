# D337 Phase Result: Committee OBC Boundary Integration

Verdict: `D337_COMMITTEE_OBC_BOUNDARY_INTEGRATED_AND_PDF_BUILT`

D337 integrated the corrected same-surface OBC boundary into the committee
monograph. The report now states, in reader-facing language, that pydsge and
timing-aware Dynare/OccBin align through the last standard non-periodic prefix
ending at period 101, while the standard Dynare/OccBin path fails at period
102. It also states that turning on Dynare's periodic-cycle option yields a
finite diagnostic full path, but that the 185-period diagnostic path diverges
materially from pydsge and is not promoted as same-object full-path validation.

Build result: `latexmk -pdf -interaction=nonstopmode -halt-on-error
bgs_human_derivation_monograph_d176.tex` completed successfully.

Current PDF:
`docs/AIpostdoc/thesis_snapshots/bgs_d176_committee_report_after_synthetic_and_obc_2026_06_29/bgs_human_derivation_monograph_d176.pdf`

PDF status: 280 pages, created/modified 2026-07-02 18:54:28 HKT.

Rendered-text check: the refreshed text extract includes the period 101 prefix
alignment, period 102 standard failure, h185 periodic-cycle mismatch, and the
full-path exact-OBC / accepted-approximation nonclaim.

Nonclaims: no final BGS replication, no exact full-path OBC validation, no
acceptance of `periodic_solution=true` as final implementation, no
posterior/convergence claim, no structural QE/CBL effect-size validation, and
no paper-error accusation.
