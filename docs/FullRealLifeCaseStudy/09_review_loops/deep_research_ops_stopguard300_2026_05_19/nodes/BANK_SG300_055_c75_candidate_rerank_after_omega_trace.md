# BANK-SG300-055: C.75 Candidate Rerank After Omega Trace

Date: 2026-05-19
Operation id: `OP-055`
Selected node: `CH-BANK-C75-OMEGA-RATIO-TRACE-04`
Primary node: `BANK-SG300-C75`
Target chapter: Banking mechanism
Review target: `documented_candidate_model`

## Candidate-World Rerank

| World | New rank | Reason |
| --- | ---: | --- |
| `C75-YAML-MINUS-SDF` | 1 | Matches YAML, diagnostic branch, C.76 lagged deposit timing, and the conditional risk-free identity. |
| `C75-RENDERED-PLUS-SOURCE-ERROR` | 2 | Still plausible because rendered source shows plus, but needs TeX/source or author confirmation before final typo claim. |
| `C75-OMEGA-NEGATED-DEFINITION` | 3 | Mathematically possible, but no local definition witness has been found. |
| `C75-RD-NEGATED-DEFINITION` | 4 | Possible only if deposit-rate notation changes relative to C.53/C.76/YAML; no witness found. |
| `C75-TIMING-ONLY-RESCUE` | pruned as sufficient explanation | Timing explains lag, not sign. |

## Commitment Update

`DCM-BANK-C75-YAML-MINUS-SDF-RATIO` remains
`documented_candidate_model_ACCEPT_branch_local`.

The new evidence strengthens the documented candidate but still forbids:

- final C.75 paper-error claim;
- corrected banking block claim;
- implementation-ready `.mod` claim;
- likelihood or QE-mechanism correctness claim.

## Next Tests

1. Search local TeX/source artifacts if present.
2. Build an equation-definition tracer for `Omega`, `rd`, and lag settlement.
3. Compare all candidate `.mod` C.75 instances for sign and timing.
