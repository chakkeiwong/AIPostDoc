# M13 Source-Led Foundation, Equation, And Candidate-Tree Lane

Dossier status: `batch1_dossier`

Macro episode: `M13`

## Objective

Explain how the project moved from broad candidate search toward source-led
equation reconstruction, candidate-family reasoning, and finite branch
comparison.

## Starting Belief

Early candidate work hoped that executable branches and diagnostics could
identify the best BGS model. The later source-led belief was more disciplined:
when the paper and code are ambiguous, create explicit hypotheses, tie them to
source/code evidence, and compare branches without collapsing uncertainty too
early.

## Key Artifacts Inspected

- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d12_dynamic_path_plausibility_observable_guard_audit_2026_06_18/senior_pi_readout.md`
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d62_wage_pac_source_first_repair_2026_06_22/senior_pi_readout_d62.md`
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d46_supervised_7h_l68a_debug_2026_06_19/senior_pi_readout.md`
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d47_l68a_l68b_executable_branch_synthesis_2026_06_19/senior_pi_readout.md`
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d59_source_code_alignment_repair_2026_06_21/senior_pi_readout_d59.md`

## What Happened

The lane first made executable progress on the planning-leading
`L64-A/L68-A/EQ8-A` branch. D46 created a package-local pydsge L68-A variant
that changed the new-bankers net-worth row from total assets to bank-held
assets, while preserving source YAML and data hashes. D47 then made the
comparison fair: L68-A and official L68-B used the same data/setup, the same
54-dimensional contract, the same observables, the same 108 finite starts, and
the same tiny pydsge mechanics pilot.

This established executable support for L68-A, but it did not settle the
model. Both L68 branches remained in a retained finite comparator family.

The lane then narrowed specific blockers. D12 showed the ZLB/OccBin adapter
could run, but financial responses such as the bank incentive multiplier and
bank net worth were too large to interpret without auditing scale, sign, and
source mapping. D59 repaired some source-code alignment issues, including a
better base where source `mean_spread` and `rho_gz` could be fixed together
and active `rho_g` could be restored. Yet `LEV`, `phi_y`, `theta`,
`lamb_cbl`, and `pac` still failed finite/PD diagnostics. D62 produced a
stronger finite/PD candidate with active `phi_y` and `LEV`, but still left
active `lamb_cbl`, `pac`, and `theta` unresolved.

## Result

The source-led lane did not produce a singleton final BGS model. It produced a
more honest candidate-family state: a planning-leading branch with executable
support, retained comparators, and narrower remaining blockers.

## Failure Or Success Mechanism

The success mechanism was branch discipline. Runtime evidence was used to keep
or rank candidates, not to erase source ambiguity.

The failure mechanism was local diagnostic seduction. A branch can load, run,
or pass a small sampler while still being economically scaled incorrectly,
source-ambiguous, or blocked by a Hessian/identification surface.

## Lesson Recorded

Executable evidence is necessary but not enough. A candidate model must be
source-grounded, code-mapped, economically coherent, and diagnostic-safe across
the whole surface. When several branches survive, the correct product is a
ranked candidate family with falsifiers, not a forced final model.

## Later Obedience Or Violation

Later work obeyed this lesson by requiring source/code delta evidence before
runtime branching and by presenting D447 as a restricted active-lambda
reconstruction rather than full BGS truth. It violated the lesson in earlier
rounds when debugging drifted into broad pydsge/Dynare work before the
candidate surface was sufficiently understood.

## Claims Not Made

- This dossier does not claim L68-A is the final BGS model.
- It does not claim the retained comparator family is exhaustive.
- It does not claim finite/PD diagnostics establish economic truth.
- It does not claim every source/code witness in M13 has been read.
