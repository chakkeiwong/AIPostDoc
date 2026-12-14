# BGS Executable Candidate Convergence Ladder Runbook

Date: 2026-06-14

Plan:

```text
docs/plans/bgs_executable_candidate_convergence_ladder_plan_2026_06_14.md
```

Package:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_executable_candidate_convergence_ladder_2026_06_14/
```

## Objective

Run the first executable convergence ladder over the finite authorable BGS branch family:

```text
L64 A/B x L68 A/B x EQ8 A/B = 8 candidates
```

The endpoint-backward purpose is to move toward either:

```text
final_debugged_candidate_model
```

or:

```text
honest_non_identifiability_report_with_finite_candidate_family
```

This run is a discriminator only for parser, residual, steady state, first-order check, and
`model_diagnostics` availability. It is not a BGS correctness test.

## Commands Run

From repo root:

```bash
bash docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_executable_candidate_convergence_ladder_2026_06_14/run/run_convergence_ladder.sh
```

Then:

```bash
python3 docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_executable_candidate_convergence_ladder_2026_06_14/run/summarize_convergence_ladder.py
```

The ladder script runs, for each candidate:

```text
dynare-preprocessor <candidate>.mod onlyjson json=parse notime
octave --no-gui --quiet --eval "setenv(...); addpath('/usr/lib/dynare/matlab'); dynare <candidate>.mod noclearall nograph nointeractive"
```

The candidate `.mod` files contain:

```text
resid(1);
steady;
check;
model_diagnostics;
```

## Environment Observed

The logs report Dynare version 5.0 through the Octave route. The parser route is
`dynare-preprocessor`.

All candidate ladder stderr logs contain the same nonfatal environment warnings:

```text
warning: function /usr/lib/dynare/matlab/dynare.m shadows a core library function
warning: X13 binary is not available.
error: ignoring const execution_exception& while preparing to exit
```

These warnings did not change the ladder exit status; every ladder command exited `0`.

## Output Files

Primary matrices:

```text
candidate_ladder_matrix.md
survivor_blocker_matrix.md
run/ladder_summary.tsv
run/command_results.tsv
```

Candidate generation:

```text
run/candidate_generation_manifest.tsv
candidate_generation_manifest.md
```

Interpretation and close artifacts:

```text
endpoint_backward_board_state.md
common_blocker_analysis.md
l64c_boundary_carry_forward.md
final_report_path_decision.md
local_review.md
senior_pi_readout.md
close_record.md
```

## Boundaries

This package did not run:

```text
simulation
stoch_simul
perfect-foresight simulation
estimation
likelihood/posterior
MCMC/HMC
empirical data/code
YAML edits
undocumented branch edits
```

It does not certify:

```text
branch truth
BGS correctness
singleton corrected model
final report readiness
executable readiness
runtime readiness
thesis progress
product capability
unsupervised autonomy
```

