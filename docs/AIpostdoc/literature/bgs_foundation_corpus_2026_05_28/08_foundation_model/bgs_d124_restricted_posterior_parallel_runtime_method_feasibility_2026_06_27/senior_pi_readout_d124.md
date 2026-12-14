# Senior PI Readout: D124 Runtime-Method Feasibility

Bottom line: D124 did not produce final posterior evidence. It showed that the
restricted BGS lane is runnable, but the current report-gate run is too expensive
for an 8-hour block unless we repair thread/runtime behavior or modify the
evidence contract.

What changed:

- Old D121/D122 long workers were still running in the background and were
  stopped after preserving partial HDF evidence.
- D121 partial: `301/8192` real iterations, finite, acceptance `0.3335`.
- D122 partial: `74/8192` real iterations, finite, acceptance `0.3621`.
- Naive multiprocessing failed because pydsge internals are not picklable.
- A fork-global target repair made pool target values exactly match serial
  values on test points.
- Multiprocessing was slower than serial in clean tests.
- Clean serial `64w2` timing projects one `64 x 8192` replicate at about
  `12.1` hours; two replicates would be about a day.

Recommended next step:

Run D125 thread-limited timing. If it fails to make the long run feasible, write
the final resolved-or-blocked BGS report: current best restricted code exists and
is coherent, but posterior report-gating is compute/evidence-contract blocked.
