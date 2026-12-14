# BGS Process-History Phase 29 Subplan: Local Fresh-Pilot Target Screening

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

Prepare local-only target-screening artifacts for the fresh small-paper pilot,
using the Phase 27 authorization packet and candidate criteria. This phase
keeps the work moving without crossing bounded public retrieval, runtime,
source-edit, broad MCMC, publication, or scientific-claim boundaries.

This phase does not select a final pilot from the web, fetch papers, clone
repositories, run models, or execute scientific diagnostics.

## Entry Conditions

- Phase 27 fresh-pilot authorization packet exists.
- Phase 26 protected-action surface exists and blocks protected actions.
- The lane state points to `arc_milestone_05_fresh_small_paper_pilot`.
- Public retrieval and runtime remain unauthorized.

## Required Artifacts

```text
docs/plans/bgs_process_history_full_corpus_phase29_local_pilot_target_screening_subplan_2026_07_08.md
docs/AIpostdoc/audit_replicate_controller/fresh_small_paper_pilot_screening_form_2026_07_08.md
docs/AIpostdoc/audit_replicate_controller/fresh_small_paper_pilot_screening_ledger_template_2026_07_08.tsv
docs/AIpostdoc/audit_replicate_controller/fresh_small_paper_pilot_local_screening_readout_2026_07_08.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase29_result.md
```

## Required Checks

```text
python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py
python3 docs/AIpostdoc/validate_mission_control.py
python3 -m json.tool docs/AIpostdoc/audit_replicate_controller/fresh_small_paper_pilot_candidate_criteria_2026_07_08.json
```

If code is not changed, pytest and py_compile are not required for this phase.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can the next pilot launch start from a concrete screening form and ledger rather than an open-ended search? |
| Baseline | Phase 27 authorization packet and candidate criteria JSON. |
| Primary pass criterion | Screening form and ledger template enumerate the required evidence, protected-action boundaries, vetoes, no-run fallback, and promotion gates. |
| Veto diagnostics | Form implies public retrieval is already authorized; ledger lacks no-run/falsifier fields; screening criteria omit foundation/code/data/report gates; artifact claims a target has been selected. |
| Explanatory diagnostics | Field count, criterion coverage, protected-action boundary coverage. |
| Not concluded | A fresh pilot target has been selected, public retrieval is authorized, runtime is authorized, exact replication is possible, or product readiness exists. |

## Forbidden Claims And Actions

- Do not browse or fetch new sources.
- Do not run Dynare, pydsge, MCMC, or model diagnostics.
- Do not edit source YAML/data/model files.
- Do not claim a pilot has launched.
- Do not claim product readiness or universal paper replication.

## Handoff Conditions

The phase may hand off when:

- screening form exists;
- ledger template exists;
- readout states the exact next authorization choices;
- mission-control checks pass;
- all nonclaims remain explicit.

## Skeptical Plan Audit

Verdict:

```text
PHASE29_PLAN_AUDIT_PASS_LOCAL_ONLY_SCREENING
```

The main risk is pretending local screening is a fresh pilot. The phase avoids
that by producing templates and a readout only. The next launch still requires
explicit authorization for bounded public retrieval or runtime.
