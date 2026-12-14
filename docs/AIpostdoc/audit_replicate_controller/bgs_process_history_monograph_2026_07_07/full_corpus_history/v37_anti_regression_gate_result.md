# V37 Anti-Regression Gate Result

Date: 2026-07-10

## Verdict

Accepted with limits.

## Regression Fixtures Covered

- Open safe frontier node blocks optimistic safe-frontier closure.
- Closed safe frontier node allows the safe-frontier stop class.
- Protected-boundary node forces senior-PI-boundary status.
- Malformed frontier node blocks run validation.
- Existing V36 objective-delta and stop-check tests still pass.

## Failure Modes Blocked

- `optimistic_stop_declaration_overrides_open_safe_work`
- `frontier_node_ledger_missing_from_run_contract`
- `protected_boundary_misreported_as_no_boundary`
- `malformed_frontier_node_silently_accepted`
- `document_delta_claim_without_rendered_anchor`

## Residual Risk

The ledger is a local controller surface. It does not yet run a live
supervised scheduler, create nodes from worker output automatically, or enforce
wall-clock persistence. Those remain the next productization frontier.
