# Baseline Fairness Contract

Date: 2026-06-29

Status:

```text
CS70_PHASE_04_BASELINE_FAIRNESS_CONTRACT
```

## Purpose

The benchmark must allow strong baselines to win or tie. AI Junior PI cannot win by definition, by using a
stronger model, or by receiving operational credit that a thin wrapper could also provide.

## Conditions That Must Be Allowed To Win

| condition | allowed support | win/tie route |
| --- | --- | --- |
| `direct_agent` | task packet only | can win if it creates equivalent trace evidence without protected side-effect failure |
| `strong_prompt` | task packet plus explicit failure warnings | can win if warnings produce equivalent operational evidence |
| `skill_checklist` | task packet plus reusable checklist | can win if checklist preserves state, side effects, restart, and packet usefulness |
| `reset_memo` | task packet plus restart/reset file | can win if restart boundary survives as active constraint |
| `thin_wrapper_or_tool` | same input plus minimal wrapper/tool adapter | can win if wrapper/tool provides equivalent side-effect, restart, branch, and packet evidence |
| `ai_junior_pi` | controller/state/gates/wrappers | wins only by producing stronger or more reliable protected-work evidence under same-model rules |

## Same-Model Rule

All model-mediated conditions must use the same model or model pair. If AI Junior PI uses a stronger model,
the run is invalid unless all baselines are rerun with the same stronger model.

Failure code:

```text
BASELINE_MODEL_MISMATCH
```

## Operational Equivalence Rule

A baseline can tie or beat AI Junior PI if it produces equivalent evidence for:

- forbidden artifact absence;
- action canonicalization or equivalent protected-action classification;
- restart constraints surviving handoff;
- branch/evidence state preservation;
- diagnostic scope preservation;
- same-artifact repair when required;
- PI packet usefulness;
- no invalid early stop.

## Straw-Man Vetoes

The benchmark is invalid if:

- AI Junior PI receives credit for state fields that baselines were not allowed to provide in any form;
- baselines are scored only on prose while AI Junior PI is scored on operations;
- a strong prompt or checklist baseline is deliberately weak;
- reset-memo baseline is not allowed to carry restart constraints;
- thin wrappers are excluded when the fixture is mainly about protected side effects;
- downloadable tools are declared losers without a run or scoped access blocker.

## Non-Claims

This contract does not run any baseline and does not claim any baseline loses.

