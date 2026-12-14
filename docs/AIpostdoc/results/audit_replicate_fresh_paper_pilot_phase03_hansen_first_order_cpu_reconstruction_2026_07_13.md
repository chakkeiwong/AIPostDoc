# Hansen Phase 03 First-Order CPU Reconstruction Result

Date: 2026-07-13

Status: `REVIEWED_COMPLETE_WITH_LIMITS`

Plan:
`docs/plans/audit_replicate_fresh_paper_pilot_phase03_hansen_first_order_cpu_reconstruction_2026_07_13.md`

Run:
`docs/AIpostdoc/literature/hansen_1985_foundation_corpus_2026_07_13/08_foundation_model/runs/phase03_first_order_cpu_2026_07_13/full/`

This is the consolidated experiment result, run readout, decision table,
post-run red team, and restart record. It is not a claim that the original
1985 solution algorithm or pinned Dynare implementation was executed.

## Scientific Verdict

The independent modern first-order reconstruction gives strong preregistered
support for the capital-timing explanation of the disputed Table 1
correlation.

| Branch | Hansen mean | Published-target compatibility band | Paper-timed pooled mean (95% paired-bootstrap CI) | Code-timed pooled mean (95% paired-bootstrap CI) | Paired loss contrast D (95% CI) |
| --- | ---: | ---: | ---: | ---: | ---: |
| divisible | 0.06 | [0.0411, 0.0789] | 0.0607 [0.0551, 0.0664] | 0.3583 [0.3549, 0.3616] | -0.2794 [-0.2827, -0.2761] |
| indivisible | 0.05 | [0.0311, 0.0689] | 0.0573 [0.0517, 0.0627] | 0.3587 [0.3555, 0.3619] | -0.2898 [-0.2930, -0.2866] |

All five fixed batches have negative `D` in both labor branches. Both pooled
upper confidence limits for `D` are below zero, and both paper-timed intervals
intersect their published-target compatibility bands. The disjoint
preregistered classifier therefore returns:

```text
STRONG_SUPPORT
```

Within this first-order reconstruction, changing only the capital index from
beginning-of-period paper `k_t` to end-of-period code `k_(t+1)` moves the mean
output-capital correlation from approximately 0.06 to 0.36. The paper's
near-zero correlations are therefore internally coherent; the pinned helper's
use of current end-of-period capital is a strong explanation for its reported
procyclicality. This does not yet prove how a particular Dynare version writes
or reads its binary simulations, and it does not establish a paper or code
error as final truth.

## Comparator Reconstruction

The primary 500-replication pooled means are:

| Branch | Series | Hansen SD | Reconstruction SD | Hansen corr(y,x) | Reconstruction corr(y,x) |
| --- | --- | ---: | ---: | ---: | ---: |
| divisible | output | 1.35 | 1.3341 | 1.00 | 1.0000 |
| divisible | consumption | 0.42 | 0.4117 | 0.89 | 0.8988 |
| divisible | investment | 4.24 | 4.1655 | 0.99 | 0.9920 |
| divisible | paper-timed capital | 0.36 | 0.3528 | 0.06 | 0.0607 |
| divisible | hours | 0.70 | 0.6864 | 0.98 | 0.9827 |
| divisible | productivity | 0.68 | 0.6719 | 0.98 | 0.9821 |
| indivisible | output | 1.76 | 1.7393 | 1.00 | 1.0000 |
| indivisible | consumption | 0.51 | 0.4990 | 0.87 | 0.8771 |
| indivisible | investment | 5.71 | 5.5608 | 0.99 | 0.9920 |
| indivisible | paper-timed capital | 0.47 | 0.4651 | 0.05 | 0.0573 |
| indivisible | hours | 1.35 | 1.3247 | 0.98 | 0.9832 |
| indivisible | productivity | 0.50 | 0.4990 | 0.87 | 0.8771 |

These non-capital moments are explanatory compatibility evidence. They make a
gross implementation mismatch less likely, but they are not promotion
criteria and do not establish exact replication.

## Engineering Correctness Ledger

- The implementation derives the two-state policy from Hansen's production,
  labor, resource, capital, and Euler conditions; it imports no generated
  Dynare solution.
- Each branch has exactly one stable capital-policy root: 0.9528023151
  divisible and 0.9418166597 indivisible. The alternative roots exceed one.
- Ten focused tests pass, including steady states, policy roots, nonlinear
  finite-difference checks, HP equations, period-0 innovation timing,
  first-order investment measurement, paper/code capital shift, paired shocks,
  burn-in suffix identity, target bands, and bootstrap determinism.
- The initial smoke exposed and repaired a one-period shock-entry lag and a
  nonlinear investment measurement. No full run occurred until those defects
  were covered by focused tests and the repaired smoke passed.
- Two repaired smoke runs produced identical scientific-artifact hashes.
- A second full run under `/tmp/hansen_phase03_full_rerun` reproduced all ten
  scientific artifacts byte-for-byte. Run manifests differ only in
  run-specific command/output path and wall time.

## Numerical Validity Ledger

