# Claude Plan Review Prompt Round 01

We are in `/home/chakwong/python/DynareMCP`.

Review target class: `stop_reasonableness_plan_governance`.

Review the actual plan file:

- `docs/plans/dynaremcp_bgs_stop_reasonableness_drift_guard_revision_plan_2026-05-19.md`

Also inspect the learning-note entries it cites:

- `docs/AIpostdoc/learning_notes/ai_postdoc_process_failure_ledger_2026-05-17.md`
- `docs/AIpostdoc/learning_notes/ai_postdoc_remedy_outcome_ledger_2026-05-17.md`
- `docs/AIpostdoc/learning_notes/forensic_model_tree_search_notes_2026-05-15.md`

Task:

Audit whether the proposed governance revision would prevent the latest AI-postdoc failure:

- honest under-spend treated as closeout;
- stopping despite unspent budget and safe frontier;
- local artifact optimization or label compliance substituting for the master program goal;
- Claude artifact-quality acceptance substituting for controller-stop validity;
- "next best move" being summarized instead of executed.

Claude has hard veto power inside this target class.

Reject if the plan:

- adds another honesty label without a liveness guard;
- fails to distinguish artifact quality from stop validity;
- fails to audit controller intention;
- allows `budget_not_honestly_spent` to become a valid terminal state when safe frontier remains;
- omits a role-scoped protection for learning notes and review records;
- lacks concrete acceptance criteria for the master program and subplans.

Return exactly one of:

- `ACCEPT`
- `REJECT`

Then provide concise file-level findings with line citations and required patches if rejected.
