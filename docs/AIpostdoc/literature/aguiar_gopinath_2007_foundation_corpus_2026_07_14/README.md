# Aguiar-Gopinath (2007) Third-Case Intake Corpus

Created: 2026-07-14

Primary target: Mark Aguiar and Gita Gopinath, "Emerging Market Business
Cycles: The Cycle Is the Trend," *Journal of Political Economy* 115(1),
69-102, DOI `10.1086/511283`.

This is a permanent exploratory development fixture for Audit-Replicate
milestone 09. It is not held out and must never be relabeled held out.

The intake asks whether a scientifically different public paper/code object can
be normalized into the generic reviewed-evidence contract before runtime. The
paper studies a small-open-economy growth model with transitory and stochastic
trend productivity shocks, structurally estimated by GMM. This differs from the
Hansen labor/timing reconstruction and the Born-Pfeifer nominal-rigidity and
welfare-definition reconstruction.

The durable source set contains:

- the public paper copy and independent metadata records;
- a commit-pinned third-party Dynare reconstruction by Johannes Pfeifer;
- a PI-level technical reading and source/code alignment; and
- a precise blocker for the historical Dynare `agmodel.mod` referenced by the
  third-party file but not recovered in the bounded intake search.

The public `.mod` is not author code or a mathematical oracle. It replaces the
paper's theoretical HP-filtered moments with one 100,000-period simulated
sample and therefore cannot be treated as the same numerical object without a
target-specific runtime contract. No retrieved code has been executed in this
phase.

Current status:
`POINT_RECONSTRUCTION_COMPLETE_WITH_LIMITS_REMAINING_GAPS_TERMINALIZED`.
The reader package and ten-point Mexico specification-1 reconstruction are
complete with limits. The 2026-07-16 closure pass recovered the archived
author Matlab programs and data, captured all 160 printed Table 5 cells, and
resolved the author-path specification-1 growth default. Exact delta-method
regeneration, byte-identical historical runtime, empirical/GMM replication,
and causal attribution of the two nonmatching cells remain true blocked with
best reconstructions in
`07_derivation_notes/table5_remaining_gap_evidence_ledger.md`.
