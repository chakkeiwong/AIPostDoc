# BGS Process-History Full Corpus Phase 52 Subplan

## Phase Objective

Implement a local candidate-family registry scaffold. The registry should make
the hypothesis-tree discipline inspectable: start from a baseline, keep
multiple hypotheses alive, rank by source/code/math/diagnostic support, expand
the most reasonable live branch, and preserve falsifiers.

This phase does not discover new candidates and does not run diagnostics.

## Entry Conditions

- Phase 51 passed: source-corpus manifest scaffold is generated and validated.
- `hypothesis_nodes.jsonl` can store individual node cards.
- Public retrieval, runtime execution, source edits, publication, product
  readiness claims, and final scientific truth claims remain forbidden.

## Required Artifacts

```text
src/dynaremcp/audit_replicate.py
src/dynaremcp/cli.py
tests/test_audit_replicate_cli.py
candidate_tree/candidate_family_registry.json
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase52_result.md
```

## Required Checks, Tests, And Reviews

```text
python3 -m py_compile src/dynaremcp/audit_replicate.py src/dynaremcp/cli.py
python3 -m pytest tests/test_audit_replicate_cli.py
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate init --paper BGS --out /tmp/bgs_phase52_candidate_family_run
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate candidate-family-registry /tmp/bgs_phase52_candidate_family_run
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate validate /tmp/bgs_phase52_candidate_family_run
python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py
python3 docs/AIpostdoc/validate_mission_control.py
```

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can the controller create and enforce a family-level candidate-tree contract before runtime or fresh source inspection? |
| Baseline | Individual hypothesis nodes exist, but family-level ranking and expansion rules are implicit. |
| Primary criterion | Init and `candidate-family-registry` write `candidate_tree/candidate_family_registry.json`; validation accepts honest local-only content and rejects missing, malformed, or overclaiming registries. |
| Veto diagnostics | Missing registry, missing families, invalid weights, missing expansion/falsifier policy, final truth/exact replication/runtime claims, or missing nonclaims. |
| Explanatory diagnostics | CLI payload counts, JSON content checks, pytest, py_compile, smoke validation. |
| Not concluded | Algorithmic candidate discovery, final candidate set, exact replication, runtime diagnostics, product readiness, or final BGS truth. |

## Forbidden Claims And Actions

- Do not create new scientific nodes without source/code rationale.
- Do not run pydsge, Dynare, or broad MCMC.
- Do not collapse candidate families to one final model.
- Do not claim exact BGS replication, final candidate authority, product
  readiness, or final scientific truth.

## Exact Next-Phase Handoff Conditions

- The run directory contains `candidate_tree/candidate_family_registry.json`.
- The validator rejects malformed or overclaiming registry content.
- The result record identifies the next safe frontier.

## Stop Conditions

- Stop only if the local scaffold cannot be validated without weakening
  runtime/source-edit/final-claim boundaries or if an unrelated dirty-worktree
  conflict blocks focused tests.

## Skeptical Plan Audit

Pass. This phase answers a real failure from the BGS history: node cards alone
do not guarantee disciplined branch expansion. The phase remains safe because
it records family scaffolds and expansion policy only; it does not discover,
rank from fresh evidence, or execute candidates.
