# BGS D115 Dual-Lane Restricted Posterior And Full-54 Repair Plan

Date: 2026-06-26

## Phase Objective

D115 follows:

```text
D114_CURRENT_BEST_RESTRICTED_CANDIDATE_REPORT_READY_WITH_BLOCKERS
```

The senior PI decision is to pursue both legitimate frontiers:

```text
Lane A: restricted-candidate posterior protocol
Lane B: active lamb_cbl / full-54 source-backed restoration
```

These lanes must remain scientifically separate. Lane A asks whether the
current restricted candidate is empirically usable. Lane B asks whether the
restriction can be removed or narrowed. Success in one lane cannot certify the
other.

## Lane A Evidence Contract: Restricted Posterior Protocol

| field | contract |
| --- | --- |
| question | Can the D75-D/D76/D110 current-best restricted candidate support a real posterior protocol with acceptable diagnostics? |
| baseline/comparator | D114 current-best restricted candidate: D75-D/D76/D77, updated by D105-D113 mechanics evidence. |
| primary criterion | A bounded but serious posterior protocol with finite chains, recorded seeds, acceptance/mixing diagnostics, R-hat/ESS or closest available diagnostics, and explicit veto rules. |
| veto diagnostics | nonfinite log posterior, missing mode/covariance, broken sampler, unacceptable R-hat/ESS by declared thresholds, artifact overwrite ambiguity, or treating smoke diagnostics as convergence. |
| explanatory diagnostics | acceptance behavior, trace/range summaries, rank/split diagnostics, posterior mode proximity, parameter-block diagnostics, runtime manifest. |
| not concluded | restricted posterior success does not prove full 54-row BGS, active `lamb_cbl`, final BGS truth, shock/counterfactual readiness, or QE/CBL headline replication. |

## Lane B Evidence Contract: Active `lamb_cbl` / Full-54 Repair

| field | contract |
| --- | --- |
| question | Can the fixed/deferred rows, especially active `lamb_cbl`, be restored through source/code-backed model or parameterization evidence? |
| baseline/comparator | D114 current-best restricted candidate and historical active-`lamb_cbl` failures. |
| primary criterion | For each restored row or model change, a source/code hypothesis node plus bounded setup/mode/log-kernel diagnostic that improves or clarifies the blocker without source edits. |
| veto diagnostics | source-free runtime branching, source YAML/data/model edits, nonfinite setup with no localization, branch deletion, or claiming full BGS truth before all gates pass. |
| explanatory diagnostics | source paper/code anchors, local copied variant diffs, finite/PD mode checks, pydsge/Dynare mapping, log-kernel components, Hessian localization. |
| not concluded | a repair node does not by itself prove posterior validity, final code/doc readiness, shock/counterfactual readiness, or full model truth. |

## Further-Bug Intake Rule

New bugs discovered during D115 may be pursued without returning to the senior
PI only if all conditions hold:

1. The bug has a concrete failing artifact, source/code inconsistency, or
   diagnostic anomaly.
2. The bug is routed to Lane A or Lane B before runtime.
3. The proposed action is package-local and bounded.
4. The action has a clear evidence contract and stop condition.
5. The result cannot be used to certify the other lane unless that lane's gate
   also passes.

Use these dispositions:

```text
LANE_A_EXPAND_NOW
LANE_B_EXPAND_NOW
RECORD_AND_DEFER
STOP_AND_ESCALATE
```

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| mixing restricted posterior with full-model truth | PASS: lanes have separate evidence contracts and nonclaims. |
| blind scalar debugging | PASS: D113 rejected cheap scalar repair; new bugs require routed source/runtime evidence. |
| posterior smoke overclaiming | PASS: Lane A requires real posterior diagnostics and veto rules. |
| model restoration without source evidence | PASS: Lane B requires source/code hypothesis nodes before runtime. |
| never-ending debugging | PASS: each node must close as expand, defer, escalate, or accepted lane result. |
| phase close mistaken for overall completion | PASS: D115 is not overall project completion unless final code/doc gates pass. |

Audit verdict:

```text
D115_PLAN_AUDITED_DUAL_LANE_WITH_SEPARATE_EVIDENCE
```

## Initial Execution Order

1. Build D115 dual-lane ledger from D114 blockers.
2. Lane A preflight: verify restricted posterior artifacts, mode/covariance,
   sampler command, and diagnostic thresholds before long runtime.
3. Lane B preflight: rebuild active-`lamb_cbl` and full-54 blocker inventory
   from D75/D80-D89/D97-D114 evidence, then nominate the first source-backed
   restoration hypothesis.
4. Execute the first bounded node in each lane if preflights pass.
5. Write a D115 phase result that reports lane states separately.

## D115-A1 Concrete Lane A Work Order

Evidence contract:

