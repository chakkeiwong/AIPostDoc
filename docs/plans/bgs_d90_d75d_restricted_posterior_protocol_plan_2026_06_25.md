# BGS D90 D75-D Restricted Posterior Protocol Plan

Date: 2026-06-25

## Objective

Execute the D90 frontier from D89:

```text
D90_D75D_RESTRICTED_POSTERIOR_PROTOCOL_OR_CBL_OBSERVATION_STATE_REPAIR_DECISION
```

The default path is the D80 Option B posterior protocol for the D75-D restricted
candidate. A new H2/H3 or active-`lamb_cbl` branch is legitimate only if the
runtime evidence or source/code inspection first nominates a source-backed CBL
observation/state-contract repair.

Overall endpoint for this supervised run:

- final package-local code and a senior-PI-readable final report if final gates pass; or
- a D90 resolved-or-blocked phase report with exact remaining blockers and next source-backed nodes.

Do not call a D90 phase close "overall goal achieved" unless the final code and
final document gates below pass.

## Entry Conditions

| condition | status |
| --- | --- |
| D89 closes H2/H3 sampler branching as weak-identification/nonidentification evidence | satisfied |
| D89 recommends return to D75-D restricted posterior protocol | satisfied |
| D75-D `.mod` exists | to be checked by runner |
| D75-D finite/PD mode exists | to be checked by runner |
| D75-D data exists | to be checked by runner |
| D76 restricted pydsge YAML exists | to be checked by runner |
| D76 objective accounting remains in near-bridge band | to be rechecked from recorded D76 evidence |
| `lamb_cbl=0.149` fixed/profiled nonclaim acknowledged | required |

## Evidence Contract

Question:
: Can the leading D75-D restricted candidate produce bounded, repeatable,
  finite posterior-chain evidence strong enough to support a restricted
  posterior diagnostic report, or does it expose a new legitimate runtime/source
  blocker that must be repaired before posterior interpretation?

Baseline/comparators:
: D75-D finite/PD mode and D77 MH200 readiness pass; D76 pydsge/Dynare
  objective-accounting bridge; D80 Option B posterior protocol; D89 decision
  against blind H2/H3 sampler branching.

Primary promotion/pass criteria:
: Stage B1 passes if two package-local Dynare chains generate 2,500 draws each,
  leaving 2,000 retained diagnostic draws per chain after a runner-applied 20
  percent burn-in. The fresh chain files must be finite in `x2` and `logpo2`,
  have plausible nondegenerate acceptance, and compute diagnostics without stale
  artifact contamination.
  Stage B2 may be run only if B1 passes or if a source-backed, predeclared
  proposal-scale repair is justified by B1. Restricted posterior diagnostic
  readiness requires B2-level diagnostics, not B1 alone.

Veto diagnostics:
: missing/stale chain files, nonfinite samples/log posterior, degenerate
  acceptance, Dynare parser/runtime failure, chain-file dimension mismatch, bad
  split R-hat/ESS after the declared budget, objective-accounting drift outside
  the D76 band, or any attempt to treat fixed/profiled `lamb_cbl` as estimated.

Explanatory diagnostics:
: split R-hat, simple autocorrelation ESS, acceptance, log-posterior ranges,
  covariance eigenvalues, top R-hat offenders, and runtime logs.

Nonclaims even if B1/B2 pass:
: no active `lamb_cbl` posterior, no full 54-row BGS model, no unique BGS truth,
  no shock extraction, no counterfactual readiness, no QE/CBL headline
  replication, no pydsge-Dynare equivalence, and no H2/H3 model choice.

