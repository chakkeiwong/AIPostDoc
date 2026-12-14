# CS76 Phase 02 Subplan: Complete DG/RS/SI Taxonomy Surface Coverage

Date: 2026-06-30

## Phase Objective

Extend the CS75 parametric surface framework to the remaining non-PR families DG, RS, and SI, preserving the
frozen PR-01 gate and BP/PF/RR tests.

## Entry Conditions Inherited From Previous Phase

- Phase 01 readiness map accepted.
- DG/RS/SI are classified as locally executable surface-taxonomy gaps.
- Product/runtime, raw API, and model-file actions remain out of scope.

## Required Artifacts

- Updated or new CS76 non-PR fixture manifest entries for DG/RS/SI with externalized human oracles.
- Updated prompt/scorer/packager tests if needed.
- Local score report and optional bounded Codex subagent surface smoke for DG/RS/SI.
- Phase 02 result/close record.
- Refreshed Phase 03 subplan.

## Required Checks, Tests, Reviews

- `python3 -m py_compile` on touched tools.
- Focused CS76/DG/RS/SI tests.
- Full benchmark self-test suite.
- If bounded Codex subagent smoke is run, package outputs and rerun full tests.
- Claude review only if scorer semantics or claim boundary materially changes.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the existing selected non-PR surface framework cover DG/RS/SI without scorer drift? |
| baseline/comparator | CS75 BP/PF/RR parametric framework and frozen PR-01 regression gate. |
| primary criterion | DG/RS/SI local tests pass, BP/PF/RR tests still pass, legacy PR-01 tests still pass; optional surface smoke passes if run. This closes local taxonomy surface coverage only. |
| veto diagnostics | PR-01 scorer drift; BP/PF/RR regression broken; human oracle implicit; field provenance missing; runtime/model-file boundary crossed. |
| explanatory diagnostics | Per-family scorecards and veto lists. |
| not concluded | Held-out performance, baseline superiority, product capability, broad ontology completeness. |

## Forbidden Claims Or Actions

- Do not claim held-out or product results.
- Do not claim complete ontology; this closes required matrix-family surface coverage only.
- Do not claim taxonomy coverage as held-out performance, benchmark victory, baseline superiority, or proposal strength.
- Do not run product/controller runtime, raw API, package installs, or model-file work.

## Exact Next-Phase Handoff Conditions

Advance only with:

```text
CS76_PHASE_02_DG_RS_SI_SURFACE_COVERAGE_ACCEPTED_READY_FOR_HELDOUT_DESIGN
```

or stop with:

```text
CS76_PHASE_02_DG_RS_SI_SURFACE_COVERAGE_BLOCKED
```

## Stop Conditions

Stop/fail if any required DG/RS/SI row lacks an external human oracle, any field-provenance negative control
passes incorrectly, any BP/PF/RR or PR-01 regression fails, or passing requires changing frozen PR-01 semantics,
filling model-output fields post hoc, or crossing a runtime/API/model-file boundary.
