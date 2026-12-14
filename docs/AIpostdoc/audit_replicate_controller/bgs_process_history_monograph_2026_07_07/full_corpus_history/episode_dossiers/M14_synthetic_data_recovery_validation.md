# M14 Synthetic-Data And Recovery-Validation Lane

Dossier status: `batch1_dossier`

Macro episode: `M14`

## Objective

Explain how synthetic-data checks clarified implementation parity while
showing that known-truth recovery remained a separate statistical problem.

## Starting Belief

Synthetic data looked like a clean way to prove correctness: generate data
from a known object, then recover it. The evidence forced a narrower
interpretation.

## Key Artifacts Inspected

- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d182_synthetic_amplitude_feasibility_ladder_2026_06_29/d182_phase_result.md`
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d184_local_best_dynare_replay_and_recovery_blocker_classification_2026_06_29/d184_phase_result.md`
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d173_nonzero_shock_synthetic_validation_ladder_2026_06_29/d173_phase_result.md`
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d179_longer_synthetic_dynare_parity_replay_2026_06_29/d179_phase_result.md`
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d252_paper_shadow_longer_synthetic_recovery_protocol_2026_06_30/d252_phase_result.md`

## What Happened

D173 passed a nonzero-shock synthetic validation ladder with a very small
pydsge-Dynare likelihood residual, but its known-vector local perturbation
check failed. D179 repeated longer-sample fixed-R likelihood parity with a
small residual, while retaining a Dynare teardown warning.

D182 found that an intermediate amplitude was feasible: scale 0.15 produced
finite no-flag paths for at least two seeds, while higher scales did not.
D184 showed that Dynare confirmed the local-best likelihood improvement sign
for all three samples with fixed-R residuals below one log unit. D252 then
showed that longer-sample winner gains did not shrink enough per observation,
so recovery pressure persisted.

## Result

The synthetic lane strengthened implementation parity and diagnostic
classification. It did not establish publication-grade recovery,
known-DGP correctness, or committee readiness.

## Failure Or Success Mechanism

The success mechanism was separating likelihood-object parity from recovery.
pydsge and Dynare can agree closely on the same generated-data likelihood
object.

The failure mechanism was statistical: agreement between implementations does
not ensure that the true parameter vector is recovered when the likelihood
surface has ridges, amplitude sensitivity, or local-best pressure.

## Lesson Recorded

Synthetic validation is a ladder, not one test. The ladder must distinguish
finite simulation, likelihood parity, amplitude feasibility, local-best
pressure, known-vector recovery, posterior recovery, and committee-grade
claims.

## Later Obedience Or Violation

The final report obeyed this lesson by presenting synthetic evidence as
bounded parity and recovery diagnostics, not as a clean known-truth proof.

## Claims Not Made

- This dossier does not claim known-truth recovery.
- It does not claim posterior recovery.
- It does not claim final BGS truth.
- It does not claim committee readiness from synthetic checks alone.
