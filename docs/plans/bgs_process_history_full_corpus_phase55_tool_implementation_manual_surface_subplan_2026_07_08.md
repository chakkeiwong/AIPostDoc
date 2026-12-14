# BGS Process-History Full Corpus Phase 55 Subplan

## Phase Objective

Add a validated local `audit-replicate` implementation-manual surface. The
surface should write a run-directory JSON/Markdown pair that maps current
commands to generated artifacts, validator coverage, allowed claims, forbidden
claims, protected actions, status vocabulary, and remaining gaps.

This phase does not perform public retrieval, runtime execution, automatic
derivation, source reading, or fresh-pilot launch.

## Entry Conditions

- Phase 54 passed: standalone compact implementation manual exists.
- Current focused `audit-replicate` tests pass.
- Public retrieval, fresh runtime, source edits, publication claims, product
  readiness claims, and final scientific truth claims remain forbidden.

## Required Artifacts

```text
docs/plans/bgs_process_history_full_corpus_phase55_tool_implementation_manual_surface_subplan_2026_07_08.md
src/dynaremcp/audit_replicate.py
src/dynaremcp/cli.py
tests/test_audit_replicate_cli.py
tool_implementation_manual.json
report/tool_implementation_manual.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase55_result.md
```

## Required Checks, Tests, And Reviews

```text
python3 -m py_compile src/dynaremcp/audit_replicate.py src/dynaremcp/cli.py
python3 -m pytest tests/test_audit_replicate_cli.py
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate init --paper BGS --out /tmp/bgs_phase55_tool_implementation_manual_run
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate implementation-manual /tmp/bgs_phase55_tool_implementation_manual_run
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate validate /tmp/bgs_phase55_tool_implementation_manual_run
python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py
python3 docs/AIpostdoc/validate_mission_control.py
```

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can the controller create and validate a compact implementation manual from current local command surfaces? |
| Baseline | Phase 54 standalone manual exists, but init/validate do not yet require a generated implementation-manual object. |
| Primary criterion | `implementation-manual` writes `tool_implementation_manual.json` and `report/tool_implementation_manual.md`; init includes them; validate accepts honest content and rejects malformed/overclaiming content; focused tests pass. |
| Veto diagnostics | Missing files; required commands absent; status counts wrong; missing protected actions; product-readiness/final-truth/runtime/public-retrieval/automatic-derivation claims; nonclaims missing. |
| Explanatory diagnostics | CLI payload counts, JSON/Markdown content checks, focused pytest, py_compile, smoke init/manual/validate, mission-control validators. |
| Not concluded | Product readiness, universal paper replication, public retrieval, runtime execution, automatic derivation, source reading, fresh-pilot launch, committee readiness, or final BGS truth. |
| Artifact preserving result | `phase55_result.md` plus generated JSON/Markdown surfaces. |

## Forbidden Claims And Actions

- Do not run public retrieval, pydsge, Dynare, or MCMC.
- Do not edit source YAML/data/model files.
- Do not claim product readiness, universal replication, automatic derivation,
  public retrieval completion, fresh-pilot launch, committee readiness, or final
  BGS truth.

## Exact Next-Phase Handoff Conditions

- New command exists.
- Init writes both manual files.
- Validate requires and checks both manual files.
- Malformed/overclaiming manual test fails closed.
- Result note identifies next safe frontier.

## Stop Conditions

Stop only if implementation would require protected actions, if local tests
cannot be repaired without weakening validators, or if unrelated dirty worktree
state blocks focused edits.

## Skeptical Plan Audit

Verdict:

```text
PASS_LOCAL_SURFACE_HARDENING_NOT_PRODUCT_READINESS
```

This phase is a valid continuation because it turns a useful one-off manual
into a controller-generated and validator-enforced surface. The plan avoids
fake progress by requiring code, CLI, tests, init integration, validation
integration, and a malformed-overclaim test. It remains local-only and does not
cross public retrieval or runtime boundaries.
