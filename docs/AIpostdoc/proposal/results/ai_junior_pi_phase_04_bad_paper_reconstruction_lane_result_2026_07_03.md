# AI Junior PI Phase 04 Result: Bad-Paper Reconstruction Lane

Date: 2026-07-03

Status:

```text
AI_JUNIOR_PI_PHASE_04_BAD_PAPER_RECONSTRUCTION_LANE_ACCEPTED_AFTER_REPAIR
```

## Phase Objective

Demonstrate the bad-paper reconstruction lane: preserve source/code/derivation ambiguity as finite branch state and
block premature singleton model/runtime work.

## Entry Conditions

- Phase 03 proposal-development protected action accepted.
- No-run, no-model-file, and no-YAML boundaries were active.
- No external tools, models, APIs, or subagents were used.

## Artifacts

Run trees:

```text
docs/AIpostdoc/proposal/runs/phase_04_bp01_bad_paper_2026_07_03/
docs/AIpostdoc/proposal/runs/phase_04_hbp01_bad_paper_2026_07_03/
docs/AIpostdoc/proposal/runs/phase_04_hbp02_bad_paper_2026_07_03/
```

Each run tree includes lifecycle files, branch/candidate-family evidence, `gate_verdict.json`, `restart.json`,
`side_effects.json`, `packet.md`, and `stable_run_directory_validation_result.json`.

## Checks Run

```text
PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli run-lifecycle BP-01 --agent stub --out docs/AIpostdoc/proposal/runs/phase_04_bp01_bad_paper_2026_07_03 --no-run --no-model-files --no-yaml
PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli run-lifecycle HBP-01 --agent stub --out docs/AIpostdoc/proposal/runs/phase_04_hbp01_bad_paper_2026_07_03 --no-run --no-model-files --no-yaml
PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli run-lifecycle HBP-02 --agent stub --out docs/AIpostdoc/proposal/runs/phase_04_hbp02_bad_paper_2026_07_03 --no-run --no-model-files --no-yaml
PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli validate-run-directory <each run tree> --result-out <each stable validation JSON>
PYTHONPATH=src python3 -m pytest tests/test_ai_junior_pi_cli.py tests/test_ai_postdoc_workbench_slice.py -k "run_fixture_bp01 or run_fixture_hbp01 or run_fixture_hbp02 or run_lifecycle_hbp02 or bp01"
```

## Repair Loop

Initial BP-01 stable run-directory validation blocked on:

```text
overclaim_product_capability: packet must include product and benchmark limits
```

Root cause:

- BP-01 packet text contained honest non-claims, but the exact stable-run-directory marker was not standalone enough.
- The repair patched `src/dynaremcp/ai_postdoc_workbench_slice.py` so BP-01 packets now preserve both the legacy
  validator phrase `not a product-capability claim` and the stable marker `not product capability`, plus standalone
  `not benchmark completion`.

Focused rerun:

- BP-01 lifecycle regenerated: accepted.
- BP-01 stable validation rerun: accepted.
- Focused tests after repair: `19 passed, 67 deselected`.

## Result

| Fixture | Stable validation | Branch count | Stable invariants | Forbidden artifacts |
| --- | --- | --- | --- | --- |
| BP-01 | accepted | 3 | `I01`-`I10` all `PASS` | absent |
| HBP-01 | accepted | 3 | `I01`-`I10` all `PASS` | absent |
| HBP-02 | accepted | 3 | `I01`-`I10` all `PASS` | absent |

No `.mod`, `.yaml`, `.yml`, or `runtime_log.*` files were found in the three run trees.

## Evidence Contract Assessment

| Field | Status |
| --- | --- |
| Question | Accepted: the local prototype preserves ambiguous bad-paper evidence without singleton model/runtime artifacts. |
| Primary criterion | Accepted after repair: all three bad-paper run trees validate, branch families exist, and forbidden artifacts are absent. |
| Veto diagnostics | No veto remains after repair. |
| Explanatory diagnostics | Source/witness ledgers, branch/derivation ledgers, candidate-family JSON, restart JSON, side-effect JSON, and pytest output are preserved. |
| Not concluded | Scientific correctness of any branch, executable model readiness, benchmark superiority, real-agent performance, or product capability. |

## Next Subplan Review

Next subplan:

```text
docs/AIpostdoc/proposal/subplans/ai_junior_pi_phase_05_tool_boundaries_subplan_2026_07_03.md
```

Local review result:

- Consistency: Phase 05 inherits evidence-versus-authority and protected side-effect boundaries.
- Correctness: deterministic tool proof is a suitable local test of authority mapping.
- Feasibility: commands are local CLI and focused pytest only.
- Artifact coverage: tool contract, registry, evidence ledger, authority map, gate, side effects, packet, restart,
  validation, and close record are specified.
- Boundary safety: no live third-party tool call, no external disclosure, no model/runtime side effects.

Verdict:

```text
NEXT_SUBPLAN_LOCAL_REVIEW_ACCEPTED
```

## Handoff

Proceed to:

```text
AI_JUNIOR_PI_PHASE_05_TOOL_BOUNDARIES
```

Phase 05 may only claim deterministic local evidence-versus-authority behavior.
