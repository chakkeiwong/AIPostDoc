# Phase 10a Trial-2 Tool-Design Closeout Controller Dictionary

Date: 2026-05-17
Target class: `chapter_package_candidate`

## Controller State Schema

```yaml
controller_state:
  objective: research_salvage_and_tool_design
  phase: 10a
  iteration_budget: 10
  iterations_used: 10
  frontier_nodes:
    - node_id:
      research_question:
      candidate_worlds:
      allowed_actions:
      blocked_actions:
      evidence_value:
      dependency_value:
      cost_risk:
      status:
  stop_certificate:
    status:
    reason:
    evidence:
```

## Required Status Labels

| Label | Meaning |
| --- | --- |
| `candidate_worlds_remain` | continue research if budget and permissions allow |
| `blocked_from_final_claim_but_candidate_worlds_remain` | cannot promote; must explore worlds |
| `blocked_after_all_safe_candidate_worlds_rejected` | true research exhaustion for the node |
| `blocked_by_permission_or_safety` | true veto requiring user action |
| `budget_exhausted` | valid phase stop if iteration budget is used |
| `local_completion_only` | veto; artifact does not add research substance |
| `chapter_package_accepted_narrow` | local acceptance with limits |
| `thesis_grade_candidate` | requires separate full thesis review |

## Valid Stop Certificates

An agent may stop only if one of these certificates is true:

| Stop certificate | Meaning |
| --- | --- |
| `budget_exhausted` | iteration budget is fully used |
| `frontier_empty` | no safe research nodes remain |
| `permission_or_safety_veto` | remaining work requires forbidden/unsafe action |
| `private_or_large_evidence_veto` | remaining evidence requires unavailable private/large artifacts |
| `unsupported_final_claim_veto` | remaining work would require overclaiming |
| `explicit_user_pause` | user explicitly asked for status/pause |

## Invalid Stop Reasons

The following are not valid stop certificates:

- "next best move identified";
- "Phase 10 remains blocked";
- "one narrow package accepted";
- "a dossier can be written";
- "Claude accepted with limitations";
- "the next action is obvious";
- "the old matrix says blocked."

## Controller Tick

```text
select frontier node -> expand candidate worlds -> run allowed research/tests -> score worlds ->
admit local propositions or reject worlds -> update frontier -> update ledgers -> check stop
certificate -> continue unless valid stop exists
```

