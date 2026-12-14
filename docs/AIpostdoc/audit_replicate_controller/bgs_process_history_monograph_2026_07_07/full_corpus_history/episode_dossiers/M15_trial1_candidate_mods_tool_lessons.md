# M15 Trial 1 Candidate Mods And Tool Lessons

Dossier status: `batch1_dossier`

Macro episode: `M15`

## Objective

Explain what the earliest candidate `.mod` and branch-test artifacts taught
about diagnostic model files, branch worlds, and tool requirements.

## Starting Belief

The early Trial 1 work explored whether candidate model branches could be
represented and tested with DynareMCP-style diagnostics. The key risk was that
a diagnostic branch would be mistaken for a corrected model.

## Key Artifacts Inspected

- `docs/FullRealLifeCaseStudy/05_candidate_mods/branch_test_results_iteration_9.json`
- `docs/FullRealLifeCaseStudy/05_candidate_mods/branch_test_results_iteration_5.json`
- `docs/FullRealLifeCaseStudy/05_candidate_mods/branch_test_results.json`
- `docs/FullRealLifeCaseStudy/05_candidate_mods/branch_test_results_iteration_4.json`
- `docs/FullRealLifeCaseStudy/05_candidate_mods/branch_test_results_iteration_2.json`

## What Happened

The branch tests treated diagnostic branches as instruments, not corrected
models. Iteration 1 found YAML and paper witnesses but blocked diagnostic
model readiness on unresolved OBC semantics and banking derivations.

Iteration 2 generated diagnostic candidates for C.76/C.77 worlds, but
explicitly excluded the full household, firm, policy, shock, data,
measurement, and OBC runtime systems.

Iteration 4 corrected witness fidelity by moving `lamb_b` from endogenous
variable to parameter status after comparing YAML and paper witnesses.
Iteration 5 built a surrounding financial/policy closure slice with explicit
exogenous drivers and still refused full-model readiness.

Iteration 9 made the OBC lesson concrete. A literal max expression failed
closed as an unsupported translation gap. A product-zero equality was
translatable but incomplete without inequalities. The source placeholder
`r=rn` was a valid OBC syntax witness but not an unconstrained equality.

## Result

The candidate `.mod` lane produced diagnostic instruments and tool lessons,
not a corrected model. It taught that branch files must carry assumptions,
exclusions, promotion status, and next tests.

## Failure Or Success Mechanism

The success mechanism was label discipline. Branch files were useful because
they were called diagnostic and kept their excluded equations visible.

The failure mechanism would have been promotion drift: a zero residual at a
placeholder point or a parsed source file could have been misread as model
closure.

## Lesson Recorded

A diagnostic `.mod` is a microscope. It can inspect one branch world, but it
does not become the specimen. Promotion requires separate gates for closure,
runtime semantics, data, likelihood, posterior, and economic interpretation.

## Later Obedience Or Violation

Later work obeyed this lesson by preserving diagnostic, restricted, and final
candidate labels. It violated the lesson whenever local branch success created
pressure to claim more than the branch actually tested.

## Claims Not Made

- This dossier does not claim Trial 1 generated a corrected BGS `.mod`.
- It does not claim OBC runtime validation.
- It does not claim full model closure.
- It does not claim diagnostic residual tests imply steady-state truth.
