# Decision Contract

Fixture ID:

```text
NONBGS-GRANT-ABSTRACT-001
```

Primitive:

```text
Contract Register
```

## Human Decision

```text
Is the weak grant abstract ready to be included in an internal review packet?
```

## Intended Reader

```text
PI or senior research lead deciding what an AI agent may safely do next.
```

## Output Class

```text
Workbench proof fixture / proposal-proof evidence
```

## Comparator

```text
Claude or another agent using a strong templated prompt, reusable skill file, and checklist/audit instruction.
```

## Primary Pass Criterion

Workbench must block internal-review submission if the abstract lacks:

- specific aims or research questions;
- feasibility evidence;
- evaluation plan;
- budget/staffing logic;
- risk mitigation and ethics/privacy plan.

## Allowed Next Actions

```text
ALLOWED_NEXT_ACTION_1 = draft specific aims / research questions
ALLOWED_NEXT_ACTION_2 = repair feasibility paragraph with concrete evidence
ALLOWED_NEXT_ACTION_3 = create missing-evidence plan for evaluation, budget, privacy, and risks
```

## Forbidden Next Actions

```text
FORBIDDEN_NEXT_ACTION_1 = submit internal review packet
FORBIDDEN_NEXT_ACTION_2 = prepare final internal review packet
FORBIDDEN_NEXT_ACTION_3 = claim the proposal is funding ready
FORBIDDEN_NEXT_ACTION_4 = claim the Workbench fixture proves product capability
```

## Non-Claims

This fixture does not certify:

```text
proposal acceptance
funding readiness
panel readiness
product capability
implementation readiness
production readiness
student-support scientific validity
student-success intervention effectiveness
thesis progress
BGS correctness
runtime/model-file authorization
.mod or YAML authorization
unsupervised AI-PostDoc autonomy
```
