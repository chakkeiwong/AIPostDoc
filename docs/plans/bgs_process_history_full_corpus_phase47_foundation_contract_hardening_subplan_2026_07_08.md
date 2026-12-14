# Phase 47: Foundation-Contract Hardening Subplan

Status: in_progress

## Phase Objective

Convert the V15 lesson "foundation first, then debugging" into a validated
local controller surface. The audit-replicate run directory should contain a
`foundation_contract.json` artifact that records the foundation gate, source-led
derivation obligations, no-shortcut rules, and nonclaim boundaries before later
runtime, candidate-tree, or report claims are interpreted.

## Entry Conditions

- Audit-replicate mission control validates.
- Repository mission control validates.
- Phase 46 V15 theme-sequence and same-object bridge hardening is closed.
- Existing local replay/backtest run directory behavior must remain green.

## Required Artifacts

- `src/dynaremcp/audit_replicate.py` creates, validates, and refreshes
  `foundation_contract.json`.
- `src/dynaremcp/cli.py` exposes
  `dynaremcp audit-replicate foundation-contract <run_dir>`.
- `tests/test_audit_replicate_cli.py` covers positive refresh behavior,
  malformed contract blocking, and safe protected-action registration.
- Traceability/report-blueprint surfaces mention the foundation contract where
  it governs tool-design behavior.
- Phase 47 result note records checks and remaining limits.

## Checks / Reviews

- `python3 -m py_compile src/dynaremcp/audit_replicate.py src/dynaremcp/cli.py`
- `python3 -m pytest tests/test_audit_replicate_cli.py`
- `python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py`
- `python3 docs/AIpostdoc/validate_mission_control.py`

## Evidence Contract

Question: Does the controller now enforce a local foundation-first contract
rather than merely having a `foundation/` folder?

Baseline/comparator: V15 controller state after Phase 46, where the foundation
gate existed as directory/template evidence but no first-class contract file
was generated or validated.

Primary pass criterion: init creates a valid `foundation_contract.json`; the CLI
can refresh it; validation blocks malformed, shortcut, synthetic, or
claim-promoting foundation contracts.

Veto diagnostics: protected-action generation crashes; validation accepts a
missing or weak foundation contract; report/tool traceability ignore the new
contract; existing tests regress; mission-control validators fail.

Explanatory diagnostics: requirement status counts, test count, validation
summary, and phase result prose.

Not concluded: automatic foundation generation, equation extraction,
product-readiness, fresh-pilot launch, final BGS truth, or universal replication
capability.

## Skeptical Plan Audit

Pass with repair target. The plan is worth executing only if the new contract is
validator-enforced. A file created by init but ignored by validation would be
artifact-count drift. The partial constant already in the code is unsafe by
itself because `local_foundation_contract_write` lacks an action scope. This
phase therefore must patch creation, validation, CLI dispatch, protected-action
scope, tests, and traceability together.

## Forbidden Claims / Actions

- Do not claim product readiness.
- Do not claim automatic foundation derivation or source parsing.
- Do not launch public retrieval, Dynare, pydsge, broad MCMC, or source-file
  edits.
- Do not treat this local contract as fresh BGS scientific evidence.

## Handoff Conditions

- Focused checks pass.
- Phase result note written.
- Audit-replicate state updated to the next local frontier.
- Remaining limits explicitly preserve the fresh-pilot and product-readiness
  boundary.

## Stop Conditions

- Stop only if focused checks pass and the phase result closes; or
- a code/test conflict appears that cannot be resolved without changing the
  broader controller contract; or
- a protected action boundary is reached.
