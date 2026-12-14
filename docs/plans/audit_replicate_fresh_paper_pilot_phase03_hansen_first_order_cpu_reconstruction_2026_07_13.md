# Fresh-Paper Pilot Phase 03: Hansen First-Order CPU Reconstruction

Date: 2026-07-13

Status: `REVIEWED_COMPLETE_WITH_LIMITS`

Parent:
`docs/plans/audit_replicate_academic_science_pivot_master_program_2026_07_13.md`

## Phase Objective

Build and execute a small independent CPU-only first-order reconstruction of
Hansen's divisible and indivisible economies, validate its numerical
mechanics, and test the preregistered capital-timing hypothesis before any
Dynare installation or exact-replication claim.

## Entry Conditions Inherited From Phase 02

- The primary paper and bounded depth-1 technical sources are durably captured.
- Equations (1)-(14), Appendix (A.1)-(A.7), notation, derivations, calibration,
  HP objective, and Table 1 protocol have stable IDs.
- The pinned third-party code is statically aligned but unexecuted.
- Material differences are explicit: capital timing, technology law, solution
  algorithm, rounded h0, seed, initialization, and filter implementation.
- One skeptical Phase 02 source-code alignment review returns no unresolved
  material defect in this plan's baseline, comparator, or diagnostics.

## Skeptical Preflight

Run immediately before implementation. It must confirm:

- **Baseline:** Hansen's PDF Table 1 and printed timing, not the pinned-code
  header or a generic RBC result.
- **Proxy boundary:** solver residuals, test counts, and closeness of most
  moments are engineering/explanatory evidence; none proves exact replication.
- **Fair comparison:** both labor branches use identical parameters, shocks,
  sample lengths, filter, seeds, and moment estimators.
- **Method label:** the run is a modern first-order reconstruction, not
  Hansen's finite-neighborhood Kydland-Prescott approximation.
- **Artifact fitness:** every command writes a run manifest, raw batch moments,
  aggregate table, diagnostic table, and result note.
- **Stop boundary:** no install, GPU, retrieved-original edit, broad sweep, or
  command expected to exceed 15 minutes.

If any check fails, patch this plan before implementation.

