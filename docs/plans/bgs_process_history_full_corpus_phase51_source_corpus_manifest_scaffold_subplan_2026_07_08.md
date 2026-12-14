# BGS Process-History Full Corpus Phase 51 Subplan

## Phase Objective

Implement a local source-corpus manifest scaffold for the audit-replicate
controller. The manifest should distinguish current BGS D447 replay witnesses
from the richer corpus evidence a future fresh-paper run must capture.

This phase is local-only. It writes the contract for corpus capture; it does
not capture a new public corpus.

## Entry Conditions

- Phase 50 passed: foundation workbench scaffold files are generated and
  validated.
- Source witnesses currently cover BGS D447 seed artifacts only.
- Public retrieval, runtime execution, source edits, publication, product
  readiness claims, and final scientific truth claims remain forbidden.

## Required Artifacts

```text
src/dynaremcp/audit_replicate.py
src/dynaremcp/cli.py
tests/test_audit_replicate_cli.py
source_corpus/corpus_manifest.json
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase51_result.md
```

## Required Checks, Tests, And Reviews

```text
python3 -m py_compile src/dynaremcp/audit_replicate.py src/dynaremcp/cli.py
python3 -m pytest tests/test_audit_replicate_cli.py
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate init --paper BGS --out /tmp/bgs_phase51_source_corpus_run
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate source-corpus-manifest /tmp/bgs_phase51_source_corpus_run
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate validate /tmp/bgs_phase51_source_corpus_run
python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py
python3 docs/AIpostdoc/validate_mission_control.py
```

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can the controller create and enforce a corpus-intake contract without claiming that public source retrieval has happened? |
| Baseline | `source_witnesses.jsonl` records D447 seed files only. |
| Primary criterion | Init and `source-corpus-manifest` write `source_corpus/corpus_manifest.json`; validation accepts honest local-only content and rejects missing, malformed, or overclaiming corpus manifests. |
| Veto diagnostics | Manifest claims retrieval completed, source completeness, product readiness, final truth, or fresh corpus capture; required source slots or required fields missing; nonclaims missing. |
| Explanatory diagnostics | CLI payload counts, JSON content checks, pytest, py_compile, smoke validation. |
| Not concluded | Public retrieval, citation closure, source reading, code/data inspection, fresh pilot launch, product readiness, or final BGS truth. |

## Forbidden Claims And Actions

- Do not fetch public papers, code, data, errata, issue threads, or
  repositories.
- Do not treat BGS D447 seed files as a fresh public corpus.
- Do not claim source completeness, citation closure, code/data inspection,
  product readiness, universal replication, exact BGS replication, or final
  scientific truth.

## Exact Next-Phase Handoff Conditions

- The run directory contains `source_corpus/corpus_manifest.json`.
- The validator rejects overclaim and malformed corpus-manifest content.
- The result record identifies the next safe frontier.

## Stop Conditions

- Stop only if the local scaffold cannot be validated without weakening public
  retrieval/runtime/source-edit boundaries or if an unrelated dirty-worktree
  conflict blocks focused tests.

## Skeptical Plan Audit

Pass. The planned command answers a real gap in TD02: current source witnesses
prove local seed-file presence, but not a durable corpus intake contract. The
phase remains safe because it does not retrieve sources, run code, or promote
the scaffold to source completeness.
