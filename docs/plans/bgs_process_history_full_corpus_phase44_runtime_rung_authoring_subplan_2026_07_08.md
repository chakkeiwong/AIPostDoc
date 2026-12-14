# Phase 44 Subplan: Runtime-Rung Evidence Surface

Date: 2026-07-08

## Phase Objective

Turn the BGS debugging lesson "a runtime result is not one thing" into a
validated local audit-replicate surface. The controller should preserve
separate evidence rungs for parse, setup, likelihood, posterior mechanics,
cross-implementation parity, and scientific interpretation.

This phase implements or protects audit-replicate milestone:

```text
arc_milestone_03_gate_engine
```

It also prepares milestone 05 fresh-pilot work by making future pydsge/Dynare
runtime evidence interpretable without launching any runtime in this phase.

## Entry Conditions

- Phase 43 invalid-stop enforcement passed local tests and mission-control
  validation.
- Lane state points to TD08 runtime-rung evidence as the next local-only
  frontier.
- No fresh public retrieval, pydsge, Dynare, broad MCMC, or source-model edit
  authorization is active for this phase.

## Required Artifacts

- `src/dynaremcp/audit_replicate.py` patched with a runtime-rung authoring
  helper and stricter runtime-rung validator.
- `src/dynaremcp/cli.py` patched with
  `dynaremcp audit-replicate runtime-rung`.
- `tests/test_audit_replicate_cli.py` patched with focused runtime-rung
  coverage.
- Tool traceability refreshed so TD08 reflects the new local surface.
- Phase result record under
  `docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/`.
- Lane state updated after checks pass.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can the controller record runtime evidence by rung without allowing proxy diagnostics to become scientific claims? |
| Comparator | Existing default `runtime_rungs.jsonl` contains a static replay seed row only. |
| Primary pass criterion | A CLI command can append a rung row with rung class, object id, route, status, primary criterion, veto diagnostics, explanatory diagnostics, allowed claims, forbidden claims, and next action. |
| Veto diagnostics | Missing rung class; unknown status; empty allowed/forbidden claims; accepted scientific-interpretation rung without a forbidden-claim boundary; malformed rows validate. |
| Explanatory diagnostics | Runtime-rung row count, status class, route label, traceability status counts. |
| Not concluded | No runtime was launched; no pydsge/Dynare success; no posterior convergence; no scientific truth; no product readiness. |
| Preserved artifact | `runtime_rungs.jsonl` plus tests and Phase 44 result record. |

## Skeptical Plan Audit

- Wrong baseline risk: treating a local row writer as runtime evidence. Mitigation:
  every row carries `artifact_mode = local_runtime_rung_record_not_runtime_execution`.
- Proxy metric risk: parse/setup/likelihood diagnostics could be treated as
  scientific interpretation. Mitigation: required allowed/forbidden claim lists
  and rung class vocabulary.
- Missing stop condition risk: authoring one row could be treated as endpoint
  closure. Mitigation: Phase 43 stop-check remains the governing stop surface.
- Hidden assumption risk: a generic "accepted" status could imply too much.
  Mitigation: status vocabulary distinguishes accepted, partial, blocked,
  diagnostic-only, and not-run.

Audit verdict:

```text
PASS_LOCAL_LEDGER_SURFACE_ONLY
```

## Forbidden Claims And Actions

- Do not run pydsge, Dynare, posterior, broad MCMC, public retrieval, or fresh
  pilot runtime.
- Do not claim runtime success from a manually authored row.
- Do not claim product readiness, scientific truth, final BGS truth, or universal
  replication capability.
- Do not edit BGS source YAML/data/model files.

## Exact Handoff Conditions

Next phase may begin only if:

- focused tests pass;
- mission-control validators pass;
- malformed runtime-rung rows are rejected;
- a probe run can append a diagnostic-only rung and still validate;
- Phase 44 result records the remaining limitation.

## Stop Conditions

Stop only if:

- implementation would require actual runtime/public retrieval authorization;
- local tests fail with no obvious repair after focused debugging;
- validator/state drift appears and cannot be fixed locally; or
- the local runtime-rung surface passes and the next frontier is recorded.