| field | contract |
| --- | --- |
| question | Does the current D110 restricted pydsge mechanics surface support a longer bounded author-style DIME posterior diagnostic? |
| baseline/comparator | D110 64 walkers x 256 steps, finite `16384/16384`, accepted moves `5230`, max smoke split R-hat `1.3999056134183565`. |
| runtime | package-local copy of D76 restricted YAML/data/mode with D107 capital-shock convention and D105 dual sorted-root wrapper; no source edits. |
| primary pass criterion | finite log probabilities, accepted moves, max split R-hat no greater than `1.20`, and rough min ESS no lower than `96` on the active 45-dimensional restricted surface. |
| veto diagnostics | missing inputs, setup dimension mismatch, nonfinite projected mode, nonfinite chain log probabilities, zero movement, artifact overwrite ambiguity, or treating failed diagnostics as posterior validity. |
| explanatory diagnostics | watched parameter summaries, split R-hat table, rough ESS table, accepted moves, log-probability range, top-mixing blockers, run manifest. |
| not concluded | Even if D115-A1 passes, it does not certify full 54-row BGS, active `lamb_cbl`, shock/counterfactual readiness, QE/CBL headline replication, or unique final BGS truth. |

Skeptical audit:

```text
D115_A1_AUDIT_PASS
```

The work order reuses the author-style pydsge/DIME path and the D110
current-best package-local mechanics. It does not rerun plain Dynare RWMH as a
proxy for the author sampler, and it does not treat a longer diagnostic as
final convergence unless the declared diagnostics pass.

## D115-A2 Lane A Follow-Up Work Order

D115-A1 completed the bounded author-style DIME run, but the posterior primary
gate failed on split R-hat:

```text
finite log probabilities: 49152 / 49152
accepted moves: 12964
rough min ESS: 508.7580575234856
max split R-hat: 1.3949441646499776 > 1.20
```

This is a legitimate Lane A bug, not a senior-PI blocker and not a reason to
switch immediately to Lane B. The next bounded action is a chain-analysis node
on the completed D115-A1 HDF backend.

Evidence contract:

| field | contract |
| --- | --- |
| question | Is the D115-A1 R-hat failure mostly early-window/burn-in accounting, root-coordinate symmetry, or persistent restricted-posterior geometry? |
| baseline/comparator | D115-A1 `96 x 512` author-style DIME backend and D110/D90/D94 earlier R-hat evidence. |
| primary criterion | If post-burn-in raw and source-coordinate max split R-hat fall to `<= 1.20`, Lane A may nominate a longer confirmatory posterior rung; otherwise Lane A remains blocked by persistent posterior mixing geometry. |
| veto diagnostics | missing backend, shape mismatch, nonfinite chain/log-probability, inability to reconstruct raw/source coordinates, or interpreting post-hoc analysis as posterior validity. |
| explanatory diagnostics | raw-parameter window R-hat, source-coordinate root R-hat, top offending parameters by window, log-probability window summaries, and comparison to D90/D94/D110 blockers. |
| not concluded | No final posterior validity, no full-54 model, no active-`lamb_cbl` repair, no shock/counterfactual readiness, and no final BGS truth. |

Skeptical audit:

```text
D115_A2_AUDIT_PASS
```

This work order analyzes the already completed A1 backend. It does not spend
new long runtime and does not change the model or sampler.

## D115-B1/B2 Lane B Work Orders

D115-B1 source-geometry audit strengthened the active-`lamb_cbl` blocker:

```text
D75 active retest: lamb_cbl near lower support
D75 Hessian evidence: lamb_cbl row_nonfinite=44, col_nonfinite=44
D76 restricted surface: lamb_cbl removed from 54-row source prior list
source/code anchor: (lamb_cbl + DYN_NU_CBL) * cbl in CBL incentive row
```

D115-B2 is therefore authorized as a bounded source-backed runtime diagnostic,
not as blind optimizer branching.

Evidence contract:

| field | contract |
| --- | --- |
| question | Does the active-`lamb_cbl` blocker have interior log-kernel curvature around the fixed-low value, or is the source-geometry evidence consistent with boundary/weak identification? |
| baseline/comparator | D75 active failed retest and D75-D fixed-low `lamb_cbl=0.149` restricted candidate. |
| primary criterion | A package-local conditional profile over `lamb_cbl` values using the D115/D110 pydsge restricted surface with all other D75-D values fixed; profile shape and finite/log-kernel behavior determine whether active restoration is worth a later runtime node. |
| veto diagnostics | missing package-local inputs, pydsge setup failure, nonfinite baseline fixed-low log probability, or treating a conditional profile as full active estimation. |
| explanatory diagnostics | conditional log probability by `lamb_cbl`, prior component if available, watched CBL-channel parameters, comparison of boundary, fixed-low value, and active-retail prior center. |
| not concluded | No active-`lamb_cbl` estimation repair, no full-54 restoration, no posterior validity, no shock/counterfactual readiness, and no final BGS truth. |

Skeptical audit:

```text
D115_B2_AUDIT_PASS
```

The B2 profile is allowed because B1 supplies source/code rationale. It must
not edit source YAML/data/model files and must not run unbounded optimization.

## D115-B3 Remaining Removed-Row Work Order

