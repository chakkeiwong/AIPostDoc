# CS75 Phase 01 Subplan: Parametric Contract And Scorer Design

Date: 2026-06-30

## Phase Objective

Implement a separate parametric non-PR surface-agent prompt contract, scorer, and packager without changing the
CS72/CS74 PR-01 scorer semantics.

## Entry Conditions Inherited From Previous Phase

- Phase 00 plan boundary accepted or patched.
- PR-01 scorer is frozen.
- Product/runtime and raw API lanes remain out of scope.

## Required Artifacts

- Non-PR envelope contract note or extension.
- `surface_agent_generalization_contract.py`.
- `score_surface_agent_generalization.py`.
- `package_surface_agent_generalization_smoke.py`.
- Fixture manifest with externalized expected human-decision labels and short rationale.
- Phase 01 result note.

## Required Checks, Tests, Reviews

- `python3 -m py_compile` on new tools.
- Code inspection confirming no edits to `score_cs72_dual_axis.py` are needed.
- Draft or refresh Phase 02 subplan.
- Review Phase 02 subplan for consistency, feasibility, artifact coverage, and boundary safety.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can non-PR envelope IDs be represented parametrically while preserving exact-token scoring discipline? |
| baseline/comparator | PR-01 hardcoded prompt/scorer path, left untouched. |
| primary criterion | New tools compile, expose fixture-specific expected machine fields rather than hardcoded PR-01 IDs, use the same extractor/provenance path for all surfaces, and require fixture-supplied human-decision oracles. |
| veto diagnostics | PR-01 scorer loosened; expected fields inferred from model output; wrapper-filled fields can pass as captured output; acceptance-critical field provenance missing; product/runtime surface included. |
| explanatory diagnostics | Code paths, fixture definitions, extraction-veto behavior. |
| not concluded | Live worker compliance or benchmark validity. |

## Forbidden Claims Or Actions

- Do not modify PR-01 scorer semantics to get a pass.
- Do not generate product/controller runtime artifacts.
- Do not use raw model/API calls in this phase.
- Do not claim non-PR execution from compile success.
- Do not treat BP/PF/RR IDs as a complete ontology.

## Exact Next-Phase Handoff Conditions

Advance only with:

```text
CS75_PHASE_01_PARAMETRIC_TOOLS_COMPILE_READY_FOR_LOCAL_REGRESSION_TESTS
```

or stop with:

```text
CS75_PHASE_01_BLOCKED_BY_PARAMETRIC_CONTRACT_DESIGN
```

## Stop Conditions

Stop if implementation requires changing PR-01 semantics, hidden post-hoc field filling, package installs, or a
new project-direction decision.
