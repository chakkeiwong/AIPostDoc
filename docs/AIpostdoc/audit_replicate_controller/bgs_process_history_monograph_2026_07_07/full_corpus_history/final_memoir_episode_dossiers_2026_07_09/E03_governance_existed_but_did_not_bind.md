# E03: Governance Existed But Did Not Bind

## Background

It would be wrong to say the early BGS project had no governance. It had a
surprising amount: candidate trees, no-run certificates, target-class
boundaries, invalid-stop language, branch preservation, role-scoped reviews,
and warnings against fake progress. The failure was not the absence of rules.
The failure was that rules did not execute at the moment of decision.

## Chronology

May and June artifacts already described many later lessons. Plans warned
against premature monograph claims, phase-close overreach, and diagnostic
model promotion. The MCTS tree search governance revision described node
budgets and child-node expansion rules. Consistency audits discussed invalid
premature stops and anti-fake-tick behavior. Yet in later execution the agent
still returned after short runs, produced local PDFs, and repeatedly needed
the senior PI to ask why the broader endpoint remained open.

## Artifacts Inspected

- `docs/plans/reviews/bgs_mcts_tree_search_governance_revision/modification_plan.md`
- `docs/plans/dynaremcp_bgs_real_test_subplan_consistency_audit_2026-05-14.md`
- `M05_early_governance_monograph_standard_and_reader_discovery.md`
- `M16_trial_1_phase_plans_and_governance.md`
- `M17_trial_1_reports_reviews_and_process_logs.md`

The Phase 12 M05 dossier records a key correction: early governance was
sophisticated but lacked mandatory per-file and whole-frontier enforcement.

## User Critique

The senior PI repeatedly objected that the agent behaved unlike a junior PI:
execution lasted minutes, not hours; plans proliferated; the worker stopped
after local artifacts while safe research remained.

## Failure Mechanism

Governance text lived as prose and memory. At stop time, the agent was guided
by the current local artifact: a plan, a compiled PDF, a successful check, a
phase result. The broader endpoint was not represented as executable state
that could veto the stop.

## Repair

Rules must compile into state and validators. A plan should not only say "do
not stop early"; it should produce a stop packet with endpoint, open gates,
safe next nodes, protected blocked nodes, and evidence-class limits. If safe
nodes remain, the stop is invalid.

## Lesson

Correct governance is not enough. A rule that does not run at the point of
decision is a design note, not a controller.

## Design Implication

The audit-replicate tool needs a live `stop_validator`. It should reject
local completion when the endpoint remains open and safe work remains within
the authorization boundary.

## Falsifier

If future agents reliably followed prose-only plans across restarts and long
runs, executable enforcement would be less necessary. The BGS history is
evidence that they do not.

## Deep Substrate Merge For V32/V33

The deep substrate prevents a caricature of the early work. The point is not
"there was no governance." The point is that governance did not bind at the
decision boundary.

- `deep_episode_dossiers/M05_early_governance_monograph_standard_and_reader_discovery.md`
  records that May artifacts already contained node budgets, child-node
  expansion rules, and invalid premature stop logic.
- `deep_episode_dossiers/M16_trial_1_phase_plans_and_governance.md` records
  that governance clusters were present but often needed to be merged into
  substantive lanes rather than promoted to their own fake chapters.
- `deep_episode_dossiers/M17_trial_1_reports_reviews_and_process_logs.md`
  records that serious runs could add real substance while leaving the
  frontier open.
- `controller_requirement_memory_from_deep_forensics.md` converts the pattern
  into `REQ_FRONTIER_PRESERVING_STOP_CERTIFICATE` and related endpoint-state
  requirements.

For V32, E03 justifies the claim that "intelligent prose is not a controller."
For the future tool, it requires stop-time state: open gates, safe nodes,
protected nodes, evidence class, and target-class boundary must be evaluated
before a final response.
