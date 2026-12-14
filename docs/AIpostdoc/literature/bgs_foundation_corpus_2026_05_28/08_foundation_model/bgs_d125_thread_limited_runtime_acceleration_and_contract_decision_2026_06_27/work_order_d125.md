# D125 Work Order

## Objective

Use the D125 thread-limited, four-process runtime repair to decide whether the
D121/D122 restricted fixed-low-`lamb_cbl` long posterior diagnostic can now be
executed as a bounded package-local run.

## Required Checks

1. Confirm no stale D121/D122/D124/D125 BGS workers are running before launch.
2. Run a small HDF-backed smoke with the exact same thread-limited pool setup.
3. If smoke passes, launch one fresh `64 x 8192` replicate with four forked
   target workers and HDF backend.
4. Inspect HDF `mcmc.attrs["iteration"]` during/after runtime.
5. Classify one completed replicate as first-replicate evidence only; two
   independent compatible long replicates are still required for the D119/D121
   report gate unless the evidence contract is explicitly modified.

## Nonclaims

- No posterior validity from one replicate.
- No final BGS truth.
- No active `lamb_cbl` repair.
- No full-54 claim.
- No shock or counterfactual readiness.