## Scientific Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can an independently derived first-order implementation produce valid paired Table 1-style samples, and does using paper-timed beginning-of-period capital explain the near-zero capital correlation better than the pinned code's end-of-period capital? |
| Exact baseline | Hansen (1985), Table 1 artificial-economy means and across-simulation SDs; equations (1)-(14); footnotes 15-18. |
| Engineering baseline | Analytic steady states and source-led linearized equilibrium conditions, independently implemented without importing generated Dynare output. |
| Primary pass criterion | Both branch policies are stable; steady-state and linear-equilibrium residuals pass; HP first-order conditions pass; paired deterministic reruns are byte-stable; and complete 100 x 115 Table 1-style artifacts exist for every declared seed batch. |
| Timing estimand | Hansen reports capital-correlation means 0.06 divisible and 0.05 indivisible, each with across-replication sample SD 0.07 from 100 simulations and values rounded to 0.01. Treat each printed target as an estimated mean, not truth. Its preregistered approximate compatibility band is target +/- (t_(0.975,99) * 0.07 / sqrt(100) + 0.005), where t_(0.975,99)=1.9842169515. The half-width is 0.0188895187: divisible [0.0411104813, 0.0788895187], indivisible [0.0311104813, 0.0688895187]. For interval I define dist(x,I)=0 inside I and distance to the nearest endpoint otherwise. For each branch e and batch b, D[e,b] = dist(mean(r_paper[e,b]), I[e]) - dist(mean(r_code[e,b]), I[e]); negative favors paper timing. The pooled D uses all 500 paired replications with equal batch weight. |
| Timing uncertainty | Compute 95% percentile paired-bootstrap CIs for every batch D and pooled D by resampling (r_paper, r_code) pairs together. Pooled resampling is stratified within each of the five 100-replication batches, then gives every batch weight 1/5. Use exactly 9,999 bootstrap draws with fixed seeds 2026071391-2026071395 for divisible batches, 2026071401-2026071405 for indivisible batches, 2026071491 for divisible pooled, and 2026071492 for indivisible pooled. Use NumPy's linear quantile interpolation at 0.025 and 0.975. The same resamples give pooled 95% CIs for each timing-specific mean correlation. The target bands are approximate compatibility bands, not confidence intervals for a true paper parameter. |
| Timing decision | Define directional support for a branch as pooled upper CI(D)<0 and D<0 in at least four of that branch's five batches; the qualifying batch indices are reported separately for each branch and need not be the same. Define directional rejection as pooled lower CI(D)>=0 and D>=0 in at least four batches. Apply these disjoint predicates in order: STRONG_SUPPORT if both branches have directional support, all five D values are negative in both branches, and each pooled paper-timed mean-correlation CI intersects its branch's published-target compatibility band; WEAK_SUPPORT if not strong and both branches have directional support; REJECTED if both branches have directional rejection; MIXED if exactly one branch has directional support and the other has directional rejection; INCONCLUSIVE otherwise. No result is upgraded by non-capital moment closeness. |
| Numerical vetoes | non-finite output; stable policy root not unique; steady-state residual > 1e-10; linear-equilibrium coefficient residual > 1e-9; finite-difference equilibrium Jacobian residual > 1e-7; HP normal-equation residual > 1e-10 relative; branch shock paths differ; deterministic rerun differs; primary pre-first-shock state `(k_0,z_-1)` is not exactly zero log deviation; primary and exact-`h_0` generated/discarded/retained counts are not 115/0/115; burn-in counts are not 315/200/115; either sensitivity's retained shocks differ from primary; or any batch/replication/sample count differs. |
| Explanatory only | non-capital Table 1 closeness and published dispersion bands; exact-h0 sensitivity; burn-in sensitivity; speed; agreement with code comments. |
| Not concluded | exact replication, Hansen's original algorithm, paper typo, paper error, final scientific truth, universal controller capability, or product readiness. |
| Preserved result | run directory plus Phase 03 result note and next-phase same-object/best-reconstruction plan. |

## Baseline Ladder

1. **L0 analytic:** reproduce q, B, branch steady hours, exact equal-hours h0,
   and all static equilibrium residuals.
2. **L1 linear policy:** solve the source-derived first-order rational
   expectations system; verify stability and coefficient residuals.
3. **L2 smoke:** two paired replications of 115 quarters, HP filter and all
   moment fields, deterministic rerun.
4. **L3 primary Monte Carlo:** five declared master seed batches, each with 100
   paired 115-quarter replications, printed h0=0.53, steady-state start,
   no discarded burn-in, paper-timed capital as the primary Table 1 object.
5. **L4 timing diagnostic:** on the identical simulated paths, also report
   code-timed end-of-period capital, the preregistered target-band loss
   contrasts, and paired-bootstrap uncertainty.
6. **L5 explanatory sensitivities:** exact-equal-hours h0 and a declared
   200-quarter burn-in. These cannot replace L3.

The ladder stops at the first numerical veto until repaired. L5 runs only
after L0-L4 pass.

## Default And Assumption Audit

