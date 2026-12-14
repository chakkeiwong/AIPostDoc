# D35 Senior PI Readout

Date: 2026-06-18

## Bottom Line

We got a real debugging result.

The benchmark BGS YAML still has `phi_qeb = phi_qek = 0`, so benchmark
policy-shock runs cannot test endogenous QE feedback. But in a separate
activated copy with `phi_qeb = phi_qek = 0.5`, the local Dynare/OccBin adapter
does expose the Appendix I feedback direction.

Numerically:

| quantity | value |
| --- | --- |
| binding count | `3` |
| first binding period | `1` |
| policy gap at first binding | `0.0859125118995323` |
| `eps_qe_b_GDP_p1` | `0.00966515758869887` |
| `eps_qe_k_GDP_p1` | `0.00966515758869677` |
| direct QE shocks declared | no |

## Meaning

The current local adapter is not obviously incapable of representing the
Appendix I feedback equation. When the coefficients are activated and the ZLB
binds, the feedback variables move in the source-implied positive direction.

## Still Missing

This is not the final BGS model. It is not a benchmark result, not pydsge
validation, and not the paper's QE disinflation/counterfactual replication.

The next important decision is whether to spend more time broadening local
diagnostics across retained candidates, or shift to the larger executable-
semantics and posterior/counterfactual gap that stands between us and the
paper's headline claims.

