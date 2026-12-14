# Hansen Phase 04 Dynare 5 Same-Object Cross-Check Result

Date: 2026-07-13

Status: `REVIEWED_COMPLETE_WITH_LIMITS`

Plan:
`docs/plans/audit_replicate_fresh_paper_pilot_phase04_hansen_dynare5_same_object_crosscheck_2026_07_13.md`

Canonical run:
`docs/AIpostdoc/literature/hansen_1985_foundation_corpus_2026_07_13/08_foundation_model/runs/phase04_dynare5_same_object_2026_07_13/full/`

This is the consolidated experiment result, run manifest readout, decision
table, repair record, post-run red team, and restart record. It executes
generated copies of the pinned third-party model under installed Dynare 5.0;
it is not Hansen's original algorithm, author-runtime identity, Dynare 7.1
identity, or exact replication.

## Scientific Verdict

The bounded same-source-object cross-check returns:

```text
SAME_OBJECT_SUPPORT
```

Dynare 5's first-order decision rules and fixed-shock paths agree with the
independently derived Phase 03 reconstruction to floating-point precision.
Under both labor branches, the production-period beginning-of-period capital
series reproduces Hansen's near-zero Table 1 correlation, while the current
end-of-period capital choice produces a correlation near 0.36.

| Branch | Hansen mean | Paper-timed Dynare 5 mean (95% paired-bootstrap CI) | Current-code Dynare 5 mean (95% paired-bootstrap CI) | Paired loss contrast D (95% CI) |
| --- | ---: | ---: | ---: | ---: |
| divisible | 0.06 | 0.0607 [0.0551, 0.0664] | 0.3583 [0.3549, 0.3616] | -0.2794 [-0.2827, -0.2761] |
| indivisible | 0.05 | 0.0573 [0.0517, 0.0627] | 0.3587 [0.3555, 0.3619] | -0.2898 [-0.2930, -0.2866] |

All five fixed batches have negative `D` in both branches. Both pooled upper
confidence limits for `D` are below zero, and both paper-timed pooled
confidence intervals intersect the preregistered approximate Hansen target
bands. The reused Phase 03 classifier therefore remains `STRONG_SUPPORT`.

This is materially stronger than Phase 03 alone: the public third-party model
source was preprocessed and solved by Dynare 5, its direct `simult_` paths were
exported under the exact Phase 03 shocks, and those paths independently
confirm the timing mechanism. It still does not prove that the paper contains
a typo or that the code is erroneous in every intended interpretation.

## Same-Object Alignment

Generated copies preserve the pinned model prefix and calibration. The only
economic branch transformation is the pinned macro value
`indivisible_labor=0/1`; the original stochastic-simulation/reporting tail is
replaced by a fixed-shock diagnostic tail. The retrieved `.mod` and helper
remain byte unchanged.

| Check | Divisible | Indivisible | Status |
| --- | ---: | ---: | --- |
| Dynare unstable eigenvalues / forward variables | 2 / 2 | 2 / 2 | pass |
| Dynare `check` info | 0 | 0 | pass |
| steady-state maximum absolute difference | 3.55e-15 | 0 | pass, <= 1e-12 |
| maximum path difference versus Phase 03 | 9.49e-15 | 2.29e-14 | pass, <= 1e-8 |
| capital-shift maximum absolute difference | 0 | 0 | pass, <= 1e-10 |
| Octave versus external HP-cycle difference | 1.09e-13 | 1.17e-13 | pass, <= 1e-8 |

The maximum path discrepancy is in the first-order investment measurement and
is about 2.3e-14, far below the preregistered tolerance. The independent audit
compared all 13 stored moment fields across all 1,000 paired Phase 03/Phase 04
rows: the maximum difference was 1.81e-13. Across the 12 batch/pooled timing
rows, the maximum difference was 5.61e-15.

## Engineering Correctness Ledger

