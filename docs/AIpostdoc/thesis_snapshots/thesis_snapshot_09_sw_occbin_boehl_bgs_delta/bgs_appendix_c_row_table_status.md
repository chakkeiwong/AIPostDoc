# BGS Appendix C Row Table Status

Date: 2026-06-16

## Execution Status

Plan:
`docs/plans/bgs_appendix_c_source_annotated_row_table_execution_plan_2026_06_16.md`

Main artifact:
`bgs_appendix_c_source_annotated_row_table.md`

Two-gate artifacts added after PI correction:

```text
best_source_equation_inclusion_audit.md
bgs_derivation_ladder.md
bgs_delta_stuck_ledger.md
```

Completed in this execution:

| slice | rows | status |
| --- | --- | --- |
| 1 | C.22-C.38 | complete first-pass row table |
| 2 | C.39-C.51 | complete first-pass row table |
| 3 | C.52-C.68 | complete first-pass row table and ladder |
| 4 | C.69-C.85 | complete first-pass row table and ladder |
| 5 | C.86-C.96 plus external GitHub/YAML boundary | complete first-pass row table and ladder |

## Counts

| category | count |
| --- | ---: |
| rows tabled in this pass | 47 |
| bank level rows tabled | 17 |
| policy/market-clearing rows tabled | 13 |
| nonfinancial linear rows tabled | 17 |
| financial/policy/purchase linear rows tabled | 17 |
| shock/external-boundary rows tabled | 12 |
| rows still to table | 0 for first-pass row-table substrate |

## Local Findings

- The bank level block C.22-C.38 is mostly covered by the Round 4 TeX, but C.23,
  C.34, and C.38 deserve later same-TeX tightening.
- C.25 is the source anchor for the L68 bank-held-versus-total-stock branch.
- C.41 has a real notation tension: the source describes the GDP-scaled
  liquidity process in logs, while the linearized financial block treats
  `L^q_t` as an absolute deviation because steady-state liquidity is zero.
- C.47/C.79 has a coefficient-name issue in the extracted text and should be
  compared against the rendered source PDF or code before model-file use.
- C.50-C.51 are crucial guards against confusing total stocks with bank-held
  stocks.
- Gate A has started for GI2015 and Boehl 2021. The OBC method equations are
  mostly represented in the PDF, but GI step-5 `Q_1` and exact GI NK
  equations 22-24 numbering remain gaps.
- Gate A now also has a first-pass SW2007/Pfeifer inclusion audit for the
  C.52-C.68 support rows.
- Gate B has started for BGS C.22-C.68. It is not complete for C.69-C.96.
- BGS C.52-C.68 is not a homogeneous SW copy. C.55-C.56 are direct-holding
  portfolio deltas, C.59/EQ8 remains a live shock-normalization branch, and
  C.62 needs a real return-on-capital derivation.
- Gate A now has first-pass BGS Appendix C.69-C.96 inclusion decisions.
- Gate B now has first-pass ladder coverage through C.96 plus the post-C.96
  GitHub/YAML boundary.
- Row-table completion does not certify derivation acceptance. C.75, C.79,
  C.81/C.96, and the GitHub/YAML boundary remain material blockers for any
  executable or final-model claim.
- Round 9 has narrowed the GitHub/YAML boundary: the byte-identical
  local/official BGS YAML witnesses have been statically classified into flex
  block/output-gap rows, premia/leverage/growth/QE helper rows, OBC constraint
  surface, observables, steady-state/parafunc normalizations, parameters, and
  priors. This classification is now patched into the PDF, but it is still not
  executable readiness.

## Current Stuck Points

| stuck id | rows | issue |
| --- | --- | --- |
| `STUCK-LIQ-LEVEL-LOG` | C.41, C.71, C.81 | liquidity log process versus zero-steady-state absolute deviation |
| `STUCK-BOND-COEFF` | C.47, C.79 | bond return coefficient naming in extracted text |
| `STUCK-L68-ASSET-BASE` | C.25, C.77 | new banker startup assets: bank-held versus total stocks |
| `STUCK-SDF-TIMING` | C.23, C.34, C.75 | intermediary SDF/deposit timing and sign convention |
| `STUCK-GI-Q1` | GI step 5 | missing displayed regime-dependent first-period shock matrix in PDF |
| `STUCK-EQ8-CAPITAL-SHOCK-NORMALIZATION` | C.58, C.59 | BGS source/YAML factor versus Pfeifer no-factor comparator |
| `STUCK-EFFECTIVE-CAPITAL-NOTATION` | C.61, C.63, C.65 | installed capital versus effective capital services notation/timing |
| `STUCK-C62-CAPITAL-RETURN-DERIVATION` | C.62 | BGS capital-return row cannot be certified by SW q-arbitrage alone |
| `STUCK-BGS-DEPOSIT-RISKPREMIUM-SCALING` | C.52-C.54 | SW/Pfeifer/BGS risk-premium and deposit-wedge scaling bridge |
| `STUCK-APPENDIX-C-TO-YAML-BOUNDARY` | C.86-C.96 and post-C.96 note | Round 9 static YAML witness-family map complete; future candidate contract must preserve/copy/transform the post-C.96 full-system rows explicitly |

## Claude Diagnosis

Claude worker status:

| probe/review | result | interpretation |
| --- | --- | --- |
| tiny health probe, exact reply `CLAUDE_PROBE_OK` | pass in about 7 seconds | worker path and auth are alive |
| excerpt review using shell-injected 180-line table | immediate `EROFS: read-only file system, open` | bad prompt/wrapper interaction; do not use shell-expanded large excerpts |
| tiny substantive review of two row claims | timed out after 60 seconds | substantive Claude review mode currently not reliable, even for small reasoning prompts |

Conclusion: Claude is alive but not presently reliable for substantive project
review through this wrapper. Continue local execution and retry later with a
different bounded prompt transport if needed.

## Non-Claims

This status claims first-pass row-table and derivation-ladder coverage for
printed C.22-C.96 plus Round 9 static witness-family classification of the
post-C.96 external boundary. It does not claim final BGS correctness, branch
truth, executable readiness, or runtime/debugging authorization. It does not
claim that C.62, C.75, C.79, EQ8/C.59, liquidity scaling, or the candidate
use of YAML full-system rows are settled.
