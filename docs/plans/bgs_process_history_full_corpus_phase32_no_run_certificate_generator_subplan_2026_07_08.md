# BGS Process-History Phase 32 Subplan: Local No-Run Certificate Generator

Date: 2026-07-08

Parent master program:

```text
docs/plans/bgs_process_history_full_corpus_monograph_master_program_2026_07_07.md
```

Lane milestone:

```text
arc_milestone_05_fresh_small_paper_pilot
```

## Phase Objective

Implement a local no-run certificate generator for blocked fresh-pilot
candidates. The certificate is a scientific fallback: it records why a
candidate cannot launch under current evidence/authorization, what can still be
learned locally, and what would unblock the candidate.

## Entry Conditions

- Phase 29 screening form/ledger/readout exist.
- Phase 31 pilot-screening package exists.
- Public retrieval and runtime are not authorized.
- The controller already validates `pilot_screening_package.json`.

## Required Artifacts

```text
docs/plans/bgs_process_history_full_corpus_phase32_no_run_certificate_generator_subplan_2026_07_08.md
src/dynaremcp/audit_replicate.py
src/dynaremcp/cli.py
tests/test_audit_replicate_cli.py
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase32_result.md
```

Run-directory artifact:

```text
candidate_no_run_certificates.jsonl
```

## Required Checks

```text
python3 -m pytest tests/test_audit_replicate_cli.py
python3 -m py_compile src/dynaremcp/audit_replicate.py src/dynaremcp/cli.py
python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py
python3 docs/AIpostdoc/validate_mission_control.py
```

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can the controller write and validate a candidate-specific no-run certificate without launching the pilot? |
| Baseline | Phase 29 no-run template and Phase 31 pilot-screening package. |
| Primary pass criterion | Command writes a JSONL certificate, validator accepts it, corruption tests reject malformed rows, and focused tests pass. |
| Veto diagnostics | Missing candidate identity, missing blocking action, unknown blocking action, missing best local reconstruction, missing unblocker, missing nonclaims, or wording implying retrieval/runtime happened. |
| Explanatory diagnostics | CLI payload, certificate JSONL row, pytest result. |
| Not concluded | Candidate selected for launch, public retrieval authorization, runtime authorization, exact replication, product readiness, final scientific truth. |

## Forbidden Claims And Actions

- Do not browse, fetch, or download sources.
- Do not run Dynare, pydsge, MCMC, or model diagnostics.
- Do not edit source model/YAML/data files.
- Do not claim a no-run certificate is a pilot result.
- Do not claim product readiness or universal replication capability.

## Handoff Conditions

The phase may hand off when:

- `candidate_no_run_certificates.jsonl` is initialized and validated;
- CLI can append a no-run certificate row;
- validation rejects malformed rows;
- focused tests and mission-control validations pass.

## Skeptical Plan Audit

Verdict:

```text
PHASE32_PLAN_AUDIT_PASS_LOCAL_NO_RUN_FALLBACK
```

The main risk is treating a no-run certificate as scientific replication. The
phase avoids that by labeling the row as local fallback only and requiring
nonclaims that retrieval, runtime, and exact replication did not occur.