- Fourteen focused Phase 04 tests pass: source hashes; exact Phase 04 harness
  and focused-test provenance; reviewed Phase 03
  implementation/manifest pinning; positive and negative deterministic-rerun
  comparison cases; repository paths; generated-copy transformation; exact
  Phase 03 full shock hashes; representation classification and strict JSON;
  capital endpoint/indexing; policy targets; steady-state mapping; smoke shock
  shape/pairing; and the complete
  support/rejection/inconclusive/method-mismatch classifier.
- Dynare 5 reports two unstable roots for two forward-looking variables and a
  verified rank condition in both branches. Machine-readable `check` returns
  result 1 and info 0.
- Saved paths are unambiguously log levels: zero-shock paths equal
  `oo_.dr.ys`, and those values equal logs of the separately preserved level
  steady state. The alternative direct-deviation score is about 3.35.
- An innovation in shock row 1 affects observation 1; an innovation only in
  row 2 leaves observation 1 unchanged.
- Every simulated capital path retains `T+1=116` states. Paper timing uses
  states 0-114; current-code timing uses states 1-115; both contain exactly
  115 observations before filtering.
- Direct Octave/Dynare HP cycles agree with the external Python HP solution to
  about 1.2e-13, and the external normal-equation veto passes.
- Each canonical smoke/full invocation now performs two fresh Dynare solves and
  payload builds. Their durable comparison certificates record exact SHA-256
  equality for all 9 declared non-circular scientific payloads. Derived
  validation, decision, certificate, and manifest records are excluded from
  self-comparison to avoid circular hashing; all 13 final scientific artifacts,
  including the certificate, are integrity-covered by the run manifest.

## Numerical Validity Ledger

| Veto diagnostic | Observed | Status |
| --- | ---: | --- |
| retrieved model/helper hashes | exact pinned hashes | pass |
| reviewed Phase 03 reference implementation | live hash = manifest hash = `51b68918...8284` | pass |
| Phase 03 full shock manifest | exact five-array match | pass |
| determinacy/rank | 2 unstable for 2 forward; `check=1`, info 0 | pass |
| steady-state parity | max 3.55e-15 | pass |
| finite saved paths | all finite | pass |
| saved representation | log levels, unambiguous | pass |
| first innovation timing | observation 1 responds | pass |
| path parity | max 2.29e-14 | pass |
| capital shift | exact | pass |
| maximum external HP normal-equation residual across all rows | 1.01e-12 | pass, <= 1e-10 |
| Octave/Python HP parity | max 1.17e-13 | pass |
| raw rows | 1,000 | pass |
| batch signs | all ten negative | pass |
| fixed-execution rerun scientific payload hashes | 9/9 identical, durable certificate | pass |

The primary Phase 04 criterion passes in full.

## Helper Compatibility Limitation

The pinned `get_simul_replications.m` helper was exercised as an explanatory
witness after the generated tail wrote the expected binary layout. On this
Debian Dynare 5.0 installation, the helper fails before reading bytes because
its call

```text
ver_less_than(dynare_version,'5.0')
```

raises:

```text
You cannot compare a stable release to an unstable version of the same branch.
```

The exact error is preserved for both branches. This is a helper/runtime
version-comparator incompatibility, not a model solve, direct path, HP,
measurement, or timing failure. The plan preregistered helper agreement as
explanatory only and allowed a precise compatibility-failure record, so it
cannot veto or promote the scientific result. No retrieved helper was edited.

## Run Manifest

- Git commit: `f42a7efd313ef87cdad844c0b7b217cee39828f7`.
- Environment: conda `tfgpu`, Python 3.11.15, NumPy 2.1.3, SciPy 1.17.1,
  Octave 6.4.0, Dynare 5.0.
- CPU/GPU status: CPU-only; `CUDA_VISIBLE_DEVICES=-1` intentionally hid GPU
  devices before Python and Octave execution.
- Data version: N/A; model simulation using pinned public source hashes.
- Seeds: 2026071301-2026071305, 100 replications per seed, 115 periods.
- Runtime: about 12.8 seconds for the canonical full command, including both
  fixed executions.
- Outputs: 13 manifest-hashed scientific artifacts plus generated runtime logs
  and model-work directories under the canonical run.
