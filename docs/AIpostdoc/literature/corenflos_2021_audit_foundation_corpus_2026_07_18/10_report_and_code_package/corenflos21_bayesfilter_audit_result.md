# Corenflos 2021 Audit and BayesFilter Comparison

Date: 2026-07-18  
Decision: `partial_source_audit_bayesfilter_patched_reference_compatible_exact_match_blocked`

## Question

Does the paper's DPF target and public author implementation match the
Corenflos/filterflow implementation and results retained in BayesFilter?

## Evidence disposition

The paper PDF and supplement are durable and hashed. The public author
repository is identified at tag `v0.9.0-beta`, commit
`5d8300ba247c4c17e1a301a22560c24fd0670bfe`, and copied without `.git` into the
corpus with a 132-file hash manifest. BayesFilter was inspected read-only; its
local FilterFlow snapshot is a patched float64 branch, not pristine upstream.

## Findings

1. The paper and supplement state a Section-5.1 transition covariance of
   `0.5 I_2`, but the author comparison script uses `I_2`; the author MLE script
   uses `0.5 I_2`. This is an unresolved paper/code object mismatch.
2. The author experiment imports `pykalman`, but the current environment does
   not provide it. Requirements are unpinned and do not specify a tested
   environment. The top-level package imports, but the Section-5.1 driver does
   not.
3. The author source generates observations, initial particles, and outputs at
   runtime. It does not retain raw Section-5.1 data, per-realization seeds, or a
   result manifest that would identify the printed Table 1 object.
4. VRNN code and a pinned 2020 environment exist on untagged public branches,
   correcting a release-tag-only inference. The VRNN data remain absent, and no
   inspected public branch contains the advertised PyTorch or robot code. The
   tagged Section-5.1 driver also does not subtract the separate Kalman result
   from PF/DPF rows, so it does not directly emit printed Table 1.
5. Two author-code defects affect scientific interpretation. Batched Sinkhorn
   stops all batch members when any member finishes, and the first SMC update
   transitions before weighting the first observation, unlike literal Algorithm
   1 indexing. A deterministic eight-member probe confirms the batch defect:
   batched versus separate transport differs by up to `0.05845`, with batched
   row residual up to `0.11580`. DET also clips transport cotangents, and its
   additional recurrent state update is computed from the wrong tensor then
   discarded.
6. BayesFilter's NumPy DPF uses float64, `default_rng`, systematic resampling,
   and fixed finite Sinkhorn iterations. That is a different implementation
   from the TensorFlow author code and from the paper's annealed Sinkhorn path.
7. BayesFilter's retained TF/TFP comparison against a patched FilterFlow
   reference passes exact Kalman alignment (maximum absolute delta about
   `7.26e-08`) and places its PF and FilterFlow-style transport rows within the
   patched reference's Monte Carlo bands. Those are descriptive compatibility
   results, not exact replication evidence. Both DPF comparator paths copy the
   confirmed batch-stop defect, so their transport agreement is shared-defect
   equivalence and does not validate the intended Algorithm 2 object.
8. The same retained comparison reports finite gradients but a severe unresolved
   gradient magnitude mismatch: RMSE about `1.44e8`, maximum absolute delta about
   `5.11e8`, cosine about `0.8896`. Finite gradients are not a correctness pass.
9. BayesFilter's current `--validate-only` command rejects that retained JSON:
   the historical artifact records the compatibility branch, while current
   policy requires a later float64 branch. The payload is durable and parses,
   but its advertised validation/restart path is stale.
10. The tagged author tests do not collect cleanly: 34 tests collect and four
    modules error on removed/commented APIs or undeclared dependencies. A
    compatible focused subset passes 10/10, but it does not test the confirmed
    batch defect or paper-level statistic.
11. Proposition 4.3 does not directly apply to the unbounded Gaussian Section
    5.1 model under its stated compactness and positive lower-weight assumptions.
    The paper's "negligible"/"significantly outperforms" language is descriptive,
    not supported by a declared equivalence or uncertainty comparison.
12. The Section 5.1 prose omits run-defining details supplied only by code, and
    the consistency theorem is for a modified bootstrap setting rather than all
    experimental DPF variants. The finite-epsilon objective called an ELBO is
    explicitly not proved to be a lower bound.
