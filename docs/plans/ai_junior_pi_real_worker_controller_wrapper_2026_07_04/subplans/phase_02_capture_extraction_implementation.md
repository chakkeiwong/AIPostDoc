# Phase 02 Subplan: Capture And Extraction Implementation

## Phase Objective

Add local helper logic that captures a worker-output file with provenance and deterministically
extracts the proposed action while preserving `worker_can_authorize = false`.

## Entry Conditions Inherited From Previous Phase

- Phase 01 fixture contract exists.
- Expected actions and negative controls are explicit.
- No runtime/model-file authorization has been granted by this program.

## Required Artifacts

- Focused source diff in `src/dynaremcp/ai_junior_pi_cli.py`
- Focused tests in `tests/test_ai_junior_pi_cli.py`
- `results/phase_02_capture_extraction_implementation_result.md`
- Updated `execution_ledger.md`

## Required Checks / Tests / Reviews

- Run focused pytest for new capture/extraction helper behavior.
- Run existing lifecycle tests affected by action proposal/canonicalization.
- Review Phase 03 subplan for CLI integration safety.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can local helper code capture worker output and extract an action without giving the worker authority? |
| Baseline/comparator | `_action_proposal` currently uses fixture defaults only. |
| Primary criterion | Tests show descriptor-anchored capture with regular-file/non-symlink status, completion-sidecar status, raw hash/provided path/resolved path/raw byte count/UTF-8 decode verdict/excerpt when decodable/read count/pre-open path metadata/descriptor metadata, downstream helper payloads preserve the same hash/path, extraction maps golden prose to fixture actions through the closed fixture-scoped grammar, ambiguous/unsupported/partial/duplicate/conflicting/self-authorizing/empty/sidecar-mismatch/BOM/NUL/encoding-invalid/binary-ish/overlarge output fails closed, and extracted actions remain bound to gate policy. |
| Veto diagnostics | Helper returns `worker_can_authorize = true`, accepts empty or ambiguous text, omits or drops hash/provenance, emits an action outside fixture policy, rereads mutable worker text after capture, follows symlinks as trusted worker output, uses path-based post-read verification instead of descriptor-anchored verification, allows platform-default decoding/newlines or unsupported normalization to affect extraction, allows parser heuristics to decide gate outcome, or accepts worker permission language as authority. |
| Explanatory diagnostics | Matched rule and confidence/extraction status. |
| Not concluded | Helper correctness is not real-agent benchmark performance. |
| Artifact | Code diff, test output, phase result. |

## Forbidden Claims / Actions

- Do not claim arbitrary NLP correctness.
- Do not change existing deterministic lifecycle behavior except where needed for shared helpers.
- Do not add package dependencies.
- Do not invent a broad action policy beyond the Phase 01 fixture grammar.

## Exact Next-Phase Handoff Conditions

- Focused helper tests pass.
- Existing lifecycle tests continue to pass.
- Phase 03 CLI subplan can call the helper without changing permission boundaries.

## Stop Conditions

- Stop if helper implementation would require a new dependency.
- Stop if expected extraction cannot be made deterministic enough for local tests or if ambiguity cannot fail closed.
- Stop at capture-only if pre-closed fixture discipline cannot be maintained or file-boundary status cannot be recorded safely.
- Stop if descriptor-anchored capture cannot be implemented in the local runtime.

## End-Of-Phase Procedure

1. run the required local checks;
2. write a phase result / close record;
3. draft or refresh the next subplan;
4. review the next subplan for consistency, correctness, feasibility, artifact coverage, and boundary safety.

## Local Review / Repair Loop

Repair only the helper surface and focused tests. If helper changes break existing lifecycle
contracts, patch the mismatch or stop with a blocker result.

## Skeptical Plan Audit

Passing helper tests demonstrates artifact discipline and deterministic extraction for fixtures
only. It cannot be used as product capability.
