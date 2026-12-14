# Phase 40 Subplan: Source-Witness Provenance Hardening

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

Implement the next safe local Phase 38 partial row, TD02: strengthen the
source-witness ledger so local BGS seed artifacts carry deterministic
provenance fields, including hash status and access status, without launching
public retrieval or runtime.

## Entry Conditions

- Phase 38 traceability matrix exists.
- Phase 39 V13 document/readback exists.
- Mission-control validators pass.
- Public retrieval and runtime remain unauthorized.

## Required Artifacts

- Updated `src/dynaremcp/audit_replicate.py`
- Updated `tests/test_audit_replicate_cli.py`
- Phase result:

```text
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase40_result.md
```

## Required Checks

```text
python3 -m py_compile src/dynaremcp/audit_replicate.py src/dynaremcp/cli.py
python3 -m pytest tests/test_audit_replicate_cli.py
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate init --paper BGS --out /tmp/bgs_phase40_source_witness_run
python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py
python3 docs/AIpostdoc/validate_mission_control.py
```

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can the controller preserve local seed-source provenance better by recording hash/access status for BGS seed artifacts? |
| Baseline | Phase 38 TD02 status: partial local surface with BGS D447 seed-only witness ledger and no local hash/access status. |
| Primary pass criterion | `run_manifest.seed_artifacts` and `source_witnesses.jsonl` include valid local hash/access fields for present seed artifacts, and validation rejects malformed provenance. |
| Veto diagnostics | Hash fields are invented without reading files; missing seed files are treated as hashed; public retrieval is implied; tests/validators fail. |
| Explanatory diagnostics | Number of seed artifacts with local hash status. |
| Not concluded | Fresh corpus capture, public source retrieval, universal provenance handling, product readiness, or final BGS truth. |
| Preserving artifact | Code/tests, accepted probe run, Phase 40 result note. |

## Forbidden Claims And Actions

- Do not fetch public sources.
- Do not run pydsge, Dynare, or MCMC.
- Do not edit source model/data/YAML.
- Do not claim fresh-pilot launch or product readiness.
- Do not claim hash status proves scientific correctness.

## Exact Next-Phase Handoff Conditions

If Phase 40 passes, TD02 can be upgraded from partial seed-only witness ledger
to a stronger partial local provenance surface. It still remains partial
because generic public corpus capture is not implemented.

## Stop Conditions

Stop this phase only if code/tests/validators pass, or if local provenance
hashing cannot be safely implemented without changing project direction.

## Skeptical Plan Audit

Verdict:

```text
PLAN_AUDIT_PASS_WITH_LIMITS_LOCAL_HASH_PROVENANCE_ONLY
```

This plan is safe because it only reads existing local seed artifacts and
records deterministic hashes/access status in generated local run directories.
It does not fetch sources, run models, or promote hash existence to scientific
truth. The main risk is overclaiming generic corpus capture; the evidence
contract explicitly forbids that.
