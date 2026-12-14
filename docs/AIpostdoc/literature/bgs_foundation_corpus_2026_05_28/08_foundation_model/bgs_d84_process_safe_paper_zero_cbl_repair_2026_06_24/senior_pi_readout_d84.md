# Senior PI Readout: D84

D84 produced a real improvement. H2 and H3 paper-zero CBL candidates now both
write finite/positive-definite 45-parameter mode artifacts. The D83 failure was
partly generated-code/process-control, not a substantive mode failure.

The remaining blocker is exact: replay prints posterior tables and Laplace log
data density for both candidates, then exits `-11` before `results.mat` is
saved. A manual-save probe after `estimation` also fails to run, so the next
debugging node is a replay-save/exit repair, not an economic comparison.

No senior-PI decision is required before D85 unless you want to stop this line.
