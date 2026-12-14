# V35 Rendered Readback Review

Date: 2026-07-09

Status: `ACCEPTED_AS_DESIGN_REMEDY_CANDIDATE_WITH_LIMITS`

Rendered artifact:
`docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v35.pdf`

Text extract:
`docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v35_pdf_text.txt`

## Reader Question

Does V35 repair the user's main critique that the design/remedy part was still
too hand-wavy and failed to explain how the same BGS failures would be
prevented by an actual future tool?

## Readback Verdict

Yes, with limits. V35 is a materially better design-remedy candidate than V34.
It no longer only says "use validators" or "continue safe nodes." It now
explains a product architecture, run-directory memory, scheduler/frontier
behavior, stop-time state machine, validator contracts, current CLI skeleton
boundaries, implementation tickets, and a worked lifecycle.

## What Improved

The design section now says what the one-command tool actually is: not a magic
button, but a governed lifecycle backed by run state, evidence classes, action
gates, and stop validation.

The run-directory chapter gives concrete memory objects:
`run_manifest.json`, `endpoint_state.json`, `phase_state.json`,
`frontier_node_ledger.jsonl`, `evidence_class_ledger.jsonl`,
`claim_ledger.jsonl`, and `report_delta_ledger.jsonl`.

The scheduler chapter gives a real behavioral model: frontier nodes, node
selection rules, stop-time states, stop packet, heartbeat-as-state, and a local
supervisor loop.

The validator chapter maps BGS failures to validator inputs and expected
verdicts. It covers invalid stops, checkpoint scope, objective delta,
foundation-before-debugging, best reconstruction, proxy promotion, review
scope, anti-shrink, and anti-ledger failures.

The CLI chapter distinguishes current local skeleton surfaces from missing
product behavior. It names the existing commands but does not claim product
readiness.

The implementation-ticket chapter makes the remedy falsifiable. Each ticket
states what to build, what acceptance test should reproduce the old failure,
and what verdict should result.

## Failure-Mode Audit

- FM01 early stop: materially addressed by frontier-node ledger, scheduler,
  stop packet, invalid-stop verdict, and ticket 2.
- FM02 checkpoint completion: materially addressed by checkpoint-limit
  validator and final-response packet.
- FM03 artifact/PDF-as-progress: materially addressed by objective-delta gate
  and report-delta ledger.
- FM04 governance text not binding: materially addressed by executable state,
  scheduler transitions, and validator contracts.
- FM05 design slogan without mechanism: materially addressed by product
  architecture, tickets, fixture verdicts, and current-skeleton boundaries.
- FM06 source/foundation skipped: addressed by foundation readiness gate and
  ticket 4.
- FM07 exact blocker as endpoint: addressed by best-reconstruction validator
  and ticket 5.
- FM08 proxy promotion: addressed by evidence-class and validation-rung
  ledger and ticket 6.
- FM09 review scope: addressed by review-scope validator and final-response
  packet.
- FM10 corpus enumeration mistaken for absorption: partially addressed by
  source-corpus worker and report composer; product implementation remains
  future work.
- FM11 reader veto / unreadable report: addressed by report composer with
  reader veto and anti-ledger/anti-shrink tests.
- FM12 protected boundary paralysis: addressed by protected-action gate with
  safe continuation and ticket 3.

## Remaining Weaknesses

V35 is still a document blueprint, not the implemented tool. The next product
work should implement the objective-delta validator and frontier-node scheduler
in code.

The PDF has typographic roughness around long code identifiers and long chapter
headers. This should be polished later, but it does not undermine the current
design-remedy objective.

The design section is stronger, but the whole monograph is still not a final
100--200 page memoir acceptance package. It is a candidate with explicit
remaining gaps.

## Nonclaims

V35 does not claim product readiness, universal paper replication, final BGS
truth, fresh runtime execution, fresh public retrieval, or committee
acceptance.