- Plan and result paths are recorded in `run_manifest.json`.
- Exact execution code is bound in the manifest: Phase 04 harness SHA-256
  `32d8d4d62e4bda73fb11ac459f500caa48beb479b214739641ab232fa287385c`
  and focused-test SHA-256
  `e7c9d4ce6f992bbbc87a1fc646bf1cb73c4fce65d05a07ba52a98ad8f1286ee8`.

All 13 manifest artifact hashes were independently recomputed and matched. The
rerun certificate itself is manifest-hashed and records 9/9 core-payload
matches across two fresh executions. The live Phase 03 reference
implementation hash also matches its reviewed run-manifest declaration. The
manifest-declared Phase 04 harness and test hashes independently match their
live files, and both stayed unchanged across the two fixed executions and
final manifest write.
The corpus manifest has nine unique source IDs and all recorded local paths
exist.

## Decision Table

| Decision | Primary criterion | Veto status | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| Dynare 5 source-object execution | complete with limits | all primary vetoes clear | runtime differs from author/current Dynare | preserve as same-object cross-check | author-runtime or Dynare 7.1 identity |
| first-order policy/path alignment | pass | determinacy, steady, timing, HP, and path checks pass | shared first-order method may differ from 1985 method | use in reader-facing reconstruction | Hansen's original algorithm |
| capital-timing hypothesis | `SAME_OBJECT_SUPPORT` | all primary vetoes clear | rounded paper targets and original protocol details | independent result review, then pilot report | exact replication or paper error |
| pinned helper compatibility | failed on version comparator | explanatory only | Debian Dynare version suffix semantics | retain precise compatibility record | scientific rejection |
| exact replication | not established | original method/runtime unavailable | Kydland-Prescott finite-neighborhood algorithm and original shocks | optional later source-faithful method branch | final truth |

## Negative-Result Classification

There is no model-solve, determinacy, steady-state, path, measurement, HP,
timing, count, or reproducibility failure. The helper issue is a localized
runtime-compatibility failure. It neither weakens the same-object direct-path
evidence nor supports a claim about the original 1985 computation.

## Post-Run Red Team

- Strongest alternative explanation: Dynare 5 and Phase 03 agree because both
  implement the same modern first-order loglinear approximation. Hansen used a
  finite-neighborhood quadratic procedure, so this does not recover all
  original numerical details.
- Result that would overturn the timing conclusion: a valid source-faithful
  original-method or author-runtime reconstruction under paired measurement in
  which production-period capital does not improve the fixed target-band loss.
- Weakest evidence: Hansen's means and across-simulation dispersions are
  rounded, while the original random-number generator, seed, and initialization
  remain unknown.
- Most plausible scientific explanation: production at period `t` uses
  beginning-of-period `k_t`, while the pinned helper's current `k` row is the
  period-`t` choice `k_(t+1)`. The one-period index difference changes the
  output-capital correlation from about 0.06 to 0.36 without changing the
  capital volatility.

## Review And Handoff

One independent read-only material reviewer checked the generated
transformation, Dynare semantics and indexing, all 1,000 rows, Phase 03 parity,
all timing aggregates, HP and bootstrap calculations, classifier, helper
boundary, deterministic rerun certificate, exact Phase 03/04 implementation
hashes, all 13 manifest artifacts, and all 14 focused tests. The reviewer found
no remaining material scientific, code, or reproducibility defect and returned:

```text
VERDICT: AGREE
```

The durable review record is
`docs/reviews/audit_replicate_hansen_phase04_same_object_result_review_2026_07_13.md`.
The reviewer is an evidence witness, not scientific authority.

Phase 04 is reviewed complete with limits. The next scientific frontier is a
compact reader-facing Hansen pilot report and reproducible code package. A
source-faithful reconstruction of Hansen's original Kydland-Prescott procedure
remains a separate optional method branch; it is not required to state the
strongest current reconstruction honestly. No exact-replication, paper-error,
final-truth, universal-controller, product-readiness, publication, or default
promotion claim is authorized.
