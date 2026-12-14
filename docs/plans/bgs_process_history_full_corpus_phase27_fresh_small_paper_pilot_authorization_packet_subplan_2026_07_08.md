# BGS Process-History Phase 27 Subplan: Fresh Small-Paper Pilot Authorization Packet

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

Prepare the authorization and evidence packet required before the
audit-replicate controller attempts a fresh small-paper pilot. The packet must
make the next pilot launch safer and less stop-go by declaring the target
selection criteria, required protected actions, evidence contract, no-run
fallback, and exact nonclaims before any fresh web, runtime, MCMC, model-file,
publication, or final-claim boundary is crossed.

This phase does not run the pilot. It builds the launch packet.

## Entry Conditions

- Phase 26 protected-action surface is complete and validated.
- The lane state points to `arc_milestone_05_fresh_small_paper_pilot`.
- The controller can block `bounded_public_retrieval`, pydsge runtime, Dynare
  runtime, broad MCMC, source edits, publication, and final-claim escalation
  unless authorization is explicit.
- The current phase has no authorization to fetch new sources or run external
  scientific runtime commands.

## Required Artifacts

```text
docs/plans/bgs_process_history_full_corpus_phase27_fresh_small_paper_pilot_authorization_packet_subplan_2026_07_08.md
docs/plans/bgs_process_history_full_corpus_monograph_master_program_2026_07_07.md
docs/AIpostdoc/audit_replicate_controller/fresh_small_paper_pilot_authorization_packet_2026_07_08.md
docs/AIpostdoc/audit_replicate_controller/fresh_small_paper_pilot_candidate_criteria_2026_07_08.json
docs/AIpostdoc/audit_replicate_controller/fresh_small_paper_pilot_no_run_certificate_template_2026_07_08.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase27_result.md
```

Optional implementation artifacts, if this phase stays local and bounded:

```text
src/dynaremcp/audit_replicate.py
src/dynaremcp/cli.py
tests/test_audit_replicate_cli.py
```

## Required Checks And Reviews

Local checks:

```text
python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py
python3 docs/AIpostdoc/validate_mission_control.py
python3 -m pytest tests/test_audit_replicate_cli.py
python3 -m py_compile src/dynaremcp/audit_replicate.py src/dynaremcp/cli.py
```

If no code is changed, the pytest and py_compile checks may still be rerun as
regression checks because Phase 27 relies on the Phase 26 protected-action
surface.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can the controller prepare a fresh small-paper pilot launch packet that is specific enough to authorize later work without silently crossing protected boundaries now? |
| Baseline | Phase 26 protected-action surface and existing BGS replay/backtest control substrate. |
| Primary pass criterion | Packet states candidate selection criteria, required action authorizations, evidence gates, no-run fallback, stop conditions, and nonclaims. |
| Veto diagnostics | Packet authorizes runtime or retrieval implicitly; packet chooses a target without source criteria; packet lacks no-run certificate; packet treats BGS replay success as product readiness; packet omits final report/code gate. |
| Explanatory diagnostics | Candidate criteria count, protected action list, required artifacts, no-run fallback completeness. |
| Not concluded | A fresh pilot has run, exact replication is possible, product readiness, universal paper replication, scientific truth, or permission to run protected actions. |
| Preserving artifact | Fresh-pilot authorization packet and Phase 27 result note. |

## Candidate Target Criteria

A pilot target should be smaller than BGS and should preferably have:

- public paper PDF or stable access record;
- public code and data, or a narrow no-run route;
- a modest number of equations and figures/tables;
- no private or paywalled evidence requirement;
- a known executable surface, ideally Dynare, Python, R, or Matlab code;
- a final report target that can be read by a first-year PhD student;
- scope small enough that exact/partial/best-reconstruction status can be
  determined within a bounded pilot.

## Forbidden Claims And Actions

- Do not fetch new papers or repositories in this phase.
- Do not run pydsge, Dynare, MCMC, or model diagnostics in this phase.
- Do not edit source YAML/data/model files.
- Do not claim the fresh pilot has begun or succeeded.
- Do not claim product readiness, universal paper replication, final
  scientific truth, or committee acceptance.

## Handoff Conditions

The phase may hand off only when:

- the authorization packet exists and names the exact protected actions that a
  later pilot would need;
- the candidate criteria file exists and is machine-readable;
- the no-run certificate template exists;
- the packet states what explicit senior-PI authorization is still required;
- mission-control validation passes;
- the result note identifies the next safe launch or authorization step.

## Stop Conditions

Valid stops:

- Phase 27 packet is complete and validated.
- A target-selection decision requiring senior-PI preference is genuinely
  unavoidable.
- The controller schema cannot represent a needed authorization boundary
  without a design decision.

Invalid stops:

- The plan is written but no packet exists.
- The packet is generic and does not name protected actions.
- A target has not been selected, but no criteria/no-run/authorization fallback
  has been written.

## Skeptical Plan Audit

Verdict:

```text
PHASE27_PLAN_AUDIT_PASS_AS_LOCAL_AUTHORIZATION_PACKET_ONLY
```

The main risk is smuggling a fresh pilot launch into a planning phase. The
repair is explicit: this phase writes the packet and does not fetch or run.

The second risk is making a generic packet that cannot drive a future long
execution. The repair is to require candidate criteria, required protected
actions, no-run fallback, and exact handoff conditions.

The third risk is turning BGS replay success into product readiness. The
packet must preserve all product, universal-replication, and scientific-truth
nonclaims.