13. The repo's one-command `audit-replicate draft` path completes and validates
    at its stated L2 level, but it misses all decisive manual findings and emits
    only unresolved keyword/file inventories. It is a useful intake scaffold,
    not yet a scientific audit of this paper.

## Verdict

The results are descriptively compatible with a patched FilterFlow
reconstruction on the bounded LGSSM table, and the Kalman reference
implementation aligns. The DPF compatibility is shared-defect equivalence, so
it cannot validate the intended independently converged batch algorithm. They do
not match the paper and pristine author code as an exact same object. Exact
replication is blocked by the covariance split, missing raw witnesses and
random-stream identity, dependency drift, patched comparator, nonmatching
fixed-Sinkhorn route, author batch/indexing/gradient defects, incomplete public
experiment code, and unreconciled gradients.

## Decision table

| Decision | Primary criterion | Veto status | Interpretation |
|---|---|---|---|
| Durable source audit | paper, supplement, author commit, BayesFilter paths recorded | pass | static audit is complete |
| Pristine author execution | Section-5.1 driver imports and runs | veto | missing `pykalman`; no install authorized |
| Author experiment completeness | advertised experiment code/data present | veto | VRNN fragmented/data-missing; PyTorch and robot lanes not found on public refs |
| Theory-to-experiment scope | Section 5.1 satisfies Proposition 4.3 assumptions | veto | Gaussian state/likelihood violate compactness and positive lower bound |
| Exact same-object comparison | all identity fields bound | veto | covariance, data, seeds, schedule, dtype, and comparator differ |
| Kalman numerical reference | deterministic likelihood alignment in retained comparison | pass | max delta about `7.26e-08` |
| Monte Carlo compatibility | rows within patched reference bands | descriptive pass | not a statistical ranking or exact match |
| DPF intended-algorithm match | independent batch-member convergence | veto | both paths share confirmed `reduce_all` defect |
| Gradient correctness | finite and reconciled against target derivative | veto/unresolved | finite but severe magnitude mismatch |
| BayesFilter result readback | current runner accepts retained JSON | veto | branch-policy mismatch before numerical validation |
| Audit-Replicate one-command audit | source-only controller identifies material gaps | veto | L2 scaffold valid; scientific findings absent |

## Run manifest

| Field | Value |
|---|---|
| DynareMCP Git commit | `8501da0fa1e233101f547ceffeade82705e2c7dd` |
| BayesFilter Git commit | `da4469de3763ac48c76a00589bd4749123ff971f` |
| CPU/GPU | CPU-only intent; `CUDA_VISIBLE_DEVICES=-1` set before imports; TensorFlow loaded CUDA plugins but no model run occurred |
| New stochastic execution | none |
| Focused deterministic probe | `08_diagnostics/probe_filterflow_batched_sinkhorn.py`; max transport delta `0.0584527`; structured JSON retained |
| Import probe | pristine top-level `filterflow` pass; Section-5.1 common module fails on missing `pykalman` |
| Author test collection | 34 collected, 4 collection errors |
| Focused author tests | 10 passed, 5 warnings in 4.79 seconds |
| Validate-only command | `CUDA_VISIBLE_DEVICES=-1 PYTHONDONTWRITEBYTECODE=1 MPLCONFIGDIR=/tmp/mpl-corenflos-audit python3 -m experiments.dpf_implementation.tf_tfp.runners.run_filterflow_full_comparison_tf --validate-only` |
| Validate-only result | exit 1, `RuntimeError: filterflow branch mismatch: bayesfilter-py311-compat` |
| Source plan | `docs/plans/audit_replicate_corenflos21_paper_and_bayesfilter_audit_2026_07_18.md` |
| Result artifact | this file |
| Controller trial | `09_controller_draft/`; complete, accepted, unreviewed, no execution |

## Next smallest discriminating action

If the user authorizes further work, first create a source-faithful, CPU-only
validate/run environment without installing anything: either locate an existing
environment containing the required `pykalman` compatibility or record a true
dependency blocker. Only then compare a single Section-5.1 realization using
the paper covariance and identical archived arrays. Do not begin a 100-run
table or gradient sweep until that one-row same-object check passes.

## Nonclaims

This record does not claim exact paper replication, author-runtime identity,
unbiased finite-epsilon likelihoods, correct gradients, superiority, posterior
correctness, production readiness, or scientific truth. BayesFilter remains an
independent comparison implementation and not an oracle.
