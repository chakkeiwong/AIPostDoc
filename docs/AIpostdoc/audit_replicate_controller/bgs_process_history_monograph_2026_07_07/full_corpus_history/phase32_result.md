# Phase 32 Result: Local No-Run Certificate Generator

Date: 2026-07-08

Parent plan:

```text
docs/plans/bgs_process_history_full_corpus_phase32_no_run_certificate_generator_subplan_2026_07_08.md
```

Milestone:

```text
arc_milestone_05_fresh_small_paper_pilot
```

## Verdict

```text
PHASE32_COMPLETE_WITH_LIMITS_LOCAL_NO_RUN_CERTIFICATE_GENERATOR
```

Phase 32 implemented a local no-run certificate path for blocked fresh-pilot
candidates. This is a controller fallback, not a pilot launch. It records why a
candidate cannot proceed under the current authorization boundary, what local
reconstruction remains possible, what would unblock the candidate, and which
scientific nonclaims must remain attached.

## Implemented Behavior

The run directory now includes:

```text
candidate_no_run_certificates.jsonl
```

The CLI now accepts:

```text
dynaremcp audit-replicate no-run-certificate <run_dir> \
  --candidate-id <id> \
  --title <title> \
  --blocking-action <protected_action_id> \
  --reason <reason> \
  --unblocker <text> \
  [--best-local-reconstruction <text>]
```

The certificate row records:

- candidate identity and title;
- blocking protected action;
- blocking reason;
- public-source, code/data, foundation, and runtime route statuses;
- best local reconstruction possible;
- evidence or authorization that would unblock the candidate;
- verdict class `candidate_requires_no_run_certificate`;
- allowed local conclusions;
- forbidden conclusions;
- BGS replay nonclaims plus pilot-specific nonclaims.

## Validation Added

Validation rejects:

- unknown blocked actions;
- safe local actions used as if they were blockers;
- missing candidate identity or title;
- missing blocking reason;
- missing best local reconstruction;
- missing unblocker;
- missing route-status fields;
- missing local-fallback allowed conclusion;
- missing forbidden conclusions for launch, retrieval, runtime, and exact replication;
- loss of required BGS nonclaims or pilot no-run nonclaims.

## Checks Run

```text
python3 -m py_compile src/dynaremcp/audit_replicate.py src/dynaremcp/cli.py
python3 -m pytest tests/test_audit_replicate_cli.py
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate --help
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate init --paper BGS --out /tmp/bgs_audit_replicate_phase32_smoke
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate no-run-certificate /tmp/bgs_audit_replicate_phase32_smoke --candidate-id PILOT_CANDIDATE_001 --title "TBD local candidate" --blocking-action bounded_public_retrieval --reason "Public retrieval is not authorized in this local phase." --unblocker "Explicit bounded public retrieval authorization." --best-local-reconstruction "Only a local candidate shell can be preserved before public sources are fetched."
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate validate /tmp/bgs_audit_replicate_phase32_smoke
python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py
python3 docs/AIpostdoc/validate_mission_control.py
```

Focused pytest result:

```text
15 passed
```

Mission-control validators accepted.

## Nonclaims

This phase does not claim:

- fresh pilot launch;
- public retrieval authorization;
- public retrieval completion;
- Dynare, pydsge, sampler, or model runtime authorization;
- exact pilot replication;
- product readiness;
- universal paper replication;
- final BGS truth.

## Next Frontier

The next local-only frontier is a report-generation contract: the controller
should be able to emit and validate a human-readable report blueprint for a
run directory so that future phases do not confuse governance artifacts with
reader-facing scientific report content.
