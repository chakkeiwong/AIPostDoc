# Phase 42 Subplan: Hypothesis-Node Authoring And Ranking Surface

Date: 2026-07-08

Parent program:

```text
docs/plans/bgs_process_history_full_corpus_monograph_master_program_2026_07_07.md
```

Milestone:

```text
arc_milestone_05_fresh_small_paper_pilot
```

## Phase Objective

Implement the next safe local Phase 38 partial row, TD05: add a local
hypothesis-node authoring and ranking command so ambiguity can be preserved as
source-backed node cards instead of static replay notes only.

## Entry Conditions

- V14 exists and passes rendered readback.
- Phase 40 source-witness provenance is implemented.
- `hypothesis_nodes.jsonl` exists in the run directory, but currently only as
  static BGS replay rows.
- Public retrieval and runtime remain unauthorized.

## Required Artifacts

```text
src/dynaremcp/audit_replicate.py
src/dynaremcp/cli.py
tests/test_audit_replicate_cli.py
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase42_result.md
```

## Required Checks

```text
python3 -m py_compile src/dynaremcp/audit_replicate.py src/dynaremcp/cli.py
python3 -m pytest tests/test_audit_replicate_cli.py
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate init --paper BGS --out /tmp/bgs_phase42_hypothesis_node_run
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate hypothesis-node /tmp/bgs_phase42_hypothesis_node_run --node-id TEST_NODE --lane "test lane" --ambiguity "test ambiguity" --hypothesis "test hypothesis" --source-support "source support" --code-support "code support" --diagnostic "diagnostic" --falsifier "falsifier" --rank-score 0.71
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate validate /tmp/bgs_phase42_hypothesis_node_run
python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py
python3 docs/AIpostdoc/validate_mission_control.py
```

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can the controller write and validate a local hypothesis-node card with source support, code support, diagnostic, falsifier, rank score, and nonclaim boundary? |
| Baseline | TD05 in Phase 38: static BGS replay nodes exist, but there is no fresh node-card authoring or ranking command. |
| Primary pass criterion | CLI command appends a valid node card to `hypothesis_nodes.jsonl`; validation accepts valid cards and rejects malformed cards. |
| Veto diagnostics | Node can be written without source support or falsifier; rank score is out of range; unknown nonclaim is allowed; command implies public retrieval/runtime; tests fail. |
| Explanatory diagnostics | Node count and rank score. |
| Not concluded | Algorithmic candidate search, fresh-paper candidate expansion, BGS scientific truth, product readiness, or fresh-pilot launch. |
| Preserving artifact | Code/tests, accepted probe run, Phase 42 result note. |

## Forbidden Claims And Actions

- Do not fetch public sources.
- Do not run pydsge, Dynare, MCMC, or posterior diagnostics.
- Do not edit source model/data/YAML.
- Do not claim candidate expansion is algorithmic or scientifically complete.
- Do not claim product readiness or fresh-pilot launch.

## Exact Next-Phase Handoff Conditions

If Phase 42 passes, TD05 can be upgraded from static replay node ledger to a
stronger partial local node-authoring surface. It remains partial because the
controller still does not automatically discover or rank fresh nodes from
papers/code.

## Stop Conditions

Stop this phase only if node-card authoring/validation passes checks, or if a
safe local node surface cannot be implemented without crossing retrieval,
runtime, or scientific-claim boundaries.

## Skeptical Plan Audit

Verdict:

```text
PLAN_AUDIT_PASS_WITH_LIMITS_LOCAL_NODE_AUTHORING_ONLY
```

The plan answers a real V14 tool-design lesson and a Phase 38 partial row. It
does not launch protected actions. The main risk is overclaiming: a local
authoring command is not a candidate-search engine. The evidence contract
therefore requires explicit source/code support fields, falsifiers, rank-score
validation, and nonclaim boundaries.
