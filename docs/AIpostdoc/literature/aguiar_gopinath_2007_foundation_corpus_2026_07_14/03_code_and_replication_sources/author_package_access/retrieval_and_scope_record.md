# Author Package Retrieval And Scope Record

## Retrieval

The bounded public search recovered an archived author page dated 2006-09-28.
Its HTML explicitly identifies Aguiar and Gopinath's data/program page, says
all programs are Matlab, names `environment.m`, `solve_uhlig.m`,
`calculate_moments.m`, and `key_moments.m`, links `program_notes.pdf` and
`data_cycle_is_trend.xls`, and identifies Harald Uhlig's toolkit as a runtime
dependency. CDX inventories and each recovered original are retained beside
this record or in `../aguiar_gopinath_author_package_2006/`.

The 2004 NBER working paper was also captured as
`00_seed_papers/aguiar_gopinath_2004_nber_w10734.pdf`. It is a predecessor,
not the published 2007 Table 5 object: its Table 5 has GHH/Cobb-Douglas columns
and materially different estimates. It is useful for the GMM method and code
lineage but cannot replace the published JPE target.

## Static Audit

- `environment.m:24` sets `Gbar0 = 1.006`.
- `key_moments.m:49-57` uses `Gbar0` whenever the input has at most four
  parameters; specification 1 supplies only the two shock standard deviations.
- `calculate_moments.m:107-123` freezes the historical HP approximation at
  `N=500`, coefficients `0.894`, `0.0561`, `0.0558`, `0.112`, and `M_n=100`.
- `solve_uhlig.m:6` requires `c:\\toolkit4_1`.
- The recovered files do not include a GMM driver, empirical transformation
  scripts, a weighting-matrix implementation, a parameter covariance matrix,
  or the historical toolkit bytes.

## Scope Verdict

This closes source discovery and produces a source-grounded reconstruction of
the historical author runtime contract. It does not establish executable
historical-runtime identity. It closes specification-1 `mu_g` provenance for
the recovered author Matlab path, but does not prove that every later third-
party implementation used the same default. The workbooks establish that
author-hosted data survive; they do not establish empirical/GMM replication.

What would overturn the remaining blockers: a complete author archive
containing the exact toolkit and driver versions, the GMM/data-transformation
programs, and the full parameter covariance/Jacobian convention used for
published Table 5.
