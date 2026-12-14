# Phase 1 Result: Strict Controller Contracts

Date: 2026-07-11

Result: `ACCEPTED_CONTRACT_ENGINEERING_ONLY`

## Objective Delta

Phase 1 added a fixture-independent contract boundary outside the legacy CLI:

- eight frozen records with strict `to_dict` and `from_dict` conversion;
- an allowlisted four-action vocabulary;
- worker-payload rejection for authority, verdict, command, shell, runtime, and
  model-file fields;
- normalized relative POSIX path checks;
- exact one-replacement and expected-observation-hash requirements for repair;
- transition invariants binding action, decision, observation, target, before
  hash, and side effect;
- protocols separating worker proposal, target observation/effect, and gate
  authority;
- a recorded structured worker with no process, model, network, tool, or file
  execution.

The three mission-control tests that still asserted the completed Phase 0
frontier were updated to assert the validated Phase 1 binding. Validator
behavior was not weakened.

## Required Checks

| Check | Result |
| --- | --- |
| `python -m pytest tests/test_ai_junior_pi_closed_loop.py -q` | `42 passed in 0.04s` |
| `python -m pytest tests/test_mission_control.py tests/test_ai_junior_pi_cli.py -q` | `106 passed in 1.16s` |
| `python -m py_compile` on the three new modules | PASS |
| core scan for fixture/legacy imports | only the forbidden-field literals `shell` and `subprocess`; no import or execution surface |
| `git diff --check` | PASS |

## Veto Review

| Veto | Status | Evidence |
| --- | --- | --- |
| worker-owned authority | PASS | worker parser rejects authority/verdict fields at every nesting level |
| arbitrary command surface | PASS | worker parser rejects command/shell/argv/subprocess/runtime/model-file fields; adapter only dequeues records |
| unsafe target path | PASS | absolute, traversal, non-normalized, backslash, newline, NUL, and out-of-workspace paths fail |
| fixture-specific controller core | PASS | new modules import no fixture constants, legacy CLI, or phrase grammar |
| mutable record collections | PASS | direct-constructor list negative controls fail |
| observation/effect decoupling | PASS | stale expected hash, target mismatch, and before-hash mismatch fail |

## Evidence Ledgers

| Ledger | Result |
| --- | --- |
| engineering correctness | strict local contract boundary accepted |
| operational product evidence | not checked; no work block or target mutation occurred |
| comparative evidence | not checked |
| scientific interpretation | not applicable |

## Non-Claims

This result is not a controller loop, physical target repair, restart proof,
G1, live worker evidence, product capability, product readiness, benchmark
victory, funding readiness, scientific correctness, or improved supervision
interval.

## Handoff

Draft and independently review
`subplans/phase_02_deterministic_pr01_closed_loop.md`. Advance mission control
only after its exact target, preconditions, write protocol, artifact paths,
and provisional eight-row G1 contract survive review.
