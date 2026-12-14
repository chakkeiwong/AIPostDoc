# D393_NODE_004: stabilizer_sensitivity_small_stock

Private-loan stock: BBP_Y = 0.10*(KB_Y + QB*BB_Y)/QP

Aggregation: mass-weighted equal steady per-type levels

Measurement: replace GZSpread with BAASpread

Stabilizer: Theta=1e-4, Gamma=1 and Theta=1e-6, Gamma=2 as subnodes

Purpose: Check whether borrower-debt stabilization, not economics, drives mechanics.

Claim boundary: Numerical robustness diagnostic only.
