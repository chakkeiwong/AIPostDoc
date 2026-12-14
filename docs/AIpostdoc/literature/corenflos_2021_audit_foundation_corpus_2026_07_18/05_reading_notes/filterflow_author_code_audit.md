# FilterFlow Author-Code Audit

Primary release witness: `v0.9.0-beta` / `5d8300ba247c4c17e1a301a22560c24fd0670bfe`.
Relevant untagged witness: `cleanup-for-submission` /
`2f42f3d2b6b1eece9507ad525b7ca59b27684da5`.

## Paper-aligned routes

- `scripts/simple_linear_comparison.py` is the closest public Table-1-style
  driver: `T=150`, `N=25`, theta grid `0.25/0.5/0.75`, batch size 100 in the
  entry point, ESS threshold 0.5, and epsilon grid `0.25/0.5/0.75`.
- `filterflow/smc.py` implements the SMC loop and likelihood accumulation.
- `filterflow/resampling/differentiable/regularized_transport/{sinkhorn,plan}.py`
  implement annealed Sinkhorn, the DET matrix, and its custom gradient.
- `cleanup-for-submission` contains an older pinned TensorFlow 2.2/TFP 0.10
  environment and VRNN scripts, but the data files are absent.

## Correctness defects

1. Batched Sinkhorn uses `reduce_all(continue_)` as its loop condition. Because
   `continue_` means a member still needs epsilon annealing or potential
   updates, the whole batch exits when the first member finishes. Inactive
   non-resampling members are also computed and can affect stopping. The
   deterministic eight-member probe produced a maximum batched-versus-single
   transport delta of `0.0584527` and a worst row residual of `0.115802` versus
   `0.0133457` for separate calls.
2. The first call to `SMC.update` applies the bootstrap transition proposal and
   then weights the resulting particles. With pykalman observations beginning
   at its initial state, this is off by one relative to literal Algorithm 1,
   which weights initial `X_1` before transition steps.
3. `apply_transport_matrix` attempts to handle each additional state variable
   by multiplying the transport matrix by `state.particles`, not by the named
   variable, and then omits `additional_variables` from `attr.evolve`. The DET
   route therefore does not resample retained recurrent memory as intended.
4. The custom transport gradient clips incoming cotangents to `[-1,1]`. That
   computes a modified derivative when clipping activates; the paper does not
   describe this modification.
5. The release driver uses `I_2` transition covariance, while paper and
   supplement use `0.5 I_2`. An MLE script in the same release uses `0.5 I_2`.
6. The Table-1-style driver reports PF/DPF per-time log likelihoods and a
   separate Kalman table. It does not perform the subtraction defining printed
   Table 1.

## Reproducibility and packaging gaps

- Tagged requirements omit imported `pykalman` and mostly do not pin versions.
  The older submission branch does pin `pykalman==0.9.5` and TensorFlow 2.2,
  showing that a historical environment existed but was not carried into the
  release tag.
- The README runnable example uses undefined `np_random_state`; its clone
  instructions contain repository placeholders. `setup.py` reports version
  `0.1` while the Git tag is `v0.9.0-beta`.
- Default scripts write to root `tables/` and `charts/`, but those directories
  are absent.
- Raw data, initial particles, per-realization streams, Table 1 outputs, and
  run manifests are not retained.
- VRNN code is fragmented across untagged branches. Its dataset is absent; no
  public branch inspected contains the advertised PyTorch or robot experiment
  code.
- Unit tests cover transport marginals and gradients on selected fixtures but
  do not test heterogeneous batch invariance, first-step paper alignment,
  recurrent-state DET resampling, or table reconstruction.
- Current collection finds 34 tests but fails on four modules: two tests import
  the commented-out `Observation` class, the Sinkhorn test imports undeclared
  package `ot`, and a sliced-Wasserstein test imports a removed private SciPy
  symbol. A focused compatible subset (ESS criterion, transport utilities, and
  SMC smoke) passes 10/10; this does not cover the confirmed batch defect.

These findings do not establish that the paper's scientific idea is wrong.
They show that the public implementation and retained artifacts are
insufficient for an exact paper-level replication claim and contain defects
that can affect the reported batched likelihood and gradient paths.
