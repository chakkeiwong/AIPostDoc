# P1 Result: Reproducibility Baseline

Date: 2026-07-16  
Status: `PASS_GAPS_07_08_CLOSED`

## Decision

Close the default-test-isolation gap and the Milestone 14 clean-checkout scope
gap. The latter is closed by narrowing the reproducibility claim to what
tracked Git actually replays, not by bundling or inventing absent raw MAT
witnesses.

## Repairs

`build_static_evidence` now checks the nonempty-output precondition before its
CPU execution guard. An actual empty-directory computation still requires
`CUDA_VISIBLE_DEVICES=-1`; the change only makes the filesystem contract
independent of the caller environment.

The decision-rule extractor's bound spectral-source hash was updated after a
diff audit proved the only source change was the two-line guard reorder. No
operator, matrix, target, tolerance, parameter, or numerical method changed.

The tracked clean-checkout scope certificate explicitly separates:

- replayable: compact decision-rule matrices, stability/Lyapunov checks,
  spectral grids, and ten point moments;
- historical evidence only: raw MAT extraction, 99,999-transition recurrence,
  and ten-seed identity.

## Checks

| Check | Result |
| --- | --- |
| original spectral + decision-rule + compact witness, environment absent | `38 passed in 2.72s` |
| same suite with `CUDA_VISIBLE_DEVICES=-1` | `38 passed in 2.72s` |
| mission-control validator | accepted, no warnings |
| JSON and diff hygiene | passed |

## Decision Table

| Field | Result |
| --- | --- |
| Decision | close `arc_gap_07` and `arc_gap_08` |
| Primary criterion | passed |
| Veto diagnostics | CPU computation guard retained; no raw replay overclaim |
| Main uncertainty | raw historical witnesses remain absent by design |
| Next action | implement production recipe and scientific adapters |
| Not concluded | raw MAT extraction replay, recurrence replay, cross-seed replay, complete Table 5 |

## Run Manifest

- environment: Python 3.11;
- GPU: absent-environment test plus explicit CPU-hidden test; no scientific run;
- inputs: existing source/tests and compact tracked witness;
- artifacts: scope certificate, repaired guard order, updated hash binding;
- network/install/model execution/publication/commit/push: none.

## Post-Run Red Team

The strongest alternative explanation is that moving the guard merely hides a
GPU-policy error. It does not: an empty output directory without the CPU flag
still raises the same runtime error, while only a pre-existing nonempty output
is rejected earlier. The weakest evidence remains absent raw witness replay,
which is now removed from the clean-checkout claim surface rather than hidden.
