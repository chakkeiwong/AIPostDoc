# M08 OBC And Lower-Bound Exactness/Approximation Lane

Dossier status: `batch1_dossier`

Macro episode: `M08`

## Objective

Record how the lower-bound/OBC question moved from "debug until exactness" to
an accepted-method approximation boundary with explicit nonclaims.

## Starting Belief

The project initially treated official-mask OBC failures as possibly fixable
debugging targets: perhaps the masks were mistimed, the state mapping was
wrong, or a small package-local tweak could recover exact validation.

## Key Artifacts Inspected

- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d262_d261_obc_timing_report_integration_2026_06_30/d262_phase_result.md`
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d262_d261_obc_timing_report_integration_2026_06_30/senior_pi_readout_d262.md`
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d303_obc_no_local_reopening_route_boundary_2026_07_02/d303_phase_result.md`
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d290_post_d286_obc_boundary_certificate_2026_07_02/d290_phase_result.md`
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d229_obc_approximation_error_bound_infeasibility_packet_2026_06_30/d229_phase_result.md`

## What Happened

D229 found that existing OBC/counterfactual artifacts did not contain a
defensible approximation-error bound. Official masked paths were flagged, and
headline extrema sat on or near OBC no-exact-candidate neighborhoods.

D262 integrated a timing-shift audit into the committee report. Shifting
official shock masks by up to two quarters did not rescue exact validation.
The aggregate stronger-horizon flag count fell only from 56 to 54; only one
of four official masks improved; none of the four was rescued to exactness.

D290 aggregated later OBC evidence and kept the gate blocked: fresh
active-lambda extraction still reported 131 strongest-horizon official
zero-exact events, and no accepted approximation-error bound existed.

D303 finally certified that no further package-local OBC tweak was justified
by the current evidence. The next legitimate work would require a genuinely
independent timing-aware comparator or a new source-backed object, not another
replay of the same local masked paths.

## Result

The OBC lane did not close as exact structural validation. It closed, for the
restricted committee report, as an accepted-method approximation boundary:
author lower-bound methods and OccBin-family methods are useful practical
approximations, but the official masks were not validated as exact structural
objects.

## Failure Or Success Mechanism

The success mechanism was falsifying easy rescues. Timing shifts, local
replays, and package-local tweaks did not remove the exactness problem.

The failure mechanism would have been to keep the issue on the ordinary debug
list forever. Once the same family of methods shows the same kind of inexact
behavior, the scientific task becomes explanation and boundary-setting, not
endless local tuning.

## Lesson Recorded

For occasionally binding constraints, exactness and accepted approximation
must be separated. A practical solver can be state-of-the-art for the problem
while still failing exact path validation for some official masks. The report
must teach why that happens, not hide it.

## Later Obedience Or Violation

Later work obeyed this lesson by removing OBC exact validation from the
ordinary open-gap list and by explaining the accepted approximation boundary
in the final report. Earlier work violated it when it treated every exactness
failure as another generic debugging target.

## Claims Not Made

- This dossier does not claim exact OBC validation.
- It does not claim structural QE/CBL effect-size validation.
- It does not claim the published counterfactuals are wrong.
- It does not claim no better private or future comparator can exist.
