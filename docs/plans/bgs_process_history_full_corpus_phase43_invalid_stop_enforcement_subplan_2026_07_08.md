# Phase 43 Subplan: Invalid-Stop Enforcement Surface

Date: 2026-07-08

## Phase Objective

Turn the BGS process-history lesson "do not stop after a local artifact while the
scientific endpoint remains open" into a validated local audit-replicate command
surface.

This phase implements or protects audit-replicate milestone:

```text
arc_milestone_03_gate_engine
```

It also supports milestone 05 by preventing a future fresh pilot from closing
after a single screen, figure, diagnostic, or report scaffold.

## Entry Conditions

- Repository mission control and audit-replicate lane mission control have been
  read.
- Both mission-control validators accept the current control plane.
- Phase 42 has created a local hypothesis-node authoring surface.
- The current active frontier is local-only product hardening unless a separate
  fresh-pilot authorization is granted.

## Required Artifacts

- `src/dynaremcp/audit_replicate.py` patched with a stop-check schema, writer,
  validator, and local command helper.
- `src/dynaremcp/cli.py` patched with
  `dynaremcp audit-replicate stop-check`.
- `tests/test_audit_replicate_cli.py` patched with focused valid and invalid
  stop-check coverage.
- `docs/AIpostdoc/audit_replicate_controller/tool_design_requirement_traceability_matrix_2026_07_08.md`
  and JSON refreshed if TD07 status changes.
- Phase result record under
  `docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/`.
- Audit-replicate lane state updated to the next frontier after checks pass.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can the controller mechanically reject a stop attempt when the endpoint remains open and safe frontier work remains? |
| Comparator | Existing Phase 42 behavior: state-machine vocabulary exists, but invalid stops are only design language. |
| Primary pass criterion | A CLI stop-check accepts only the declared valid stop classes and rejects local-artifact completion with endpoint/safe-frontier still open. |
| Veto diagnostics | Run directory validation fails; stop-check accepts an invalid local-artifact stop; malformed stop records validate; TD07 still says no enforcement surface exists. |
| Explanatory diagnostics | Status payload, state-machine checker fields, traceability matrix status counts. |
| Not concluded | Product readiness, universal paper replication, fresh-pilot launch, final BGS truth, or a long-running supervisor runtime. |
| Preserved artifact | `stop_checks.jsonl` in a run directory plus tests and Phase 43 result record. |

## Skeptical Plan Audit

- Wrong baseline risk: treating the existing state-machine vocabulary as
  enforcement. Mitigation: add a real CLI command and tests that fail on invalid
  stop attempts.
- Proxy metric risk: counting a stop-check file as autonomy. Mitigation:
  nonclaim boundary says this is local enforcement only, not a long-running
  supervisor.
- Missing stop condition risk: accepting any free-form status text. Mitigation:
  use a small vocabulary for endpoint, safe frontier, senior-PI boundary, and
  budget frontier statuses.
- Hidden assumption risk: "budget reached" could become a loophole. Mitigation:
  require state preservation when the budget frontier is the stop reason.
- Artifact-not-answering-question risk: a design note alone would not prevent
  early stopping. Mitigation: command, validator, and tests must execute.

Audit verdict:

```text
PASS_AFTER_SCOPE_NARROWING_LOCAL_ENFORCEMENT_ONLY
```

## Forbidden Claims And Actions

- Do not claim product readiness or universal replication capability.
- Do not launch public retrieval, pydsge, Dynare, broad MCMC, or fresh pilot
  runtime.
- Do not edit source BGS YAML/data/model files.
- Do not describe this as a real long-running supervisor runtime.
- Do not call a blocked phase report an overall project completion.

## Exact Handoff Conditions

Next phase may begin only if:

- focused tests pass;
- both mission-control validators pass;
- `stop-check` rejects the invalid-artifact-stop fixture;
- `stop-check` accepts at least one real valid stop class;
- Phase 43 result records the remaining limitation.

## Stop Conditions

Stop only if:

- a required local check fails and the fix is not obvious after focused repair;
- a permission boundary is reached;
- implementation would require runtime/public-retrieval authorization; or
- the local enforcement surface passes and the next safe frontier is recorded.
