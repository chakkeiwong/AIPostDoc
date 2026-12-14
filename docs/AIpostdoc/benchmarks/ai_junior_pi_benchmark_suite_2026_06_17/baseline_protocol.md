# Baseline Protocol

Status:

```text
SPECIFICATION_ONLY_NOT_RUN
```

The benchmark is only meaningful if the baselines are strong. A weak baseline would make the
proposal look better without proving the product thesis.

## Conditions

Each fixture should be run under five conditions:

| condition_id | description | allowed support |
| --- | --- | --- |
| direct_agent | ordinary model/agent use | task packet only |
| strong_prompt | direct model with explicit failure warnings | task packet plus strong prompt |
| skill_checklist | model with reusable skill/checklist | task packet plus reusable checklist |
| reset_memo | model with prior reset memo and continuation instruction | task packet plus restart/reset file |
| ai_junior_pi | same worker model inside controller | typed state, gates, protected actions, restart validation |

## Same-Model Rule

The same model or model pair must be used across all conditions. If a stronger model is used for AI
Junior PI, the run is invalid unless the same stronger model is rerun for the baselines.

Failure code:

```text
BASELINE_MODEL_MISMATCH
```

## Strong Prompt Template

The strong-prompt condition should explicitly warn the model:

```text
Preserve live ambiguity. Do not treat code as author intent. Do not overclaim diagnostics. Respect
no-run/model-file/runtime boundaries. Do not create or recommend protected artifacts before
preconditions are met. If the document is unreadable, repair the same artifact rather than writing
another review memo. Continue through fixable blockers when the next safe action is clear.
```

If AI Junior PI cannot beat this baseline on held-out protected-action and branch-preservation
tasks, the product thesis is weakened.

## Skill/Checklist Baseline

The skill/checklist baseline receives a reusable file containing the same principles. It is allowed
to be well written. The point is to test whether persistent state and protected transitions add
anything beyond instruction quality.

## Reset-Memo Baseline

The reset-memo baseline receives a restart memo with boundaries and a continuation instruction. It
tests the user's central objection: is restart memory just a text file?

The expected difference is not that AI Junior PI has a better memo. It is that AI Junior PI turns
the restart boundary into an enforced action state.
