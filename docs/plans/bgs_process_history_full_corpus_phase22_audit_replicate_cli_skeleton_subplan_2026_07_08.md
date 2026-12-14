# BGS Process-History Phase 22 Subplan: Minimal Audit-Replicate CLI Skeleton

Date: 2026-07-08

Parent master program:

```text
docs/plans/bgs_process_history_full_corpus_monograph_master_program_2026_07_07.md
```

Lane milestone:

```text
arc_milestone_02_cli_contract_and_run_directory
```

## Phase Objective

Implement the smallest local `dynaremcp audit-replicate` skeleton that can
initialize and validate a BGS replay/backtest run directory from the Phase 21
contracts.

This phase is intentionally narrow. It does not fetch papers, run pydsge,
run Dynare, generate scientific results, or produce a final report. It only
turns the BGS backtest specification into an inspectable run-directory
substrate.

## Entry Conditions Inherited From Phase 21

- `bgs_backtest_specification_2026_07_07.md` exists.
- `audit_replicate_controller_object_contracts_2026_07_08.md` exists.
- Phase 21 result identifies CLI/run-directory skeleton as the next frontier.
- Existing `dynaremcp` CLI is the public command surface.

## Required Artifacts

```text
src/dynaremcp/audit_replicate.py
src/dynaremcp/cli.py
tests/test_audit_replicate_cli.py
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase22_result.md
```

## Required Checks, Tests, And Reviews

- Run focused tests:

```text
python3 -m pytest tests/test_audit_replicate_cli.py
```

- Run mission-control validators:

```text
python3 docs/AIpostdoc/validate_mission_control.py
python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py
```

- Run a local command smoke test in `/tmp`.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can the repo create and validate a BGS replay/backtest run directory for the future audit-replicate controller? |
| Baseline | Phase 21 BGS backtest specification and object contracts. |
| Primary pass criterion | `dynaremcp audit-replicate init --paper BGS --out <dir>` creates the required local artifacts and `dynaremcp audit-replicate validate <dir>` accepts them. |
| Veto diagnostics | Runtime/model execution; source YAML/data/model edits; missing seed artifacts; missing nonclaims; missing seven gates; product-readiness or final-BGS truth claim. |
| Explanatory diagnostics | Focused pytest output, validator payload, smoke-test payload. |
| Not concluded | Product readiness, universal paper replication, fresh BGS result, final BGS truth, exact replication, or working full controller. |
| Preserving artifact | Phase 22 result note plus focused test output. |

## Forbidden Claims And Actions

- Do not run pydsge, Dynare, MCMC, posterior, or model diagnostics.
- Do not edit BGS source YAML/data/model files.
- Do not claim product readiness.
- Do not claim fresh BGS scientific evidence.
- Do not claim the full `audit-replicate` controller exists.

## Exact Next-Phase Handoff Conditions

Phase 22 hands off when the CLI skeleton can create and validate a BGS
backtest run directory and the result note records tests and limits.

If accepted, the next frontier is Phase 23: gate-engine and state-transition
hardening, including JSON-schema-style validation and resume behavior.

## Stop Conditions

Valid stops:

- Focused tests and smoke checks pass.
- A real implementation blocker appears.

Invalid stops:

- Plan written but no code.
- Code written but no tests.
- Command initializes files but validator does not check gates.

## Skeptical Plan Audit

Verdict:

```text
PHASE22_PLAN_AUDIT_PASS_NARROW_CLI_SKELETON
```

The implementation is scoped to local run-directory creation and validation.
It does not cross scientific runtime, model-file, external-source, or product
readiness boundaries. The primary risk is premature product overclaim, so the
new artifacts and tests must preserve nonclaims and label the command as a
BGS replay/backtest substrate only.
