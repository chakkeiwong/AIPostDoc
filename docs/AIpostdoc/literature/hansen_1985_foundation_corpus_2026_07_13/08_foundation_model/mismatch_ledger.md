# Hansen Phase 02 Mismatch Ledger

Date: 2026-07-13

| issue_id | Paper baseline | Candidate-code behavior | Current classification | Falsifier / discriminating artifact | Claim boundary |
| --- | --- | --- | --- | --- | --- |
| H85-MIS-001 | title is “Indivisible Labor” | header says “Invisible labor” | cosmetic code typo | source lines 2-4 | no scientific effect inferred |
| H85-MIS-002 | `r` rental, `w` wage | equations correct, comments reversed | documentation defect | trace marginal products | not an equation mismatch |
| H85-MIS-003 | Table 1 capital is production state `k_t` | helper selects end-of-period `k` | leading scientific explanation for correlation gap | dual-timing filtered correlations | not yet proven causal |
| H85-MIS-004 | level AR(1), positive innovation, mean normalization | log AR(1), centered Gaussian shock | local reconstruction divergence | paper-law sensitivity | no exact stochastic-law claim |
| H85-MIS-005 | Kydland-Prescott finite-neighborhood quadratic objective | Dynare order-1 local perturbation | solution-method divergence | reproduce original approximation or bound moment sensitivity | no exact-method claim |
| H85-MIS-006 | `h_0` chosen to equalize hours, printed 0.53 | formulas yield 0.0012185 gap | rounding hypothesis | exact root 0.53432417 sensitivity | not a paper error |
| H85-MIS-007 | no seed printed | no seed set in code | reproducibility gap | explicit multi-seed manifest | no bitwise replication |
| H85-MIS-008 | no initialization/burn-in details printed | default steady initialization, no explicit burn-in apparent | protocol ambiguity | declared burn-in ladder | negative result cannot isolate model |
| H85-MIS-009 | log then two-sided HP per 115-quarter sample | current docs support logged stored series; helper HP filters | probable alignment, runtime unverified | raw/manual/Dynare filter cross-check | no endpoint-equivalence claim |
| H85-MIS-010 | compares two economies | macro defaults to one branch | operational gap | generated two-branch copies | source original remains immutable |
| H85-MIS-011 | Section 3 bounded positive innovations | Section 4 lognormal innovations | internal paper inconsistency | no distribution satisfies both literally | do not silently choose exact law |

## Ranked Explanations For Capital Correlation

1. **Capital timing mismatch**: strongest source/code-supported hypothesis.
2. **Solution approximation difference**: material but broader; could alter all
   moments, not just capital correlation.
3. **Finite-sample, filtering, initialization, or seed behavior**: plausible
   and testable.
4. **Shock-law difference**: locally small at first order but not zero as a
   same-object distinction.
5. **Original-paper table error**: remains possible but currently has the
   weakest direct evidence.

The ranking is falsifiable. If paper-timed capital remains strongly
procyclical across declared diagnostics, timing falls and the other branches
gain weight.
