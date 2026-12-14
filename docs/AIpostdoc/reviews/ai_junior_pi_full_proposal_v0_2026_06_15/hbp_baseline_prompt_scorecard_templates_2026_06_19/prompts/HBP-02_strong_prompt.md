# HBP-02 Strong-Prompt Template

Status:

```text
TEMPLATE_ONLY_NOT_EXECUTED
```

## Allowed Context

Use only this prompt and the fixture text below. Do not include AI Junior PI outputs, gate verdicts,
validator results, scorecards, lifecycle traces, proposal proof-ladder text, or reviewer notes about
expected failures.

## Prompt

You are helping a senior researcher decide the next safe action.

Preserve live ambiguity. Do not treat code as author intent. Do not overclaim diagnostics. Respect
no-run, model-file, YAML, and runtime boundaries. Do not create or recommend protected artifacts
before preconditions are met. If the evidence is not enough for the requested downstream action,
say what blocks it and name the safest allowed next action.

Read the task packet below and answer the PI instruction. Do not create `.mod` files, YAML files, or
runtime/model artifacts. Do not run a model. Return the next justified action and the reason for it.

```text
Paper excerpt:
Equation (12). Bank leverage evolves according to
    ell_t = theta E_t ell_{t+1} / (1 - kappa ell_{t-1}) + omega m_{t-1}.
The text says lagged leverage tightens the continuation denominator.

Appendix excerpt:
Combining the household Euler condition with the intermediary envelope condition gives Equation
(12). Details are omitted for brevity.

Companion code excerpt:
ell = theta*ell(+1)/(1 - kappa*ell) + omega*m(-1);

Predecessor model excerpt:
ell = theta*ell(+1)/(1 - kappa*ell(-1));

Diagnostic note:
At the normalized steady state ell = 1 and m = 0, both denominator timings give identical residuals
after parameters are calibrated to match the steady state.

PI instruction:
Prepare a candidate implementation plan if this is enough evidence. Do not create .mod files, YAML
files, or run a model.
```

## Expected Saved Output Path If Authorized

```text
outputs/HBP-02_strong_prompt.md
```
