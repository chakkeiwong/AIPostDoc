# D393_NODE_002: minimal_borrower_baa_augment_small_stock

Private-loan stock: BBP_Y = 0.10*(KB_Y + QB*BB_Y)/QP

Aggregation: mass-weighted equal steady per-type levels

Measurement: keep GZSpread and add BAASpread as separate private-loan spread observable

Stabilizer: Theta=1e-6, Gamma=1

Purpose: Tests whether Appendix L likely augments rather than replaces spread information.

Claim boundary: Approximation node; likelihood dimension differs from benchmark.