D115-B2 did not nominate an interior active-`lamb_cbl` restoration node. The
full-54 gap still contains eight other removed rows:

```text
zeta_w, rho_g, rho_i, rho_z, rho_w, rho_gz, mean_term_spread, mean_spread
```

Evidence contract:

| field | contract |
| --- | --- |
| question | Which of the remaining removed rows look source-fixed/harmless under the current D75-D surface, and which still look like genuine full-surface blockers? |
| baseline/comparator | D76 45-row restricted surface with D75-D active vector and D107 capital-shock convention. |
| primary criterion | For each removed row, a finite package-local conditional profile around source/fixed/prior values and a disposition: source-fixed supported, boundary-prone, profile-wants-restoration, or runtime-blocked. |
| veto diagnostics | missing inputs, setup failure for the fixed value, no finite profile points, source YAML/data/model edits, or treating conditional profiles as full active restoration. |
| explanatory diagnostics | best profile value, fixed/source value, prior-center value, best-minus-fixed log-kernel delta, finite count, profile table, and row disposition. |
| not concluded | No full active 54-row model, no posterior validity, no shock/counterfactual readiness, and no final BGS truth. |

Skeptical audit:

```text
D115_B3_AUDIT_PASS
```

B3 is allowed because it continues the Lane B source-backed removed-row
inventory after B2. It remains diagnostic and bounded.

## D115-B4 Shock-Process Block Work Order

D115-B3 found that most removed rows are diagnostically consistent with the
D75-D fixed/source values, but the government/technology shock block remains
live:

```text
rho_g: boundary-prone high-persistence profile
rho_z: boundary-prone high-persistence profile
rho_gz: mild interior refit/restoration profile
```

This is not a blind optimizer branch. BGS line 124 uses the Smets-Wouters-style
spending process

```text
g = rho_g*g(-1) + e_g + rho_gz*e_z
```

and the local SW2007 Dynare comparator uses the analogous

```text
g = crhog*g(-1) + eg + cgy*ea
```

with high spending/productivity persistence. D59 also found that active
`rho_g` can pass from a better source-aligned base at
`rho_g ~= 0.9241167056794368`, while source `rho_gz=0.01` alone was not the
blocker. B4 therefore tests the shock-process block jointly.

Evidence contract:

| field | contract |
| --- | --- |
| question | Does the BGS fixed shock-process block `rho_g=0.8, rho_z=0.7, rho_gz=0.01` look artificially restrictive relative to B3/D59/SW-supported high-persistence alternatives on the current D75-D restricted pydsge surface? |
| baseline/comparator | D115-B3 source point, D59 repaired `rho_g` evidence, and the SW2007 executable spending-shock block. |
| primary criterion | A bounded package-local joint conditional profile over named shock-block hypotheses, with finite setup/log-kernel status and source/comparator rationale for each tested point. |
| veto diagnostics | missing inputs, pydsge setup failure for all points, source YAML/data/model edits, treating conditional profiles as full active restoration, or using SW values as an oracle instead of a comparator. |
| explanatory diagnostics | point label, rationale, `rho_g/rho_z/rho_gz`, finite/BK status, log-kernel deltas versus BGS source fixed point, and whether a later candidate-update or active-restoration node is warranted. |
| not concluded | No full 54-row model, no posterior validity, no final shock-process truth, no shock extraction/counterfactual readiness, and no final BGS truth. |

Skeptical audit:

```text
D115_B4_AUDIT_PASS
```

B4 is allowed because B3 surfaced the shock block, BGS and SW share the same
shock-process structure, and D59 already supplied compatible source-backed
`rho_g` repair evidence. B4 must remain package-local and diagnostic.

## D115-B5 Shock-Updated Restricted Candidate Diagnostic

D115-B4 selected a concrete source/comparator-backed shock-block candidate:

```text
rho_g=0.993, rho_z=0.9676, rho_gz=0.5
```

This point is not a final model. It is the best conditional point in B4 and is
anchored in the SW executable comparator's high-persistence spending and
technology block plus the normal prior-center technology-feedback coupling.
B5 tests whether that point is only a conditional-profile improvement or
whether it gives a runnable package-local restricted candidate under the same
author-style sorted-root DIME machinery used by Lane A.

Evidence contract:

| field | contract |
| --- | --- |
| question | Does the B4 shock-updated restricted candidate remain finite, moving, and diagnostically usable under a bounded author-style DIME mechanics run? |
| baseline/comparator | Lane A D115-A1 D75-D restricted candidate and B4 source fixed shock point. |
| primary criterion | Package-local YAML variant with B4 shock block, D107 capital-shock convention, finite setup/mode log kernel, finite DIME chain, accepted moves, split R-hat/ESS diagnostics, and explicit pass/block verdict. |
| veto diagnostics | missing inputs, setup dimension mismatch, nonfinite projected mode, nonfinite chain log probabilities, zero movement, artifact overwrite ambiguity, or treating a short mechanics run as posterior convergence. |
| explanatory diagnostics | raw and coordinate R-hat, rough ESS, watched parameters, start diagnostics, log-probability range, B4 log-kernel delta, and comparison to D115-A1. |
| not concluded | No full 54-row model, no active `lamb_cbl` repair, no posterior validity unless declared posterior gates pass, no shock extraction/counterfactual readiness, and no final BGS truth. |

