# Recovered Author-Hosted Package

This directory preserves the original bytes recovered on 2026-07-16 from the
authors' archived public data/program page. The archive page says the programs
are Matlab, names the four program files, links the program notes and data, and
states that the programs use Harald Uhlig's toolkit.

The files were inspected statically and were not executed. In particular,
`solve_uhlig.m` depends on a historical `c:\\toolkit4_1` installation that is
not part of the recovered set. The package therefore establishes author source
lineage and a historical runtime contract, but not a byte-identical runnable
historical environment.

Two findings are directly material to the open scientific gaps:

- `environment.m` sets `Gbar0 = 1.006`; `key_moments.m` uses that default for a
  two-parameter specification-1 call. This resolves the authoritative source
  provenance of the specification-1 mean-growth input for this Matlab path.
- `calculate_moments.m` uses rounded time-domain HP coefficients with `N=500`
  and truncates state autocovariances at `M_n=100`. This differs from the exact
  infinite-sample spectral HP operator used in the accepted Dynare
  reconstruction and is a falsifiable explanation candidate for its two
  one-hundredth printed-cell discrepancies.

`data_cycle_is_trend.xls` is an author-hosted data witness, not a GMM
replication. A read-only LibreOffice conversion was attempted twice in `/tmp`
and exited without an output artifact. No install or mutation of the original
was attempted. Estimation drivers, precise transformations, weighting-matrix
implementation, parameter covariance, and end-to-end GMM diagnostics remain
unrecovered.

See `package_manifest.json` for hashes, archive URLs, and nonclaims.
