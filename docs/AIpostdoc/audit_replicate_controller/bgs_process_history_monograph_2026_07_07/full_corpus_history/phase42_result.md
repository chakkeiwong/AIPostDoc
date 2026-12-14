# Phase 42 Result: Hypothesis-Node Authoring And Ranking Surface

Date: 2026-07-08

Parent plan:

```text
docs/plans/bgs_process_history_full_corpus_phase42_hypothesis_node_authoring_subplan_2026_07_08.md
```

Milestone:

```text
arc_milestone_05_fresh_small_paper_pilot
```

## Verdict

```text
PHASE42_COMPLETE_WITH_LIMITS_LOCAL_HYPOTHESIS_NODE_AUTHORING
```

Phase 42 implemented the next safe local Phase 38 partial row, TD05. The
audit-replicate controller can now append a local hypothesis-node card to
`hypothesis_nodes.jsonl` with:

- source support;
- code support;
- diagnostic;
- falsifier;
- rank score;
- nonclaim boundary.

The validator now rejects malformed hypothesis nodes, including missing source
support, missing falsifier, rank scores outside `[0, 1]`, unknown nonclaims,
and duplicate node IDs.

## Implementation Delta

Updated:

```text
src/dynaremcp/audit_replicate.py
src/dynaremcp/cli.py
tests/test_audit_replicate_cli.py
docs/AIpostdoc/audit_replicate_controller/tool_design_requirement_traceability_matrix_2026_07_08.md
docs/AIpostdoc/audit_replicate_controller/tool_design_requirement_traceability_matrix_2026_07_08.json
```

Added local CLI:

```text
dynaremcp audit-replicate hypothesis-node <run_dir> \
  --node-id <id> \
  --lane <lane> \
  --ambiguity <text> \
  --hypothesis <text> \
  --source-support <text> \
  --code-support <text> \
  --diagnostic <text> \
  --falsifier <text> \
  --rank-score <0..1> \
  [--nonclaim-boundary <required BGS nonclaim>]
```

## Probe Result

Accepted probe run:

```text
/tmp/bgs_phase42_hypothesis_node_run
```

Commands:

```text
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate init --paper BGS --out /tmp/bgs_phase42_hypothesis_node_run
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate hypothesis-node /tmp/bgs_phase42_hypothesis_node_run --node-id TEST_NODE --lane "test lane" --ambiguity "test ambiguity" --hypothesis "test hypothesis" --source-support "source support" --code-support "code support" --diagnostic "diagnostic" --falsifier "falsifier" --rank-score 0.71
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate validate /tmp/bgs_phase42_hypothesis_node_run
```

Result:

```text
node_count: 3
rank_score: 0.71
validation: accepted
```

## Checks

```text
python3 -m py_compile src/dynaremcp/audit_replicate.py src/dynaremcp/cli.py
python3 -m pytest tests/test_audit_replicate_cli.py
python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py
python3 docs/AIpostdoc/validate_mission_control.py
```

Result:

```text
audit-replicate tests: 21 passed
mission-control validators: accepted
```

## Interpretation

Phase 42 turns the V14 candidate-tree lesson into a local controller surface.
The tool can now preserve a ranked conjectural node with explicit evidence and
falsifier instead of leaving ambiguity as prose only.

This remains a partial surface. It does not automatically discover nodes from
papers, code, YAML, or diagnostics. It does not rank fresh candidate families
algorithmically. Those stronger capabilities require a fresh pilot and, for
source/code inspection or runtime, explicit bounded authorization.

## Nonclaims

This phase does not claim:

- fresh-pilot launch;
- public-source retrieval;
- pydsge/Dynare runtime;
- algorithmic candidate discovery;
- final BGS scientific truth;
- product-ready audit-replicate automation;
- universal paper-replication capability.

## Next Frontier

The next safe local frontier is TD07 invalid-stop enforcement: add a command
that evaluates endpoint status, safe-frontier status, senior-PI boundary, and
budget frontier before accepting or rejecting a stop attempt. That would
directly implement the stop-governance lesson in V14 without crossing runtime
or public-retrieval boundaries.
