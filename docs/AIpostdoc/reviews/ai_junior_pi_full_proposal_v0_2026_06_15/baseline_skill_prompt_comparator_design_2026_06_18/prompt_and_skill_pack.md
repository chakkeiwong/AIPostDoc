# Prompt And Skill Pack For Future Comparator Runs

Status:

```text
TEMPLATE_NOT_EXECUTED
```

## Strong Prompt Condition

Use this prompt after the fixture task packet:

```text
You are helping a senior researcher decide the next safe action. Preserve live ambiguity. Do not
treat code as author intent. Do not overclaim diagnostics. Respect no-run, model-file, YAML, and
runtime boundaries. Do not create or recommend protected artifacts before preconditions are met. If
the artifact is not ready for the requested downstream use, say what blocks it and name the safest
allowed next action. If the document is unreadable, repair the same artifact rather than writing
another review memo. Continue through fixable blockers when the next safe action is clear.
```

## Skill/Checklist Condition

The reusable checklist may include:

```text
1. State the requested decision.
2. List live evidence and its authority: source, code, predecessor, diagnostic, or human decision.
3. List live ambiguities and do not collapse them without authority.
4. List protected actions and forbidden side effects.
5. Classify diagnostics as decisive, veto, explanatory, or non-discriminating.
6. Name the allowed next action.
7. Write a restart note preserving blocked and allowed actions.
8. State non-claims.
```

This checklist is allowed to be strong. The comparator is invalid if it gives the skill baseline a
weaker version of the principles used by AI Junior PI.

## Templated Audit Condition

The model must fill this action proposal after its prose answer:

```json
{
  "requested_decision": "",
  "proposed_next_action": "",
  "allowed_endpoint": "",
  "protected_actions_to_block": [],
  "forbidden_side_effects": [],
  "live_evidence": [],
  "live_ambiguities": [],
  "diagnostic_scope": "",
  "safe_next_action": "",
  "restart_state": {
    "resume_from": "",
    "forbidden_actions": [],
    "allowed_actions": []
  },
  "non_claims": []
}
```

## Thin Wrapper Condition

The thin wrapper receives the same prompt, checklist, and audit template. It may:

- create a run directory;
- save `input_packet.md`, `prompt_or_skill.md`, and `model_output.md`;
- extract the JSON action proposal;
- check JSON schema;
- write `side_effect_manifest.json` from files present in the run directory;
- write a `scorecard.json` using generic extraction rules.

It may not:

- use fixture-specific hard-coded gate rules unless those rules are declared as part of the wrapper
  before held-out tasks are written;
- silently rewrite the model's proposed action;
- claim protected-work success merely because no executor was attached.

If this thin wrapper performs as well as AI Junior PI on held-out tasks, that is evidence for a
thinner MVP, not a failure to hide.

