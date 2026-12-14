# D69 Senior PI Readout

Date: 2026-06-22

## Bottom Line

D69 found the next concrete blocker.

The D63/D64 pydsge restricted surfaces can evaluate the projected Dynare mode
vectors, but pydsge and Dynare are not yet evaluating the same effective
sample:

```text
pydsge loaded rows: 186
Dynare data rows / nobs: 187
```

Therefore the 300-ish log-kernel gaps are not yet interpretable as model
failure or equivalence failure.

## Why This Matters

If the two implementations are evaluating different sample lengths or filter
initialization conventions, likelihood numbers can differ for a mechanical
reason. D70 should repair or certify that boundary before we spend time on
deeper model-equation debugging.

## Next Work

Run D70: align or explain the pydsge/Dynare data-window and filter contract.
This is a good next debugging block because it is concrete, bounded, and
directly on the path to final code/doc rather than governance churn.

