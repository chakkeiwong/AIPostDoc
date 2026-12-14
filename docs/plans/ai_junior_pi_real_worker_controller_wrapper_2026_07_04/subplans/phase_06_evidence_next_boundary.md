# Phase 06 Subplan: Evidence And Next Boundary

## Phase Objective

Update evidence/readiness artifacts with the wrapper result, remaining gaps, and exact next boundary
for real subagent launch or broader benchmark work.

## Entry Conditions Inherited From Previous Phase

- Phase 05 matrix passed or produced a clear blocker.
- Code/tests/results reflect the actual wrapper status.
- No product or real-agent benchmark claim has been made.

## Required Artifacts

- `results/phase_06_evidence_next_boundary_result.md`
- Readiness addendum under this plan package or `docs/AIpostdoc/proposal/results/`
- Updated evidence drawer reference if locally appropriate.
- Updated `execution_ledger.md`

## Required Checks / Tests / Reviews

- Run focused pytest group one final time.
- Run `python3 docs/plans/ai_junior_pi_real_worker_controller_wrapper_2026_07_04/validate_runbook.py`.
- Run Claude read-only review of final result/readiness wording if material claims are present.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | What has the wrapper lane actually completed, and what gap remains before live real-worker execution? |
| Baseline/comparator | Previous readiness report and this lane's phase results. |
| Primary criterion | Result states completed artifacts, passing checks, remaining gaps, and non-claims without overstatement; next live-worker boundary is authorized only after positive rows validate with expected canonical action/gate outcome, same-lifecycle comparator rows block as expected, negative rows fail closed with intended named reasons, provenance hash/path fields propagate downstream, invariant-diff/noop-equivalence/post-canonicalization-equivalence/reject-path-equivalence/closed-grammar ledgers exist, no unresolved ambiguity class remains, non-worker inputs stayed fixed, and no unauthorized side effects are observed across the dummy-worker matrix. |
| Veto diagnostics | Product capability claimed, dummy-worker treated as real-agent benchmark, real subagent boundary omitted, or natural-language action reliability overclaimed. |
| Explanatory diagnostics | Test summary, artifact index, next-step boundary. |
| Not concluded | No product readiness, no benchmark completion, no real-agent superiority, no scientific correctness. |
| Artifact | Final phase result/readiness addendum. |

## Forbidden Claims / Actions

- Do not claim the AI Junior PI prototype is product-ready.
- Do not claim live subagent integration unless a separate approved live-worker run exists.
- Do not use Claude acceptance as human approval.
- Do not imply streamed-output, multi-file-output, or concurrent-writer reliability.
- Do not treat fixture grammar success as free-form natural-language robustness or AI Junior PI capability.
- Do not interpret live-worker readiness if completeness, filesystem metadata trust, or grammar
  closure is unresolved.

## Exact Next-Phase Handoff Conditions

- Final handoff states the next recommended phase: live subagent output production into the wrapper,
  with explicit cost/runtime/credential boundaries.
- The handoff states that live-worker launch is not justified unless all local wrapper provenance,
  negative-control, and side-effect gates pass.
- The final verdict labels restart/packet outputs as controller-trace artifacts, not downstream
  operational usefulness or live-loop readiness.
- The final verdict cites the invariant-diff ledger instead of treating artifact presence as pass
  evidence.
- The final verdict labels completion sidecars as harness fixtures, not worker evidence.
- All completed local artifacts are discoverable.
- Remaining gaps are named.

## Stop Conditions

- Stop if final evidence cannot be stated without overclaiming.
- Stop if tests fail and cannot be repaired within the current evidence contract.

## End-Of-Phase Procedure

1. run the required local checks;
2. write a phase result / close record;
3. draft or refresh the next subplan;
4. review the next subplan for consistency, correctness, feasibility, artifact coverage, and boundary safety.

## Local Review / Repair Loop

Patch wording or evidence references if any claim outruns the artifacts. Rerun local validator and
Claude review for material claim-safety repairs.

## Skeptical Plan Audit

The final result should make the build more honest, not more grand. The strongest allowable claim
is local controller-wrapper mechanics with dummy/file-based worker outputs.
