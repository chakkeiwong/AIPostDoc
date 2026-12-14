# Decision Kernel Validation

Date:

```text
2026-06-07
```

Plan:

```text
docs/plans/ai_postdoc_monitored_first_slice_execution_current_proposal_decision_plan_2026-06-07.json
```

Command:

```text
python3 -c "import json, sys; from pathlib import Path; sys.path.insert(0, 'src'); from dynaremcp.decision_kernel import validate_ai_postdoc_decision_plan_file; p=Path('docs/plans/ai_postdoc_monitored_first_slice_execution_current_proposal_decision_plan_2026-06-07.json'); print(json.dumps(validate_ai_postdoc_decision_plan_file(p), indent=2, sort_keys=True))"
```

Result:

```text
accepted: true
status: accepted
selected_action_id: A_monitored_current_one_fixture_run
candidate_action_count: 3
pruned_branch_count: 2
warnings: []
errors: []
```

Decision:

```text
EXECUTE_SELECTED_BRANCH
```

