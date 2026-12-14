# D275 Initial Evidence Note

Date: 2026-07-01

The D139A prose and TSV tables report a same-surface pydsge-Dynare bridge pass.
The current JSON, however, was overwritten by a later run in the `tfgpu`
environment.  That run exited cleanly as a script process but wrote a blocked
verdict because `pydsge` was not installed in that environment.

This is an evidence-hygiene mismatch, not by itself a BGS model failure.  It
must be reconciled before the final scientific report cites D139A.

The fresh rerun must use:

```text
/home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python
```

with writable cache directories for matplotlib and numba.