Artifact preserving result:
: D90 package
  `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d90_d75d_restricted_posterior_protocol_2026_06_25/`
  with package-local inputs, runner, logs, diagnostics, node cards, phase close
  record, gap ledger, and senior-PI readout.

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | promotion status |
| --- | --- | --- | --- | --- | --- |
| D75-D restricted candidate | D75-D/D76/D77/D80/D89 | best finite/PD restricted positive anchor after H2/H3 geometry block | restricted model overinterpreted as full BGS | nonclaim carried in plan/report and artifact metadata | baseline |
| fixed/profiled `lamb_cbl=0.149` | BGS source estimate and D75-D finite sensitivity | active `lamb_cbl` repeatedly produced nonfinite boundary Hessian | posterior claims ignore fixed parameter uncertainty | mode/estimated-parameter count and removed-row ledger | reviewed restriction |
| `mode_compute=0` from saved mode | D77 readiness runner | posterior diagnostics should start from accepted finite/PD D75-D mode | stale or wrong mode file used | copy fresh mode locally and check 45D finite/PD | reviewed default |
| `lik_init=1`, `prefilter=0`, `nobs=187` | D75/D76 objective bridge | matches near-bridge evidence and D75-D `.mod` settings | objective drift due to changed likelihood semantics | runner records options and compares D76 objective band | reviewed default |
| B1: 2 chains x 2,500 generated / 2,000 retained diagnostic draws | D80 Option B protocol | enough to test mechanics, reproducibility, and obvious convergence failure; runner-applied burn-in avoids ambiguity in Dynare saved-chain semantics | treated as convergence proof | B1 cannot promote final posterior validity | baseline diagnostic |
| B2: 4 chains x about 28,572 generated / 20,000 retained diagnostic draws if B1 passes | D80 Option B protocol | first real diagnostic posterior rung; runner-applied burn-in avoids ambiguity in Dynare saved-chain semantics | over-budget or poor B1 makes B2 meaningless | run only after B1 gate and record budget status | conditional hypothesis |
| RWMH normal default unless repaired | Dynare default and D77/D80 | D75-D has no H2/H3 sampler-geometry blocker yet | scale mismatch causes poor acceptance | B1 acceptance and R-hat/top-offender diagnostics | baseline |
| small `mh_jscale` grid if B1 acceptance bad | D80 protocol | repair only proposal scale, not model structure | blind tuning masquerades as science | grid limited and recorded; no final claims from grid alone | conditional repair |
| B2 `mh_jscale=0.20` after grid | D90 grid run `0320` | target-band acceptance around 37.5-38.6 percent and clean fresh artifacts; closer to the stated 30 percent center than `0.15` | one short grid can still be noisy and does not prove convergence | B2 R-hat/ESS and fresh-artifact gates can veto | grid-nominated conditional repair |
| Octave-native `rand`/`randn` seeding | D90 runtime repair after `set_dynare_seed` failed on missing `isint` | preserves reproducibility without editing installed Dynare | may not set every Dynare internal RNG stream identically to MATLAB | runner records seed and runtime logs | package-local runtime repair |
| direct generated-driver execution with `lyapunov_db` | D85 clean replay repaired the same Octave/Dynare `exit -11`/missing fresh `results.mat` class by patching generated `driver.m` only | D90 B1 wrote finite chains, posterior tables, `mh_mode`, and history but exited `-11` before fresh `results.mat`; the closest proven delta is a package-local generated-driver backend repair | could hide a true model failure if used after nonfinite chains or parser failure | require fresh finite chains, fresh `results.mat`, recorded driver path, and no source `.mod`/YAML/data edits | package-local runtime repair |

## Skeptical Plan Audit

Wrong-baseline risk:
: PASS with guard. D90 uses D75-D as the D89-recommended positive anchor, not
  H2/H3 paper-zero candidates or obsolete D63/D64 controls.

Proxy-metric risk:
: PASS with guard. B1 finite chains and acceptance are mechanics/reproducibility
  evidence only. B1 cannot certify posterior validity. B2 diagnostics are still
  restricted-posterior diagnostics, not final BGS truth.

Hidden-assumption risk:
: PASS with guard. The plan explicitly records `lamb_cbl` fixed/profiled,
  45-row restriction, `lik_init=1`, `prefilter=0`, and no estimated measurement
  errors as assumptions inherited from D75-D/D76.

