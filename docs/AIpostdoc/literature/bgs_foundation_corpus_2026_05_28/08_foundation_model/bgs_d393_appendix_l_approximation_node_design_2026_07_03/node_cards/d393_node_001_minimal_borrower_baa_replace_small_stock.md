# D393_NODE_001: minimal_borrower_baa_replace_small_stock

Private-loan stock: BBP_Y = 0.10*(KB_Y + QB*BB_Y)/QP

Aggregation: C=(1-chi)*C_patient+chi*Cm; L=(1-chi)*L_patient+chi*Lm with equal steady per-type levels

Measurement: replace GZSpread observable with BAASpread mapped to private-loan spread rp-rb or rp-rd candidate

Stabilizer: Theta=1e-6, Gamma=1

Purpose: Smallest live Appendix L approximation respecting BAA column and borrower mass.

Claim boundary: Approximation node, not author-equivalent.
