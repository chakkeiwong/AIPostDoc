# Phase 40 Result: Source-Witness Provenance Hardening

Date: 2026-07-08

Parent plan:

```text
docs/plans/bgs_process_history_full_corpus_phase40_source_witness_provenance_subplan_2026_07_08.md
```

Milestone:

```text
arc_milestone_05_fresh_small_paper_pilot
```

## Verdict

```text
PHASE40_COMPLETE_WITH_LIMITS_LOCAL_SOURCE_WITNESS_PROVENANCE
```

Phase 40 implemented the next safe local Phase 38 partial row, TD02. The
audit-replicate run manifest and source-witness ledger now preserve
deterministic local provenance for BGS seed artifacts:

- `access_status`;
- `hash_status`;
- `sha256`;
- `size_bytes`.

The validator now checks that present local seed artifacts have computed
SHA-256 hashes and sizes, that missing artifacts are not falsely reported as
hashed, and that `source_witnesses.jsonl` matches the manifest provenance.

## Artifacts

```text
src/dynaremcp/audit_replicate.py
tests/test_audit_replicate_cli.py
/tmp/bgs_phase40_source_witness_run/run_manifest.json
/tmp/bgs_phase40_source_witness_run/source_witnesses.jsonl
```

## Probe Result

The accepted local probe created a BGS run directory at:

```text
/tmp/bgs_phase40_source_witness_run
```

The generated `run_manifest.json` contains 11 BGS D447 seed artifacts with
`access_status: local_file_present`, `hash_status: sha256_computed`, 64-character
SHA-256 hashes, and byte sizes. `source_witnesses.jsonl` mirrors those fields.

This probe strengthens the local witness ledger. It does not fetch a fresh
public corpus.

## Checks

The implementation was exercised by the following checks:

```text
python3 -m py_compile src/dynaremcp/audit_replicate.py src/dynaremcp/cli.py
python3 -m pytest tests/test_audit_replicate_cli.py
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate init --paper BGS --out /tmp/bgs_phase40_source_witness_run
python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py
python3 docs/AIpostdoc/validate_mission_control.py
```

Focused test coverage includes a malformed-provenance failure case:

```text
tests/test_audit_replicate_cli.py::test_audit_replicate_validate_blocks_malformed_source_witness_provenance
```

## Interpretation

Phase 40 upgrades TD02 from a seed-only witness ledger with weak provenance to
a stronger seed-only local provenance surface. That is real controller
hardening because the future tool should never confuse an unverified local path
with a durable source witness.

The surface remains partial. It does not implement public retrieval, DOI/URL
capture, public access hashes, paywall/access blocker rows, or a fresh pilot
corpus.

## Nonclaims

This phase does not claim:

- fresh-pilot launch;
- public-source retrieval;
- generic corpus capture;
- BGS scientific truth;
- exact full-paper replication;
- product-ready audit-replicate automation;
- universal paper-replication capability.

## Next Frontier

The next safe local frontier is either:

1. continue the reader-facing V14 monograph repair by splitting process history
   into shorter themed chapters followed by several tool-design chapters; or
2. choose another partial Phase 38 row, such as hypothesis-node authoring,
   invalid-stop enforcement, or runtime-rung writer stubs, without crossing
   public retrieval or runtime boundaries.
