# Born-Pfeifer Table 4 Stage 0 Result

Date: 2026-07-13

Status: `STAGE0_STATIC_ACCEPTED_RUNTIME_NOT_AUTHORIZED`

Lane: `audit_replicate_controller`

Milestone: `arc_milestone_07_second_paper_generalization_pilot`

## Outcome

The two-definition Table 4 harness is statically complete and independently
reviewed. It preserves the retrieved sources, creates isolated same-slope and
Gali cross-weight copies, changes exactly the two declared composite-target
expressions, and fails closed on source drift, graph drift, malformed outputs,
solver/root failures, invariant drift, repeat nondeterminism, and incorrect
raw-to-display scaling.

No `.m` or `.mod` file was preprocessed, solved, or executed. This result is
implementation and experiment-substrate evidence only.

## Evidence Contract Disposition

| Field | Stage 0 result |
| --- | --- |
| Scientific question | frozen, not yet answered |
| Baseline | pinned corrigendum/current same-slope generated copy |
| Comparator | Gali cross-weight copy with exactly two target-expression changes |
| Primary criterion | deferred to runtime: 32/32 same-slope Table 4 cells at printed precision with all vetoes clear |
| Static vetoes | clear |
| Runtime vetoes | implemented and tested synthetically, not observed on a model run |
| Not concluded | Table 4 reproduction, runtime compatibility, welfare validity, definition correctness, exact replication, or product capability |

## Static Checks

- source hashes: pass;
- definition-only diff: four changed diff lines representing two expression
  replacements;
- composite graph: 16 unique cases;
- paired preflight graph: six unique cases per repetition;
- conditional expansion: 14 unique remaining composite cases;
- corrected comparator: 32 unique three-decimal target cells;
- exact display rule: decimal half-up comparison of `100 * raw_lambda`;
- generated output isolation: pass;
- focused tests: `33 passed in 0.49s`;
- Python compilation: pass; and
- material implementation review: `VERDICT: AGREE` after one focused repair.

## Run Manifest

| Field | Value |
| --- | --- |
| git commit | `f42a7efd313ef87cdad844c0b7b217cee39828f7` |
| worktree | dirty shared worktree; unrelated changes preserved |
| command | `CUDA_VISIBLE_DEVICES=-1 PYTHONDONTWRITEBYTECODE=1 python3 .../born_pfeifer_table4_runtime.py --mode static --output-dir .../static_v4` |
| environment | Python `3.11.15`; CPU-only intent, GPU hidden before startup |
| data | corrected Table 4 transcript and pinned public author sources |
| seeds | N/A; deterministic static generation |
| runtime | below one second; no model runtime |
| plan | `docs/plans/audit_replicate_second_paper_born_pfeifer_two_definition_table4_runtime_2026_07_13.md` |
| implementation SHA-256 | `ef375a8e42ddd814aa94b4806d377c696f90a4009a19b86d5e3f1c390456af10` |
| focused-test SHA-256 | `460598004d5eb6ea083ccba8dc53f36193c939e2d59cdf71c8340e2590594a7f` |
| static manifest SHA-256 | `fa31530410effad8afe23adc2110d4dd863a5c757d0b2eb9d2df15b825461567` |
| static validation SHA-256 | `ff83307bc3b37ce6284c8bdbf58bbd09a0f2a2b1796b4d4f0c47abdac3013423` |
| artifact root | `docs/AIpostdoc/literature/born_pfeifer_2018_foundation_corpus_2026_07_13/08_foundation_model/runs/table4_two_definition_dynare5_2026_07_13/static_v4/` |

## Review And Repair

The external Claude route was denied before launch because it would disclose
private repository content; no content was sent. The local independent review
first repaired missing 100x display scaling and incomplete helper penalty-path
coverage. Its implementation pass then found that residuals and status fields
were absent from invariant and repeat comparisons. That comparator was
repaired, retested, and re-reviewed. The final verdict is `AGREE`.

## Decision Table

| Decision | Primary criterion | Veto status | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| accept Stage 0 harness | static contract passes | static vetoes clear | Dynare 5 compatibility | request bounded CPU runtime authority | Table 4 result |
| retain both definitions | runtime question remains open | attribution controls implemented | nonlinear target interpretation | run paired preflight first | either definition is correct or wrong |
| stop before model execution | runtime authority absent | execution guard active | actual solver/root behavior | explicit Tier C decision | runtime failure or success |

## Post-Run Red Team

The strongest false-pass risk was a certificate that compared output vectors
while allowing root diagnostics to drift. The repaired comparator closes that
path synthetically. What could still overturn confidence in the harness is an
Octave/Dynare output shape or solver-info convention that differs from the
static parser assumptions. The paired preflight is the earliest diagnostic for
that risk and must stop before expansion on any veto.

## Handoff

The next action is an explicit decision on CPU-only execution of two fresh
six-case preflight repetitions, 12 processes total. Only if every preflight
veto clears may the remaining 14 composite cases run. No install, network,
GPU, MCMC, estimation, publication, commit, push, or source-file mutation is
requested.