Skeptical audit:

```text
D115_B5_AUDIT_PASS
```

B5 is allowed because it is the immediate runtime check required after B4's
conditional-profile nomination. It may nominate a longer posterior rung or a
mixing-localization node, but it cannot certify the full BGS model.

## D115-B6 Shock-Updated Mixing And `lamb_cbl` Interaction Work Order

D115-B5 showed that the shock-updated restricted candidate is runnable and
finite, but still mixing-blocked:

```text
finite log probabilities: 16384 / 16384
accepted moves: 5585
acceptance fraction: 0.34088134765625
rough min ESS: 275.4616293547109
max split R-hat: 1.4508676342223708
```

This is a legitimate Lane B follow-up because B5 did not fail at setup or
runtime; it failed at posterior-geometry diagnostics. B6 has two bounded
parts:

1. `B6a`: post-hoc window/source-coordinate localization on the completed B5
   backend.
2. `B6b`: repeat the conditional `lamb_cbl` profile under the B4/B5
   shock-updated restricted candidate.

Evidence contract:

| field | contract |
| --- | --- |
| question | Is the B5 shock-updated candidate's R-hat failure an early-window/root-coordinate artifact, and does the shock update change the active-`lamb_cbl` boundary/nonidentification result? |
| baseline/comparator | D115-A2 Lane A localization, D115-B2 `lamb_cbl` profile, and D115-B5 shock-updated DIME backend. |
| primary criterion | B6a classifies B5 mixing as early-window or persistent; B6b classifies whether `lamb_cbl` remains boundary/fixed-supported or nominates an interior restoration node under the shock update. |
| veto diagnostics | missing B5 backend, setup dimension mismatch, nonfinite B5 backend log probabilities, no finite B6b profile points, source YAML/data/model edits, or treating profiles/window diagnostics as posterior validity. |
| explanatory diagnostics | window R-hat tables, source-coordinate R-hat, top mixing blockers, `lamb_cbl` profile table, B2-vs-B6b comparison, and explicit next-frontier routing. |
| not concluded | No full 54-row model, no active `lamb_cbl` repair unless B6b nominates and a later runtime node passes, no posterior validity, no shock extraction/counterfactual readiness, and no final BGS truth. |

Skeptical audit:

```text
D115_B6_AUDIT_PASS
```

B6 is allowed because B5's result is a finite/moving but diagnostic-blocked
candidate, and the remaining Lane B objective explicitly concerns
active-`lamb_cbl`/full-54 interaction.

## D115-B7 Shock-Updated Active-Block Conditional Profiles

D115-B6a found that B5's shock-updated candidate remains persistently
mixing-blocked after burn-in; D115-B6b found that active `lamb_cbl` remains a
boundary/nonidentification blocker even under the shock update. The next
source-backed target is therefore not more `lamb_cbl` profiling. It is the
active financial/nominal/wage block that dominates B5/B6a R-hat and earlier
D59/D61 failures:

```text
pac, LEV, theta, phi_y, rho_lk, rho_p, zeta_p, i_w, mu_w,
mean_term_spread
```

Evidence contract:

| field | contract |
| --- | --- |
| question | Under the B4/B5 shock-updated restricted candidate, which active financial/nominal/wage parameters and the known spread row look source-supported, boundary-prone, or in need of a later candidate update/refit? |
| baseline/comparator | B5 shock-updated projected mode, B6a top mixing blockers, D59/D61 remaining blocker ledgers, and BGS source calibration/prior rows. |
| primary criterion | Bounded one-parameter conditional profiles at source/prior/mode/local values, classified by finite status, best value, log-kernel delta versus current mode, and source-backed disposition. |
| veto diagnostics | missing B5 artifacts, setup dimension mismatch, no finite profile points for a row, source YAML/data/model edits, or treating one-parameter conditional profiles as full posterior repair. |
| explanatory diagnostics | profile TSV, summary TSV, current/source/prior best deltas, top profile-winning rows, and explicit next-frontier routing. |
| not concluded | No full 54-row model, no posterior validity, no active `lamb_cbl` repair, no final parameter default, no shock extraction/counterfactual readiness, and no final BGS truth. |

Skeptical audit:

```text
D115_B7_AUDIT_PASS
```

B7 is allowed because it follows the concrete B6a/B6b evidence: the shock
update is runnable but posterior geometry is dominated by active blocker
families other than `lamb_cbl`.

## D115-B8 Joint Active-Block Update Diagnostic

D115-B7 nominated two active raw-vector moves under the B4/B5 shock-updated
candidate:

```text
phi_y = 0
rho_lk = 0.95
```

Because these are active estimated parameters, B8 must not pretend that YAML
calibration rows change the candidate. B8 must instead record a package-local
active-mode override and center any bounded mechanics run at that overridden
raw vector.

