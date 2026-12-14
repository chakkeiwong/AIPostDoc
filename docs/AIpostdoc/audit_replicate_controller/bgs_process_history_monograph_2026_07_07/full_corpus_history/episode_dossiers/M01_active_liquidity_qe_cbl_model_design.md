# M01 Active Liquidity, QE, And CBL Model-Design Lane

Dossier status: `batch1_dossier`

Macro episode: `M01`

## Objective

Explain how the active-liquidity and central-bank-liquidity question became a
model-design and identification boundary rather than a simple parameter toggle.

## Starting Belief

The early hope was that QE/CBL behavior could be validated by turning on the
relevant feedbacks or by setting `lambda_CBL` to zero when the paper appeared
to say liquidity injections had no effect.

## Key Artifacts Inspected

- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d83_d86_cbl_zero_effect_repair_and_final_audit_2026_06_23/senior_pi_readout_d83_d86.md`
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d84_process_safe_paper_zero_cbl_repair_2026_06_24/senior_pi_readout_d84.md`
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d64_remaining_active_support_debug_2026_06_22/senior_pi_readout_d64.md`
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d48_policy_qe_cbl_validation_after_d47_2026_06_19/senior_pi_readout_d52.md`
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d35_activated_endogenous_qe_feedback_diagnostic_or_executable_semantics_gate_2026_06_18/run/command_results.tsv`

## What Happened

D35 showed that an activated endogenous-QE diagnostic could parse and run in a
bounded Dynare-style route. D52 then showed that the L68-A planning lead and
L68-B official YAML comparator could both enter a 50-step pydsge posterior
preflight with finite stored log probabilities and nonzero movement. That was
posterior-entry mechanics, not convergence or truth.

D64 clarified the restricted candidate family. `pac` and `theta` could become
active in a finite/PD candidate when `phi_y`, `LEV`, and `lamb_cbl` were fixed.
The live problem was no longer "everything fails"; it was a small set of joint
identification conflicts plus the hard `lamb_cbl` boundary.

D83-D86 sharpened the meaning of paper-zero CBL. Setting `lambda_CBL=0` in
current code was not the same as the paper's no-liquidity-effect claim,
because other liquidity terms remained active. The proper paper-zero
candidates were H2 and H3. D84 repaired a process-control failure and produced
finite/positive-definite 45-parameter modes for both, but replay still exited
before saving usable result artifacts.

## Result

The lane did not produce final debugged BGS code. It produced a clearer
taxonomy:

- current-code zero is not necessarily paper-zero;
- H2/H3 paper-zero candidates are source-backed and mode-feasible;
- restricted low-`lamb_cbl` candidates remain runnable;
- active `lamb_cbl` remains a model-design/identification boundary.

## Failure Or Success Mechanism

The success mechanism was semantic separation. The project stopped treating
all low-liquidity variants as the same object and began distinguishing code
zero, paper zero, fixed low effect, active effect, and full-surface support.

The failure mechanism was that liquidity enters several places. A single
parameter switch does not remove every economic role of central-bank liquidity
or prove that liquidity has no effect.

## Lesson Recorded

Model-design parameters are not always ordinary statistical knobs. If a
parameter controls whether a mechanism exists, hits a boundary, or changes the
rank/curvature of the system, the report must treat it as a structural
candidate choice with source support and nonclaims.

## Later Obedience Or Violation

Later reports obeyed this lesson by retaining a restricted active-lambda or
low-lambda surface with explicit nonclaims instead of pretending active CBL
was fully solved. Earlier attempts violated it when they treated `lamb_cbl=0`
as if it automatically implemented the paper-zero claim.

## Claims Not Made

- This dossier does not claim active CBL is repaired.
- It does not claim paper-zero CBL is fully replayable.
- It does not claim posterior convergence or economic comparison for H2/H3.
- It does not claim final BGS truth or QE/CBL headline replication.