| Choice | Provenance | Justification | Failure mode | Earliest diagnostic | Promotion status |
| --- | --- | --- | --- | --- | --- |
| Python 3.11, NumPy 2.1.3, SciPy 1.17.1 | current CPU environment | installed, bounded, independent of Dynare | library or solver misuse | analytic residual tests | convenience environment |
| analytic first-order log deviations | paper FOCs plus code's intended order-1 route | smallest discriminating reconstruction | differs from 1985 finite-neighborhood method | explicit method nonclaim and later cross-method branch | baseline |
| centered log technology AR(1) | local form of paper eq. (4), pinned-code route | first-order comparison | hides level/distribution difference | keep paper-law sensitivity out of primary | hypothesis |
| epsilon ~ Normal(0, 0.00712^2) | pinned code and modern first-order convention | reproducible centered shock | not Hansen's positive level innovation | label and later law sensitivity | baseline |
| printed h0=0.53 | paper Section 4 | same printed comparator | rounded hours mismatch | L0 plus L5 exact-root sensitivity | primary baseline |
| steady-state initialization, no burn-in | pinned code appearance; paper silent | closest static code interpretation | transients affect 115-quarter moments | set `(k_0,z_-1)=(0,0)`, apply the first innovation before period-0 decisions, and run L5 burn-in sensitivity | unknown/convenience |
| two-sided HP, LAMBDA=1600 | Hansen footnote 18 and HP source | exact stated objective | endpoint implementation differs | normal-equation residual and fixed-vector test | reviewed default |
| sample SD with n-1 denominator | paper says sample SD; pinned code uses default sample SD | direct protocol reading | historical implementation used another convention | report formula and sensitivity if material | reviewed default |
| five master seed batches | repository Monte Carlo policy | exposes one-seed fragility cheaply | batches are accidentally coupled | seed manifest and paired-path hashes | reviewed default |
| seeds 2026071301-2026071305 | plan-local deterministic choice | reproducibility; no scientific privilege | favorable seed selection | fixed before results, all batches reported | convenience choice |
| paired shocks across branches | fair comparator discipline | reduces comparison noise | branch-specific shock draws bias comparison | hash shock arrays per batch | reviewed default |
| published-target compatibility band | Hansen Table 1 mean, across-simulation SD, n=100, and two-decimal reporting | does not treat the printed Monte Carlo mean as exact | normal approximation or rounding envelope is imperfect | report the formula and keep it an approximate compatibility device | reviewed primary diagnostic |
| 9,999-draw paired bootstrap | uncertainty for a non-smooth paired loss contrast | preserves pairing and avoids a derivative at the target-band boundary | bootstrap instability or accidental unpaired resampling | fixed bootstrap seeds, paired-index tests, deterministic rerun | reviewed default |
| primary/sensitivity shock alignment | initialization diagnostic | isolates steady-start versus 200-quarter burn-in over the same retained 115 shocks | sensitivity changes both shocks and initialization | generate a separate 200-shock prefix and assert identical retained shock suffix | reviewed default |
| burn-in prefix seed | deterministic `SeedSequence([batch_seed, replication_index_zero_based, 200])` | creates a separate prefix without consuming or changing primary draws | hidden coupling or accidental suffix replacement | record prefix seed components and compare retained shock bytes | convenience choice |
| ordinary Monte Carlo mean CI | Student `t` interval with `n-1` degrees of freedom | reports finite-replication uncertainty using the recorded sample SD | normality is approximate | retain raw rows and distinguish this from the paired timing bootstrap | reviewed reporting default |
| exact-`h_0` moment sensitivity | same primary shocks, zero burn-in, independently solved policy at `h_0=0.5343241705...` | tests whether printed rounding matters beyond steady hours | sensitivity accidentally changes shocks or timing | exact retained-shock hashes and 115/0/115 count assertions | explanatory only |

No inherited choice becomes a project default from this run.

## Implementation Artifacts

Generated implementation:

`docs/AIpostdoc/literature/hansen_1985_foundation_corpus_2026_07_13/08_foundation_model/generated_reference/hansen_first_order_reconstruction.py`

Generated focused tests:

`docs/AIpostdoc/literature/hansen_1985_foundation_corpus_2026_07_13/08_foundation_model/generated_reference/test_hansen_first_order_reconstruction.py`

Run root:

`docs/AIpostdoc/literature/hansen_1985_foundation_corpus_2026_07_13/08_foundation_model/runs/phase03_first_order_cpu_2026_07_13/`

