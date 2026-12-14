# Paper, Author Code, and BayesFilter Alignment

| Object | Paper/source specification | Pristine author code | BayesFilter evidence | Status |
|---|---|---|---|---|
| State model | 2-D diagonal LGSSM; transition covariance `0.5 I_2`; observation covariance `0.1 I_2` | `scripts/simple_linear_comparison.py` uses transition covariance `I_2`; `simple_linear_mle.py` uses `0.5 I_2` | retained comparison uses executable `I_2` primary setting and records paper `0.5 I_2` sensitivity | mismatch / unresolved |
| Horizon and theta grid | `T=150`; true theta `(0.5,0.5)`; grid `0.25,0.5,0.75` | comparison driver sets `T=150`, diagonal grid, true transition matrix `0.5 I_2` | matched reports use Section-5.1-style grid and horizon | structural alignment, covariance caveat |
| Particle count | Table 1 `N=25`; 100 Monte Carlo realizations | driver defaults `N=25`, batch size 50; `__main__` uses batch size 100 | reports compare bounded rows; seed/data protocol differs | count aligns, replication protocol not proven |
| DPF epsilon | `0.25,0.5,0.75` in Table 1; other experiments commonly `0.5` | driver uses all three with `scaling=0.9`, threshold `1e-3` | fixed-target and annealed mirror branches are separate | epsilon values align; schedule branch differs |
| Sinkhorn | Algorithm 2 damped potentials; Algorithm 3 transport matrix; source scaling is described | `regularized_transport/sinkhorn.py` implements epsilon start from cloud scale, geometric annealing, fixed-point stopping; transport clips custom-gradient cotangent | BayesFilter fixed-target NumPy route is not annealed; TF/TFP mirror is explicitly a semantic mirror | fixed route mismatch; mirror route comparable only to patched reference |
| PF resampling | Algorithm 1 multinomial PF | author package includes multinomial, systematic, stratified, and DET | BayesFilter bootstrap route uses systematic resampling | method mismatch for PF comparator |
| Randomness | paper reports 100 realizations but does not publish raw streams | NumPy `RandomState(data_seed)` for data and TensorFlow seed 555 for filters; batch paths are implicit | NumPy `default_rng(seed)` and TF seeds in runner; not same stream or initial particles | no exact same-object seed match |
| Dtype/device | not a paper claim | float32 tensors in Section 5.1 scripts | BayesFilter reports include float64 patched reference and CPU hiding | environment mismatch |
| Metric | per-time log-likelihood error against Kalman | DPF/PF driver writes raw per-time log likelihood; only the separate Kalman branch writes Kalman values, and the driver does not subtract them | reports compute Kalman-relative errors, MC-band checks, residuals, and gradient diagnostics | author script does not directly emit printed Table 1 statistic |
| Data witness | simulated data described, no raw table data attached | generated in `get_data`; no committed raw Section 5.1 data/result manifest | fixture and generated arrays are local BayesFilter objects | no shared data identity |
| Results | printed Table 1 and supplement Table 4 | no committed raw result tables in source snapshot; scripts write relative `./tables` and `./charts`, which are absent at repository root | structured JSON/Markdown retained in BayesFilter | result provenance incomplete |
| Tests | source package includes unit tests, including Sinkhorn tests | no test command/environment lock in repository; `pykalman` missing here blocks experiment import | BayesFilter has focused contracts and prior comparison records | execution reproducibility gap |
| Claimed gradient | DPF differentiable; ignored-resampling gradients biased | custom gradient uses clipped cotangent and transport VJP | finite gradients but large magnitude mismatch versus Kalman FD | correctness unresolved |
| Batch convergence | Algorithm 2 stops when the relevant potentials are stable | code stops batched Sinkhorn when `reduce_all(continue_)` becomes false, so one completed member stops all members | patched external file is byte-identical; BayesFilter mirror copies the same `reduce_all` rule | shared-defect agreement, not intended-algorithm validation |
| Initial time step | Algorithm 1 samples `X_1` from the initial proposal, weights it with `y_1`, then enters transitions at `t=2` | `SMC.update` always applies the bootstrap transition proposal before weighting, including its first loop call | retained comparisons reproduce the executable convention | paper/code indexing mismatch unless initial state is reinterpreted |
| Recurrent state | paper reports VRNN and robot experiments | tag has `StateWithMemory`; VRNN code is on untagged branches, but DET computes additional-variable transport from particles and discards the result; VRNN data and robot code are absent | no same-object BayesFilter comparison | public refs cannot reproduce these paper lanes end to end |

## Same-object contract

An exact comparison would require the same source commit, covariance, generated
observations, initial particles, particle count, resampling trigger, epsilon
schedule, stopping rule, dtype, seed expansion, scalar normalization, and raw
per-realization outputs. The current evidence does not satisfy that contract.
