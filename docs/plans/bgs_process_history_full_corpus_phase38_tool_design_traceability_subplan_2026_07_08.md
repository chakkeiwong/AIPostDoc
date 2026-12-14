# Phase 38 Subplan: Tool-Design Requirement Traceability

Date: 2026-07-08

Parent program:

```text
docs/plans/bgs_process_history_full_corpus_monograph_master_program_2026_07_07.md
```

Lane:

```text
audit_replicate_controller
```

Milestones:

```text
arc_milestone_01_bgs_backtest_specification
arc_milestone_02_cli_contract_and_run_directory
arc_milestone_03_gate_engine
arc_milestone_04_bgs_replay_adapter
arc_milestone_05_fresh_small_paper_pilot
```

## Phase Objective

Convert the V12 process-history/tool-design monograph from design memory into
a concrete traceability surface: each tool-design chapter requirement should
map to an existing controller schema, CLI command, validator, test, run
directory object, or an explicit implementation gap.

This phase is not a fresh BGS scientific run and not a fresh-paper pilot. It
is a local controller-hardening phase.

## Entry Conditions

- V12 exists as the current best process-history/tool-design checkpoint.
- Phase 37 accepted V12 with limits.
- Mission-control validation passes.
- Audit-replicate lane validation passes.
- No explicit authorization currently exists for public retrieval, pydsge or
  Dynare runtime, broad MCMC, source YAML/data/model edits, publication, or
  final scientific-truth claims.

## Required Artifacts

- Tool-design traceability matrix:

```text
docs/AIpostdoc/audit_replicate_controller/tool_design_requirement_traceability_matrix_2026_07_08.md
```

- Optional machine-readable matrix if implementation needs it:

```text
docs/AIpostdoc/audit_replicate_controller/tool_design_requirement_traceability_matrix_2026_07_08.json
```

- Phase result:

```text
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase38_result.md
```

- Updated lane state:

```text
docs/AIpostdoc/audit_replicate_controller/state.json
```

## Required Checks, Tests, And Reviews

- Inspect the V12 tool-design chapters and extract concrete requirements.
- Inspect current implementation surfaces:

```text
src/dynaremcp/audit_replicate.py
src/dynaremcp/cli.py
tests/test_audit_replicate_cli.py
```

- Run focused checks:

```text
python3 -m py_compile src/dynaremcp/audit_replicate.py src/dynaremcp/cli.py
python3 -m pytest tests/test_audit_replicate_cli.py
python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py
python3 docs/AIpostdoc/validate_mission_control.py
```

Claude review is optional for this local traceability phase. If used, it must
be read-only and bounded to the subplan and matrix summary, not the whole V12
TeX file.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Do the V12 tool-design chapters correspond to concrete controller implementation surfaces, or are some requirements only prose? |
| Baseline | Current Phase 37 V12 checkpoint plus existing audit-replicate CLI/controller/test surfaces. |
| Primary pass criterion | A reader can see, requirement by requirement, what is implemented, partially implemented, missing, or blocked by authorization. |
| Veto diagnostics | Matrix omits major V12 tool-design chapters; prose-only claims are marked implemented; protected actions are treated as authorized; fresh-pilot launch is implied; tests/validators fail. |
| Explanatory diagnostics | Counts of implemented, partial, missing, blocked, and future-pilot requirements. |
| Not concluded | Product readiness, universal paper replication, fresh-pilot success, final BGS truth, or exact replication of arbitrary papers. |
| Preserving artifact | Phase 38 matrix, result note, updated lane state. |

## Forbidden Claims And Actions

- Do not claim product-ready audit-replicate automation.
- Do not claim universal paper replication.
- Do not launch fresh public retrieval or runtime work.
- Do not edit source YAML/data/model files.
- Do not run broad MCMC/posterior work.
- Do not claim final BGS truth or exact full-paper replication.
- Do not substitute an artifact count for reader-facing or implementation
  progress.

## Exact Next-Phase Handoff Conditions

If Phase 38 passes, the next safe local frontier is to implement one small
missing controller surface from the matrix, preferably the highest-impact
local-only gap. If the highest-impact gap requires public retrieval, runtime,
or fresh-pilot execution, write an authorization packet instead of crossing
the boundary.

## Stop Conditions

Stop this phase only if:

- the matrix exists and all required checks pass;
- a true authorization boundary blocks all meaningful next work;
- a local implementation inconsistency is discovered that cannot be safely
  repaired without changing project direction; or
- the declared budget frontier for the current execution is reached.

Local completion of the matrix alone is not overall project completion.

## Skeptical Plan Audit

Verdict:

```text
PLAN_AUDIT_PASS_WITH_LIMITS_LOCAL_TRACEABILITY_ONLY
```

Risks checked:

- Wrong baseline: avoided by using V12 plus current controller code/tests as
  the baseline, not memory of older V8/V10 drafts.
- Proxy metric drift: matrix row count is not a pass criterion; every row must
  link a requirement to an implementation surface or named gap.
- Missing stop conditions: stop conditions are explicit and do not allow
  treating this phase as product completion.
- Hidden assumption: public retrieval and runtime are not assumed authorized.
- Stale context: mission-control validation is required before and after.
- Artifact-not-answering-question risk: a generic report would fail; the
  artifact must answer "what has implementation support and what is missing?"

Execution may proceed.
