# Executable Code Registry Review

Date: 2026-05-25

Target: `executable_code_registry_review`

Artifact reviewed: `executable_code_registry.md`

Verdict: ACCEPT_AS_SUBSTRATE_WITH_NO_RUN_CAVEAT

Authority status: this review is non-authoritative for foundation prose, package readiness, or
thesis progress. It certifies inspected code/model substrate only.

## Row Checks

| check | result | evidence |
| --- | --- | --- |
| At least two code/model sources inspected when code relevant | PASS | CODE-001, CODE-002, CODE-003, CODE-004. |
| Primary baseline has code pair | PASS | CODE-001 is unconstrained `dnk.mod`; CODE-002 is constrained `dnk_zlb.mod` plus `runsim_dnk.m`. |
| BGS code not counted as canonical baseline | PASS | CODE-003 is `local_project_witness_not_canonical`; CODE-004 is `local_reconstruction_not_canonical`. |
| Code block IDs assigned | PASS | CB-001 through CB-012 exist. |
| Execution status honest | PASS | External code is `cited_not_run`; BGS/local diagnostic code is not promoted. |
| No forbidden run performed | PASS | No pydsge, Dynare, MCMC/HMC, posterior, or long likelihood job was run. |

## Accepted Code Rows

- CODE-001 and CODE-002 are accepted as primary foundation code substrate, not as locally run
  executable evidence.
- CODE-003 and CODE-004 are accepted only as BGS/project-variation witnesses.

## Caveats

- The OccBin raw files were inspected through live raw URLs and command output, not copied into the
  repo. Before writing final code-aligned foundation prose, a durable source/code cache or stable URL
  manifest should be created.
- `cited_not_run` is not `executable`. Stage 3 may cite these as baseline code correspondence, but
  must not claim a locally built or run baseline unless build/run evidence is later produced without
  violating user constraints.

Final substrate verdict for this file: `ACCEPT_AS_SUBSTRATE_WITH_NO_RUN_CAVEAT`.
