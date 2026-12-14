# Hansen (1985) Fresh-Paper Pilot Corpus

Created: 2026-07-13

Primary target: Gary D. Hansen, “Indivisible Labor and the Business Cycle,”
Journal of Monetary Economics 16(3), 309-327.

Scientific question: can the paper's divisible- and indivisible-labor Table 1
moments be reconstructed from source equations and a pinned public Dynare
implementation, and is the near-zero reported output-capital correlation a
paper typo, a solution-method difference, or a replication mismatch?

The corpus stores immutable retrieved originals, extracted text, technical
reading notes, equation/derivation inventories, code alignment, reviews, and
later generated variants. Retrieved files under `00_seed_papers/`,
`02_citation_closure/`, and `03_code_and_replication_sources/` must not be
edited.

Current status: Phases 02-05 and the pilot are reviewed complete with limits.
The independent
first-order reconstruction and a generated-copy Dynare 5 execution of the
pinned model both support the same capital-timing explanation: production-period
beginning-of-period capital yields output correlations near Hansen's `0.06` and
`0.05`, whereas current end-of-period code capital yields correlations near
`0.36`. All planned numerical vetoes, package checks, rendered readback, and
independent material reviews passed.

The compact reader-facing report and locally verifiable code package are under
`10_report_and_code_package/`. The primary paper, Rogerson
mechanism source, Kydland-Prescott method source, Hodrick-Prescott filter study
copy, pinned third-party code, independent reconstruction, and same-object run
are preserved. The result remains a modern first-order best reconstruction,
not Hansen's original finite-neighborhood algorithm, exact replication, or a
final paper-typo/error verdict.
