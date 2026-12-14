# Maliar Foundation Choice Reset Memo

Date: 2026-07-30
Status: `ROLE_SELECTION_COMPLETE_DERIVATION_AND_EXECUTABLE_FOUNDATION_PENDING`

## Resume Here

Read, in order:

1. `docs/AIpostdoc/literature/maliar_neural_solver_foundation_corpus_2026_07_29/01_primary_foundation_candidates/canonical_foundation_choice.md`
2. `docs/AIpostdoc/literature/maliar_neural_solver_foundation_corpus_2026_07_29/10_orchestration/foundation_and_benchmark_choice_result_2026_07_30.md`
3. `docs/plans/maliar_target_specific_comparison_plan_2026_07_30.md`
4. `docs/AIpostdoc/literature/maliar_neural_solver_foundation_corpus_2026_07_29/08_foundation_model/no_mod_foundation_certificate.md`

## Current Scientific State

- Primary methodological foundation: Maliar, Maliar, and Winant (2021).
- Primary reproduction benchmark: the paper's one-agent consumption-saving example.
- Direct neural-solver accuracy control: DEQN analytical example.
- Secondary downstream benchmark: local SmallNK, explicitly not an exact
  Galí/Dynare reproduction.
- Downstream inference sources: Corenflos et al. as a biased differentiable
  filter hypothesis and Alenlov--Doucet--Lindsten as the exact pseudo-marginal
  target boundary.

## Concrete Defects And Boundaries

- The Maliar companion notebook swaps permanent and transitory income
  innovation arguments in its AiO objective calls. Correct and regression-test
  this before any reproduction.
- Shared `dsge_hmc` is heavily dirty and advanced concurrently during this
  documentary pass. Do not implement or run the Maliar lane there.
- The required SmallNK `canonical_small_nk_target` and `neural_aio_target`
  branches exist only in the recorded isolated-repair specification, not in a
  stable integrated branch.
- Local SmallNK and official Dynare `gali_2015.mod` are related reductions, not
  the same economic model.

## ResearchAssistant State

The repair is committed and pushed as commit
`06e393d2d1e14ee04ebfbe4726190789667e10b0` on remote branch
`repair/seed-campaign-correctness`. It is not merged into ResearchAssistant
`main`. Held-out relevance remains `5/8` descriptively; do not tune against
that held-out set.

## Next Human Decision

Decide whether to authorize a dedicated numerical worktree and a target-
specific CPU preparation budget for Stage A. That preparation must build the
source-faithful consumption-saving adapter, independent evaluator, shock-order
test, and no-training finite/reference checks before optimization.

This memo authorizes no code creation, model run, package installation, GPU,
training, filtering, likelihood, HMC, posterior, merge, publication, commit,
or push.