Required outputs:

- `run_manifest.json`;
- `defaults_and_assumptions.json`;
- `steady_state_and_policy.json`;
- `seed_manifest.json`;
- `raw_replication_moments.jsonl`;
- `table1_reconstruction.csv`;
- `capital_timing_diagnostic.csv`;
- `sensitivity_results.csv`;
- `validation_report.json`;
- `decision_table.md`;
- `post_run_red_team.md`.

Every raw primary row records branch, batch seed, replication index,
pre-first-shock state, generated/discarded/retained counts, and both capital
correlations. Exact-`h_0` and burn-in sensitivity rows are separately labeled,
use the identical retained shocks, and cannot enter primary aggregation.

Retrieved originals remain unchanged.

## Exact Commands

Environment inventory:

```bash
CUDA_VISIBLE_DEVICES=-1 python3 -c "import sys, numpy, scipy; print(sys.version); print(numpy.__version__); print(scipy.__version__)"
```

Focused tests:

```bash
CUDA_VISIBLE_DEVICES=-1 python3 -m unittest docs.AIpostdoc.literature.hansen_1985_foundation_corpus_2026_07_13.08_foundation_model.generated_reference.test_hansen_first_order_reconstruction
```

If dotted discovery is invalid because `08_foundation_model` is not a Python
identifier, use the exact file path:

```bash
CUDA_VISIBLE_DEVICES=-1 python3 docs/AIpostdoc/literature/hansen_1985_foundation_corpus_2026_07_13/08_foundation_model/generated_reference/test_hansen_first_order_reconstruction.py
```

Smoke:

```bash
CUDA_VISIBLE_DEVICES=-1 python3 docs/AIpostdoc/literature/hansen_1985_foundation_corpus_2026_07_13/08_foundation_model/generated_reference/hansen_first_order_reconstruction.py --mode smoke --seeds 2026071301 --replications 2 --periods 115 --output-dir docs/AIpostdoc/literature/hansen_1985_foundation_corpus_2026_07_13/08_foundation_model/runs/phase03_first_order_cpu_2026_07_13/smoke
```

Primary plus sensitivities:

```bash
CUDA_VISIBLE_DEVICES=-1 python3 docs/AIpostdoc/literature/hansen_1985_foundation_corpus_2026_07_13/08_foundation_model/generated_reference/hansen_first_order_reconstruction.py --mode full --seeds 2026071301,2026071302,2026071303,2026071304,2026071305 --replications 100 --periods 115 --burn-in-sensitivity 200 --output-dir docs/AIpostdoc/literature/hansen_1985_foundation_corpus_2026_07_13/08_foundation_model/runs/phase03_first_order_cpu_2026_07_13/full
```

Every command is CPU-only with GPU devices intentionally hidden.

## Required Checks