| Veto diagnostic | Observed | Threshold/status |
| --- | ---: | --- |
| maximum steady-state residual | 4.44e-16 | pass, <= 1e-10 |
| maximum linear-equilibrium residual | 2.11e-15 | pass, <= 1e-9 |
| maximum nonlinear finite-difference Jacobian residual | 7.97e-11 | pass, <= 1e-7 |
| maximum HP normal-equation relative residual | 1.16e-12 | pass, <= 1e-10 |
| HP constant-cycle maximum | 2.27e-13 | pass |
| HP linear-trend-cycle maximum | 1.14e-11 | pass |
| primary rows | 1,000 | pass |
| exact-`h_0` sensitivity rows | 1,000 | pass |
| burn-in sensitivity rows | 1,000 | pass |
| branch shock pairing | identical hashes | pass |
| sensitivity retained shocks | identical to primary | pass |
| CPU-only boundary | `CUDA_VISIBLE_DEVICES=-1` | pass |

The run manifest records commit `f42a7efd313ef87cdad844c0b7b217cee39828f7`,
Python 3.11.15, NumPy 2.1.3, SciPy 1.17.1, conda environment `tfgpu`, fixed
seeds 2026071301-2026071305, CPU-only status, source hashes, command, wall time
7.26 seconds, and hashes for every output artifact.

## Sensitivities

- Replacing printed `h_0=0.53` with exact equal-hours
  `h_0=0.5343241705269638` changes no first-order sample moment beyond floating
  precision. In this log-linear system the relevant policy coefficients are
  invariant to that steady-level recalibration.
- Adding a 200-quarter burn-in while retaining exactly the same final 115
  shocks changes any pooled mean by at most 0.0040 divisible and 0.0044
  indivisible. Paper-timed capital correlations remain near the targets:
  0.0584 divisible and 0.0545 indivisible.
- These are explanatory robustness checks. They do not replace the primary
  no-burn-in, printed-`h_0` rows.

## Decision Table

| Decision | Primary criterion | Veto status | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| numerical implementation | pass | all numerical vetoes pass | independent implementation could share a derivation mistake | read-only material result review | scientific truth |
| timing hypothesis | strong support | paired bootstrap and target compatibility pass in both branches | modern first-order and centered-log-law transfer | same-object Dynare cross-check | paper typo or code error as final truth |
| first-order reconstruction | complete with limits | none | Hansen's finite-neighborhood algorithm unrun | preserve as best reconstruction; choose same-object rung | exact replication |
| exact-`h_0` sensitivity | no material moment effect | shock/count checks pass | first-order invariance need not hold nonlinearly | no promotion | printed value is erroneous |
| burn-in sensitivity | robust | shock/count checks pass | original initialization unknown | retain as explanatory evidence | original protocol recovered |

## Negative-Result Classification

There is no implementation, numerical-diagnostic, or timing-hypothesis failure
in this run. What remains missing is same-object evidence: neither the pinned
Dynare file nor Hansen's original finite-neighborhood approximation was run.
That is a method/evidence gap, not evidence against indivisible labor and not a
reason to discard the timing reconstruction.

## Post-Run Red Team

- Strongest alternative explanation: the modern first-order solution and
  centered log shock could reproduce Hansen's rounded table while differing
  from the original finite-neighborhood quadratic approximation in ways not
  visible in these moments.
- Result that would overturn the timing conclusion: a correctly instrumented
  same-object Dynare run or source-faithful original-method reconstruction in
  which beginning-of-period capital does not improve the fixed paired
  contrast.
- Weakest evidence: Hansen's target bands are reconstructed from rounded means
  and reported across-simulation SDs. They are approximate compatibility bands,
  not confidence intervals for a true population parameter.
- Most plausible current explanation: the original paper and first-order
  equilibrium are consistent; the third-party helper compares output to
  end-of-period rather than production-period capital.

## Artifact Integrity

The full run contains 3,000 raw JSONL rows plus the required manifest,
defaults, policies, seed manifest, primary table, timing diagnostics,
sensitivities, validation report, decision table, and red-team note. All ten
manifest hashes were independently recomputed and matched. Retrieved source
hashes remain unchanged:

- paper: `efaa8741ea20807212bdbad14a123ea2e94b5637ed124bc078709ae3ebcf00c1`;
- pinned model: `e2ce4e5faf0ce7392299c5636fe6222576fb8ca8c75b2799a8937011c642dcc3`;
- helper: `656f76aff86f3f3738853b589df5f17cd102d8962e86f02ca81e234d5a823280`.

## Review And Handoff

One fresh independent read-only material review returned `AGREE`. It checked
the linear policy, shock timing, first-order investment identity, paper/code
capital shift, HP filtering, paired stratified bootstrap, target bands, all
3,000 raw rows, every batch and pooled aggregate, all ten batch `D` signs, all
ten focused tests, and refreshed manifest hashes. It found no remaining
material numerical or scientific defect. The review preserves the residual
limits already stated here: this is a centered-log modern first-order
reconstruction, not Hansen's original algorithm or an executed same-object
Dynare comparison, and the paper-target bands are approximate.

The smallest same-object next rung is a bounded Dynare execution that exports
both `k(-1)`-equivalent and current-`k` series
under the same fixed shocks and manual HP measurement. A read-only environment
check found Debian Dynare 5.0 already installed under Octave 6.4.0 at
`/usr/lib/dynare/matlab`; only a `dynare` shell wrapper is absent from `PATH`.
The cross-check therefore needs no installation or new authority if it remains
a short CPU-local generated-copy run. A source-faithful reconstruction of
Hansen's original Kydland-Prescott procedure is a separate, higher-cost method
branch. No exact-replication, paper-error, final-truth, universal-controller,
product-readiness, publication, or default promotion claim is authorized.
