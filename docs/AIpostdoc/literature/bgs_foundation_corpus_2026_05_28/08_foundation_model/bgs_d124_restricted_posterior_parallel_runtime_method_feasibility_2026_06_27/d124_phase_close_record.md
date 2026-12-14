# D124 Phase Close Record

Date: 2026-06-27

Verdict:

```text
D124_RUNTIME_METHOD_REQUIRES_EVIDENCE_CONTRACT_MODIFICATION_OR_THREAD_BUDGET_REPAIR
```

## Question

Can the D119/D121 restricted fixed-low-`lamb_cbl` posterior diagnostic be made
runtime-feasible by a package-local parallel method without changing the target,
priors, data, YAML, or model?

## Evidence

| item | result |
| --- | --- |
| R1 naive pool | blocked by `Can't pickle local object 'DSGE.get_matrices.<locals>.pcompile'` |
| R2 fork-global repair | target-map equality passed but timing was contaminated by stale D121/D122 long runners |
| stale jobs found | D121 seed `12121` and D122 seed `12211` serial long runners were still burning CPU; both were stopped after preserving partial HDF evidence |
| D121 partial backend after stop | `301` real iterations, finite log probabilities, acceptance `0.3335`; not posterior evidence |
| D122 partial backend after stop | `74` real iterations, finite log probabilities, acceptance `0.3621`; not posterior evidence |
| R3 clean small ladder | pool target values match serial exactly, but multiprocessing is slower than serial at `8w` and `16w` |
| R4 clean 64-walker serial timing | `64w2` no-HDF serial timing: `5.3114` seconds/ensemble step, projecting `12.09` hours for one `64 x 8192` replicate |

Key artifacts:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d124_restricted_posterior_parallel_runtime_method_feasibility_2026_06_27/run/d124_parallel_runtime_feasibility_summary.tsv
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d124_restricted_posterior_parallel_runtime_method_feasibility_2026_06_27/run/d124_parallel_runtime_feasibility_probe_result.json
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d124_restricted_posterior_parallel_runtime_method_feasibility_2026_06_27/run/d124_parallel_runtime_feasibility_r3_clean16_summary.tsv
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d124_restricted_posterior_parallel_runtime_method_feasibility_2026_06_27/run/d124_parallel_runtime_feasibility_probe_r3_clean16_result.json
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d124_restricted_posterior_parallel_runtime_method_feasibility_2026_06_27/run/d124_parallel_runtime_feasibility_r4_clean64serial_summary.tsv
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d124_restricted_posterior_parallel_runtime_method_feasibility_2026_06_27/run/d124_parallel_runtime_feasibility_probe_r4_clean64serial_result.json
```

## Interpretation

D124 does not find a parallel method ready for D122 relaunch. The fork-global
repair solves the immediate Python pickling blocker and proves pool target
faithfulness on the test points, but the pool path is slower than serial under
the current environment.

The clean serial path is much faster than the contaminated R2 measurements, but
still projects to roughly `12.1` hours for one fresh `64 x 8192` replicate and
roughly one day for two replicates. This is a runtime/evidence-contract blocker,
not a source-model blocker.

One fixable runtime hypothesis remains before changing the evidence contract:
the environment lacks `threadpoolctl`, and the probe warns that uncontrolled
NumPy/BLAS threading may reduce multiprocessing performance. The next frontier
is therefore a thread-budget/runtime-control test, not another blind full
posterior launch.

## Nonclaims

- No posterior validity.
- No final BGS code/doc gate pass.
- No active `lamb_cbl` repair.
- No full-54 BGS truth.
- No shock extraction or counterfactual readiness.
- No QE/CBL headline claim.
- No overall project completion.

## Next Frontier

```text
D125_THREAD_LIMITED_RUNTIME_ACCELERATION_AND_CONTRACT_DECISION
```

D125 should test `OMP_NUM_THREADS=1`, `OPENBLAS_NUM_THREADS=1`,
`MKL_NUM_THREADS=1`, `NUMEXPR_NUM_THREADS=1`, and pool/serial timings under the
same D124 target-map equality contract. If D125 does not nominate a viable
method, the final report should state that the restricted candidate is coherent
but posterior report-gating remains runtime-budget blocked under current local
resources, unless the PI accepts a weaker evidence contract.