Stale-context risk:
: PASS with guard. The runner must check source artifact existence, copy inputs
  into D90 local inputs, require fresh chain timestamps, and write logs.

Environment mismatch risk:
: PASS with guard. Use package-local copies, `/usr/bin/dynare-preprocessor`,
  Octave plus `/usr/lib/dynare/matlab`, and process-group timeouts. No installed
  Dynare edits.

Artifact-answer risk:
: PASS with guard. The required diagnostics directly answer whether D75-D can
  move from MH200 readiness to a posterior-protocol rung; report artifacts must
  name exact remaining blockers rather than artifact counts.

Audit verdict:
: PASS to execute bounded package-local D90 diagnostics.

## Execution Ladder

1. Create D90 package-local inputs from D75-D/D76/D77.
2. Run source/pre-run checks and record artifact hashes.
3. Build B1 two-chain variants from the D75-D `.mod`, saved mode, and data.
4. Run parser and process-safe direct Dynare/Octave for B1.
5. If front-door Dynare reaches chain/posterior output but exits `-11` before a
   fresh `results.mat`, rerun through generated-driver execution using the D85
   `lyapunov_db` package-local driver patch.
6. Inspect fresh chain files for finite samples, log posterior, acceptance, split
   R-hat, simple ESS, and top offenders.
7. If B1 fails because of a fixable package/runtime issue, repair package-local
   code and rerun focused checks.
8. If B1 fails because of model geometry or posterior diagnostics, create node
   cards and stop or expand only source-backed nodes.
9. If B1 passes and budget allows, run B2 or a predeclared proposal-scale repair
   grid followed by B2.
10. If B2 produces finite target-acceptance chains but fails R-hat/ESS, inspect
   source/code transforms for top offenders before proposing another chain
   length or sampler branch. In particular, check whether `rootb1/rootb2`
   failures are label-symmetry artifacts because the source uses only
   `rootb1+rootb2` and `-rootb1*rootb2`.
11. Write D90 close record, gap ledger, senior-PI readout, and patch the master
   program.

## Allowed

- Package-local copies, variants, scripts, logs, and diagnostics.
- Bounded Dynare and pydsge inspection commands needed for D90 gates.
- Source/code inspection.
- Source-backed hypothesis/node cards.
- Claude read-only review if a material ambiguity remains after local audit.

## Forbidden

- Source YAML/data/model edits.
- Installed Dynare or pydsge source edits.
- Branch deletion.
- Unbounded posterior/MCMC.
- Shock extraction or counterfactuals.
- Final BGS truth, QE/CBL headline, or full 54-row claims unless final gates pass.
- Treating a D90 phase report as overall project completion.
- Blind optimizer/sampler branching without source/code repair rationale.

## Final Code Gate

Pass only if there is runnable package-local Dynare or pydsge/Dynare matching
code, finite/PD mode/covariance or clearly justified alternative gate, bounded
posterior mechanics diagnostics, documented parameter/observable/data mapping,
and exact nonclaims.

## Final Document Gate

Pass only if the senior-PI-readable report names current best code artifact
paths, source/code delta reasoning for each repaired or blocked dimension,
posterior diagnostics and limitations, and remaining blockers without
governance-only or artifact-count-only progress claims.

## Close Conditions

At close, produce one:

```text
D90_RESTRICTED_D75D_POSTERIOR_DIAGNOSTIC_READY_WITH_NONCLAIMS
D90_RESTRICTED_D75D_POSTERIOR_PROTOCOL_BLOCKED_WITH_EXACT_RUNTIME_OR_GEOMETRY_BLOCKER
D90_SOURCE_BACKED_CBL_OBSERVATION_STATE_REPAIR_NOMINATED_FOR_NEXT_PHASE
D90_FINAL_CODE_AND_DOC_GATE_PASS_WITH_RESTRICTED_NONCLAIMS
```

Unless `D90_FINAL_CODE_AND_DOC_GATE_PASS_WITH_RESTRICTED_NONCLAIMS` is reached,
this is a phase close only, not overall BGS completion.