Evidence contract:

| field | contract |
| --- | --- |
| question | Does the joint `phi_y=0`, `rho_lk=0.95` active-mode override improve the B5 shock-updated restricted candidate and produce better bounded DIME mechanics? |
| baseline/comparator | B5 shock-updated projected mode and B7 one-parameter conditional profiles. |
| primary criterion | A finite joint conditional profile improvement over B5 current mode; if that gate passes, a bounded DIME mechanics diagnostic with finite log probabilities, accepted moves, R-hat/ESS diagnostics, and explicit pass/block verdict. |
| veto diagnostics | missing B5/B7 artifacts, setup dimension mismatch, nonfinite joint candidate, zero movement, source YAML/data/model edits, or treating a mode-centered active override as an optimized mode or final default. |
| explanatory diagnostics | joint profile table, active-mode override manifest, DIME summary, B5-vs-B8 comparison, watched parameter summary, top R-hat/low ESS rows. |
| not concluded | No final parameter default, no posterior validity unless declared gates pass, no full 54-row model, no active `lamb_cbl` repair, no shock extraction/counterfactual readiness, and no final BGS truth. |

Skeptical audit:

```text
D115_B8_AUDIT_PASS
```

B8 is allowed because B7 supplied a narrow source/code-connected nomination
and B8 explicitly distinguishes an active-mode override from a source YAML
calibration change.

## D115-B9 B8 Mixing Localization

D115-B8 passed its finite joint-profile gate and produced a finite/moving
bounded DIME diagnostic, but it did not pass the posterior/mechanics gate:

```text
joint profile delta vs B5: +4.485096744086036
B8 acceptance fraction: 0.34674072265625
B8 rough min ESS: 325.3206322844695
B8 max split R-hat: 1.3882287417397507 > 1.20
```

The next bug is therefore not a new model claim. It is a no-new-MCMC
localization question about the completed B8 backend.

Evidence contract:

| field | contract |
| --- | --- |
| question | Is the B8 R-hat failure mainly early-window/burn-in accounting, source-coordinate/root accounting, or persistent posterior geometry under the B8 active-mode override? |
| baseline/comparator | B8 `phi_y=0`, `rho_lk=0.95` backend compared with B5/B6a persistent-geometry evidence. |
| primary criterion | If drop-50 and last-25 raw and source-coordinate max split R-hat fall to `<= 1.20`, nominate a bounded confirmatory B8 rung; otherwise classify the B8 candidate as still blocked by persistent geometry and route the next source-backed active-block profile. |
| veto diagnostics | missing B8 backend/result, setup dimension mismatch, nonfinite B8 log probabilities, inability to reconstruct raw/source coordinates, or treating post-hoc analysis as posterior validity. |
| explanatory diagnostics | window-level raw R-hat, source-coordinate R-hat, top offending parameters by window, log-probability window summaries, and comparison with B5/B6a. |
| not concluded | No posterior validity, no final parameter default, no active `lamb_cbl` repair, no full-54 model, no shock extraction/counterfactual readiness, and no final BGS truth. |

Skeptical audit:

```text
D115_B9_AUDIT_PASS
```

B9 is allowed because B8 generated a concrete finite/moving but mixing-blocked
artifact. B9 does not rerun MCMC and cannot certify the candidate by itself.

## D115-B10 B8 Active-Geometry Source Profile

D115-B9 found that B8 remains blocked by persistent posterior geometry rather
than a burn-in or coordinate-only artifact:

```text
drop50 raw max split R-hat: 1.8913858616645867
drop50 source-coordinate max split R-hat: 1.7237913634016884
last25 raw max split R-hat: 2.459053680974305
last25 source-coordinate max split R-hat: 2.194417051162365
```

The B9 offender set repeatedly names nominal-policy, price/wage/steady-state,
fiscal-feedback, banker-survival, and QE-root/transmission parameters. B10
therefore profiles the source-backed active geometry around the B8
`phi_y=0`, `rho_lk=0.95` base vector before spending runtime on another DIME
chain.

Evidence contract:

| field | contract |
| --- | --- |
| question | Which B9 persistent-geometry offender parameters are already B8/source-supported, and which one-parameter profiles nominate a further active-mode candidate update or boundary node? |
| baseline/comparator | B8 active-mode base vector with `phi_y=0`, `rho_lk=0.95`, plus BGS YAML source/prior anchors. |
| primary criterion | Bounded one-parameter conditional profiles, each classified as B8-supported, source-supported, boundary-prone, profile-update/refit nominated, or runtime-blocked. |
| veto diagnostics | missing B8/B9 artifacts, setup dimension mismatch, nonfinite B8 base log probability, source YAML/data/model edits, or treating one-parameter profiles as posterior validity. |
| explanatory diagnostics | profile TSV, summary TSV, B8 base log probability, source/prior/current deltas, and explicit next-node routing. |
| not concluded | No posterior validity, no optimized mode, no final parameter default, no active `lamb_cbl` repair, no full-54 model, no shock extraction/counterfactual readiness, and no final BGS truth. |