- Independent hand-calculated steady-state values match the implementation.
- Finite-difference residual checks agree with analytic linear coefficients.
- Policy selection is stable and unique among candidate roots inspected.
- The HP solution satisfies (I + LAMBDA*D'*D)*s = x.
- Applying the filter to a constant and a linear trend gives zero cycle to
  numerical tolerance.
- Branch simulations consume identical shock arrays.
- Paper-timed and code-timed capital series differ only by the declared shift.
- Each batch reports sample-statistic SD, Monte Carlo SE = SD/sqrt(100), and a
  95% Monte Carlo CI for its mean; pooled results state their aggregation.
- Each timing contrast reports its paired-bootstrap seed, draw count, batch
  signs, pooled stratification rule, and 95% CI.
- Primary and exact-`h_0` manifests assert zero log-deviation `(k_0,z_-1)`
  initialization and counts 115/0/115. Burn-in sensitivity manifests assert
  counts 315/200/115. Both sensitivities assert exact equality between their
  retained 115 shocks and the corresponding primary shock array.
- Repeating smoke with the same seed produces identical hashes.
- JSON/JSONL/CSV schemas and counts validate.
- `git diff --check`, both mission-control validators, and corpus manifest
  parsing pass.

## Pre-Mortem

- **Passes while misleading:** most moments look close because the shock scale
  was calibrated to output. Defense: output closeness is explanatory and
  timing is preregistered independently.
- **Fails for implementation reasons:** unstable or wrong rational-expectations
  root. Defense: coefficient residuals, root enumeration, and impulse sanity
  before Monte Carlo.
- **Fails for method reasons:** modern first-order rules differ from Hansen's
  finite-neighborhood quadratic approximation. Defense: classify separately;
  do not infer evidence against indivisible labor.
- **Fails for protocol reasons:** filter endpoints, transients, or seeds drive
  sample moments. Defense: HP tests, burn-in sensitivity, and five batches.
- **Timing appears supported spuriously:** array slicing changes sample length.
  Defense: both capital series retain 115 observations using the simulated
  initial state and terminal next capital, with explicit index tests.
- **Timing appears supported because the paper target is treated as exact:**
  defense: use the preregistered target compatibility bands and paired
  bootstrap contrast, and label the bands approximate rather than truth.
- **Burn-in sensitivity contaminates the primary:** defense: separate row
  classes plus exact initialization, count, and retained-shock assertions.

## Forbidden Claims And Actions

- No edit to any retrieved PDF, metadata record, `.mod`, helper, or README.
- No Dynare/package install, GPU, broad sweep, or command over 15 minutes.
- No tuning seeds, parameters, burn-in, or tolerances after seeing closeness.
- No replacement of printed h0 or paper-timed capital in the primary row.
- No exact-replication, paper-typo, paper-error, scientific-truth,
  product-readiness, or universal-capability claim.

## Phase Result And Decision Table

The result must separate:

| Decision | Primary criterion | Veto status | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| numerical implementation | pass/fail | explicit | solver/filter correctness | repair or continue | scientific result |
| timing hypothesis | strong/weak/mixed/rejected/inconclusive | explicit | solution/protocol transfer | same-object cross-check | paper typo |
| first-order reconstruction | complete/partial/failed | explicit | method and shock-law identity | Phase 04 | exact replication |

Negative results must distinguish implementation failure, protocol/tuning
failure, method mismatch, and evidence against the timing hypothesis.

## Exact Next-Phase Handoff

Phase 04 may begin only after:

- all Phase 03 required artifacts exist;
- no numerical veto remains;
- the timing decision is classified without overclaim;
- a same-object ladder states whether to request Dynare installation, reproduce
  the original Kydland-Prescott approximation, test the paper level shock law,
  or combine those routes;
- one material result review checks the actual numerical artifacts.

## Stop Conditions

- Any numerical veto persists after one focused repair.
- The stable rational-expectations solution is non-unique or cannot be selected
  from source-grounded criteria.
- A needed action crosses Tier C: install, GPU, >15 minute command, retrieved
  source mutation, external disclosure, or publication.
- Concurrent work overlaps a Phase 03-owned implementation or run artifact.
- The evidence contract would need to change after results are observed.

## Close Status

The fixed run completed with all numerical vetoes passing and the
preregistered timing classifier returning `STRONG_SUPPORT`. One independent
read-only material review checked the policy, timing, measurement, all 3,000
raw rows, aggregate tables, paired contrasts, ten focused tests, and manifest
hashes, then returned `AGREE`. The reviewed result is preserved at
`docs/AIpostdoc/results/audit_replicate_fresh_paper_pilot_phase03_hansen_first_order_cpu_reconstruction_2026_07_13.md`.

Phase 04 is unlocked only as a bounded generated-copy Dynare 5.0 same-object
cross-check. Phase 03 does not establish Hansen's original algorithm, exact
replication, paper error, final scientific truth, or a project default.
