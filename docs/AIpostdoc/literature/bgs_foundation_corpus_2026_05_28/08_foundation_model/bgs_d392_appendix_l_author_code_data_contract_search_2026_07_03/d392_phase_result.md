# D392 Appendix L Author-Code/Data Contract Search Result

Date: 2026-07-03 HKT

Verdict:

```text
D392_APPENDIX_L_APPROXIMATION_NODE_REQUIRED_AFTER_SOURCE_SEARCH
```

## Main Findings

D392 searched the local captured projectlib/BGS source and data surfaces for
the four Appendix L contracts left open by D391.  It did not authorize an exact
Appendix L runtime seed.

The important correction is that the local estimation data file does contain a
`BAASpread` column.  The blocker is narrower: the captured YAML does not declare
`BAASpread` as an observable and the captured scripts use the benchmark
`GZSpread` route.  Therefore raw data exists, but Appendix L model/measurement
wiring is still missing.

No captured local source row closes the private-loan stock/share, borrower
aggregation, or `Theta`/`Gamma` stabilizer contracts.

## Decision

D392 does not find enough exact author-code/data evidence for an author-
equivalent Appendix L seed.  The next legitimate frontier is D393 approximation
node design:

- private-loan stock/share hypotheses;
- mass-weighted aggregation hypotheses for patient and borrower households;
- BAA measurement hypotheses, including replacing or augmenting the benchmark
  `GZSpread` observable;
- debt-stabilizer calibration hypotheses.

Each D393 node must state that it is an approximation unless new source/code
evidence appears.

## Nonclaims

D392 does not prove no private or renamed Appendix L implementation exists.  It
does not replicate Appendix L posterior estimates, Table L results, Figure
L.21, or final BGS results.  It does not make a paper-error claim.