Skeptical audit:

```text
D115_B10_AUDIT_PASS
```

B10 is allowed because B9 supplied a concrete persistent-geometry offender set.
B10 is not allowed to promote any parameter change unless a later joint
diagnostic passes.

## D115-B11 Joint `phiss` Active-Mode Update Diagnostic

D115-B10 profiled the B9 persistent-geometry offender block around the B8 base
vector and found exactly one profile-update nomination:

```text
B8 base: phi_y=0, rho_lk=0.95
B10 nomination: phiss=8.0
best-minus-B8-base log kernel: +3.814010238682954
source anchor: BGS investment Euler/capital accumulation rows and phiss
calibration/prior rows
```

Evidence contract:

| field | contract |
| --- | --- |
| question | Does the joint B8-plus-`phiss=8.0` active-mode override produce a better finite/moving bounded DIME diagnostic than B8? |
| baseline/comparator | B8 active-mode candidate and B10 one-parameter `phiss` profile. |
| primary criterion | Finite joint conditional profile improvement over B8; if that gate passes, a bounded DIME mechanics diagnostic with finite log probabilities, accepted moves, max split R-hat `<= 1.20`, and rough min ESS `>= 64`. |
| veto diagnostics | missing B8/B10 artifacts, setup dimension mismatch, nonfinite joint candidate, zero movement, source YAML/data/model edits, or treating an active-mode override as an optimized mode or final parameter default. |
| explanatory diagnostics | joint profile table, override manifest, DIME summary, B8-vs-B11 comparison, watched parameter summary, top R-hat/low ESS rows. |
| not concluded | No posterior validity unless declared gates pass, no optimized mode, no final defaults, no active `lamb_cbl` repair, no full-54 model, no shock extraction/counterfactual readiness, and no final BGS truth. |

Skeptical audit:

```text
D115_B11_AUDIT_PASS
```

B11 is allowed because B10 narrowed the next update to one source-backed
profile nomination. If B11 remains mixing-blocked, the next node must be
localization or a clearly justified interaction profile, not blind longer
runtime.

## D115-B12 B11 Mixing Localization

D115-B11 showed that `phiss=8.0` improves the conditional log kernel but
worsens the bounded DIME mixing gate relative to B8:

```text
B11 candidate delta vs B8: +3.814010238682954
B11 acceptance fraction: 0.35760498046875
B11 rough min ESS: 272.1373637436677
B11 max split R-hat: 1.4576975126168563 > B8 1.3882287417397507
```

This is a legitimate Lane B bug, but it does not promote `phiss=8.0`. The
next action is a no-new-MCMC localization pass on the completed B11 backend.

Evidence contract:

| field | contract |
| --- | --- |
| question | Is the B11 R-hat failure mainly early-window/burn-in accounting, source-coordinate/root accounting, or persistent geometry under the `phi_y=0`, `rho_lk=0.95`, `phiss=8.0` active-mode override? |
| baseline/comparator | B11 backend compared with B8/B9 persistent-geometry evidence. |
| primary criterion | If drop-50 and last-25 raw and source-coordinate max split R-hat fall to `<= 1.20`, nominate a bounded confirmatory B11 rung; otherwise classify B11 as still blocked by persistent geometry and route the next interaction/profile node. |
| veto diagnostics | missing B11 backend/result, setup dimension mismatch, nonfinite B11 log probabilities, inability to reconstruct raw/source coordinates, or treating post-hoc analysis as posterior validity. |
| explanatory diagnostics | window-level raw R-hat, source-coordinate R-hat, top offending parameters by window, log-probability window summaries, and comparison with B8/B9. |
| not concluded | No posterior validity, no final parameter default, no active `lamb_cbl` repair, no full-54 model, no shock extraction/counterfactual readiness, and no final BGS truth. |

Skeptical audit:

```text
D115_B12_AUDIT_PASS
```

B12 is allowed because B11 generated a concrete finite/moving but
mixing-blocked artifact. B12 does not rerun MCMC and cannot certify the
candidate by itself.

## D115-B13 B11 Interaction Source Profile

D115-B12 found that B11 remains blocked by persistent geometry. The later
windows worsen, and the offender set now includes measurement means,
policy/spread responses, liquidity/QE shock scales, banker/portfolio rows, and
the B11 `phiss` candidate itself:

```text
drop50 raw max split R-hat: 1.8389359161261876
drop50 source-coordinate max split R-hat: 1.813906935247213
last25 raw max split R-hat: 2.603538956634216
last25 source-coordinate max split R-hat: 2.390535663479582
```

B13 profiles the B12 offender set around the B11 active-mode base before any
new DIME runtime.

Evidence contract:

| field | contract |
| --- | --- |
| question | Which B12 persistent-geometry offender parameters are already B11/source-supported, and which profiles nominate a further candidate update, reversion, boundary, or interaction node? |
| baseline/comparator | B11 active-mode base vector with `phi_y=0`, `rho_lk=0.95`, `phiss=8.0`, plus BGS YAML source/prior anchors. |
| primary criterion | Bounded one-parameter conditional profiles, each classified as B11-supported, source-supported, boundary-prone, profile-update/refit nominated, or runtime-blocked. |
| veto diagnostics | missing B11/B12 artifacts, setup dimension mismatch, nonfinite B11 base log probability, source YAML/data/model edits, or treating one-parameter profiles as posterior validity. |
| explanatory diagnostics | profile TSV, summary TSV, B11 base log probability, source/prior/current deltas, and explicit next-node routing. |
| not concluded | No posterior validity, no optimized mode, no final parameter default, no active `lamb_cbl` repair, no full-54 model, no shock extraction/counterfactual readiness, and no final BGS truth. |

Skeptical audit:

```text
D115_B13_AUDIT_PASS
```

B13 is allowed because B12 supplied a concrete persistent-geometry offender
set. If B13 only finds B11/base-supported rows, the next action should be a
method/geometry blocker report or a sampler-geometry method node, not another
blind scalar profile.

## D115-B14 Backend Geometry And Best-Point Audit

D115-B13 found no one-parameter scalar/profile fix around the B11
active-mode base:

```text
B13 profile rows: 197
B13 nominations: none
B13 disposition counts: 24 B11/base-supported, 1 source-supported
```

The next legitimate bug is therefore not another scalar parameter profile. B14
audits the existing B8 and B11 backends to ask whether the sampler is climbing
away from the constructed centers into a better finite region.

Evidence contract:

| field | contract |
| --- | --- |
| question | Do the B8/B11 chains contain best sampled points with materially higher target/raw log probability than their constructed active-mode centers, making a recentered bounded rung legitimate? |
| baseline/comparator | B8 and B11 active-mode centers, their completed HDF backends, and the B13 no-scalar-fix result. |
| primary criterion | For each backend, compare center target/raw log probability with best sampled target/raw log probability, coordinate/raw distance from center, top moved parameters, and window max log-prob behavior. |
| veto diagnostics | missing B8/B11 backend/result, setup dimension mismatch, nonfinite center, inability to reconstruct raw/source coordinates, or treating a best sampled point as an optimized mode or posterior validity. |
| explanatory diagnostics | best-point table, center-vs-best deltas, top raw/coordinate moves, log-prob window summaries, and B8-vs-B11 comparison. |
| not concluded | No posterior validity, no optimized mode, no final parameter default, no active `lamb_cbl` repair, no full-54 model, no shock extraction/counterfactual readiness, and no final BGS truth. |

Skeptical audit:

```text
D115_B14_AUDIT_PASS
```

B14 is allowed because the scalar-profile branch failed to nominate a fix.
If B14 nominates recentering, that recentering remains a diagnostic rung, not
promotion of a final mode.

## D115-B15 Chain Geometry And Drift Audit

D115-B14 found that the best sampled B8/B11 points improve raw log probability
by about `+9`, but they do not pass the predeclared safe-recenter gate because
the target/log-Jacobian improvement remains below `+10`:

```text
B8 best-minus-center target: +8.286354796828618
B8 best-minus-center raw log probability: +8.923327936516444
B11 best-minus-center target: +8.820248658955052
B11 best-minus-center raw log probability: +9.040985353754309
```

The next bug is therefore method geometry, not another source-parameter scalar
profile. B15 audits the completed B8/B11 chains for chain-level drift and
clustering.

Evidence contract:

| field | contract |
| --- | --- |
| question | Do B8/B11 failures look like coherent uphill drift toward a common region, separated chain clusters/ridges, or a local sampler/transform geometry problem? |
| baseline/comparator | B8/B11 completed backends, B14 center-vs-best audit, and B13 no-scalar-fix result. |
| primary criterion | Chain-level best-step timing, per-walker best log-prob spread, terminal-window log-prob movement, top-point dispersion, and top moved coordinates classify the next method node. |
| veto diagnostics | missing B8/B11 backend/result, setup dimension mismatch, nonfinite log probabilities, inability to reconstruct raw/source coordinates, or treating chain clustering as posterior validity. |
| explanatory diagnostics | per-chain best table, geometry summary, terminal-window log-prob statistics, top-point dispersion, and next-node routing. |
| not concluded | No posterior validity, no optimized mode, no final defaults, no active `lamb_cbl` repair, no full-54 model, no shock extraction/counterfactual readiness, and no final BGS truth. |

Skeptical audit:

```text
D115_B15_AUDIT_PASS
```

B15 is allowed because B14 did not pass the recentering gate but did reveal
moderate uphill movement. If B15 does not identify a safe method rung, the
phase should close with an explicit method-geometry blocker.

## D115-B16 B11 Best-Point Recenter Sensitivity Probe

D115-B15 classified B8/B11 as local persistent mixing without a safe promotion
recenter gate. That classification blocks recentering as a promoted candidate,
but it does not by itself exhaust the method-geometry bug. The completed B11
backend contains a sampled point with the best observed target region in D115:

```text
B11 global best log probability: -1031.4240795411806
B8 global best log probability: -1035.771983641987
B11 terminal-window improvement: +14.382015622359859
B11 top-point median coordinate dispersion: 0.4773091530098722
```

B16 is therefore a bounded sensitivity probe only. It tests whether centering
the same author-style DIME mechanics at the full B11 best sampled point changes
the mixing diagnosis. It does not promote that sampled point to an optimized
mode, a final parameter default, or a final BGS candidate.

Evidence contract:

| field | contract |
| --- | --- |
| question | Is the D115 Lane-B blocker mostly the constructed active-mode center/init geometry, or does it persist when the same bounded author-style DIME diagnostic is recentered at the best sampled B11 point? |
| baseline/comparator | B11 active-mode center run, B15 chain-geometry audit, and the full raw/coordinate vector reconstructed from the B11 HDF backend's best sampled point. |
| primary criterion | A package-local B11-best recentered DIME diagnostic with finite log probabilities, accepted moves, max split R-hat, rough ESS, and direct comparison to B8/B11. |
| veto diagnostics | missing B11 backend/result, missing B15 evidence, setup dimension mismatch, nonfinite reconstructed best point, zero movement, artifact overwrite ambiguity, source YAML/data/model edits, or treating recentering as posterior validity. |
| explanatory diagnostics | reconstructed best-point coordinates, center log probability, start diagnostics, split R-hat/ESS tables, watched parameters, acceptance behavior, and comparison to B8/B11. |
| not concluded | No posterior validity unless gates pass, no optimized mode, no final parameter default, no active `lamb_cbl` repair, no full-54 model, no shock extraction/counterfactual readiness, and no final BGS truth. |

Skeptical audit:

```text
D115_B16_AUDIT_PASS_WITH_DIAGNOSTIC_ONLY_RECENTERING
```

B16 is allowed because it is a method-geometry diagnostic generated by B14/B15
backend evidence, not a source-free scalar parameter branch. If it fails to
improve the mixing diagnosis, D115 closes as a method-geometry blocker. If it
improves but still fails posterior gates, the next node must remain a bounded
method diagnostic and must not be described as final code readiness.

## D115-B17 Sorted-Root Transform Quotient Audit

D115-B16 ran cleanly and improved the best observed log probability, but still
failed the mixing gate:

```text
B16 max split R-hat: 1.4101998942246547
B16 rough min ESS: 294.6652683117425
B16 best log probability: -1029.8973765246585
B16 reconstructed best-point round-trip gap: 0.1356152223745144
```

The round-trip gap is a legitimate follow-up bug because the D105/D110
sorted-root wrapper is intentionally not a plain one-to-one transform: it maps
sampled root slots into ordered high/low roots before evaluating the model. If
the gap is only the expected root-label quotient, more scalar parameter
debugging is not justified. If it changes target accounting or exposes
asymmetric root priors, then the sampler geometry itself is suspect.

Evidence contract:

| field | contract |
| --- | --- |
| question | Is the B16 best-point round-trip gap an expected sorted-root label quotient, or does it reveal transform/accounting asymmetry that invalidates the current DIME diagnostics? |
| baseline/comparator | D110 `DualSortedRootWrapper`, B11 and B16 HDF backends, B16 best-point manifest, and root prior specifications from the package-local B5 YAML setup. |
| primary criterion | No-new-MCMC audit of original coordinate, unsorted raw roots, sorted raw roots, canonical sorted coordinates, target/log-Jacobian equality, root-pair prior symmetry, and canonical-coordinate R-hat. |
| veto diagnostics | missing backends/results, setup dimension mismatch, nonfinite chains, target mismatch under root sorting beyond numerical tolerance, asymmetric root priors, or non-root dimensions changing under canonicalization. |
| explanatory diagnostics | per-backend swap fractions, max original-vs-canonical coordinate gaps, affected parameters, original-vs-canonical target differences, root prior spec comparison, and raw/high-low/canonical R-hat tables. |
| not concluded | No posterior validity, no optimized mode, no final defaults, no active `lamb_cbl` repair, no full-54 model, no shock extraction/counterfactual readiness, and no final BGS truth. |

Skeptical audit:

```text
D115_B17_AUDIT_PASS_NO_NEW_MCMC_TRANSFORM_ACCOUNTING
```

B17 is allowed because it is a direct audit of a concrete anomaly discovered by
B16. It cannot promote a model. If B17 finds the gap is only expected
root-label quotient geometry, D115 should close as a method-geometry blocker
unless a different evidence-backed bug is already present.

## Close Conditions

```text
D115_DUAL_LANE_PREFLIGHT_READY_FOR_LONGER_EXECUTION
D115_LANE_A_POSTERIOR_PROTOCOL_READY_OR_BLOCKED
D115_LANE_B_ACTIVE_LAMBCBL_FULL54_NODE_READY_OR_BLOCKED
D115_BLOCKED_REQUIRES_SENIOR_PI_DECISION
```

D115 is not the overall BGS endpoint unless both final code and final document
gates pass, which this plan does not assume.
