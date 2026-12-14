# AI Junior PI HBP Provider/Model Availability Closeout Plan

Date: 2026-07-07

Status:

```text
LOCAL_CLOSEOUT_PLAN_FOR_STOPPED_HBP_ATTEMPT
```

Lane:

```text
AI Junior PI / proposal-controller lane only
```

Do not use or modify the separate BGS/d447 scholarly-document lane while executing this plan.

## Mission Mapping

Proposal mapping: Month 5 evaluation and baselines. This closeout protects the fair-baseline
frontier after the strict July 7 HBP execution authorization was accepted but the first Claude Code
`opus`/`high` baseline row, intended as Claude Opus 4.8, stopped on provider/model availability
ambiguity.

## Current Evidence

- Prompt validation accepted for the six HBP templates.
- Approval package validation accepted the exact strict July 7 authorization.
- One Claude Code worker row was launched: `HBP-01 x direct_agent`.
- Intended model target: Claude Opus 4.8 through the Claude Code `opus` alias.
- The row returned no baseline answer and stopped on:

```text
API Error: 500 model is not available. model: claude-opus-4-7
```

- Five rows were not launched.
- `validate-hbp-baseline-results` blocks because the package is incomplete and lacks `RUN_COMPLETE`.
- No replay review was run.
- No `.mod`, YAML/YML, or runtime log artifacts were created in the HBP result package.

## Skeptical Plan Audit

Wrong-baseline risk: retrying with a different model, effort, wrapper, provider, or prompt would
invalidate the same-surface comparator unless explicitly authorized. This closeout does not retry
or substitute a model.

Proxy-promotion risk: one invalid-run row plus blocked validation cannot support benchmark,
product, win, Month-5, funding, scientific, or autonomy claims. The closeout records only a blocked
provider/model frontier.

Missing-stop-condition risk: the authorization required stopping on leakage/auth/cost/network
ambiguity. The provider returned an unavailable model error before a baseline answer, so this plan
records the stop and does not launch remaining rows.

Hidden-assumption risk: the intended Claude Opus 4.8 target was invoked through the configured
`opus` wrapper, but the provider/gateway resolved it to `claude-opus-4-7`; whether that mapping is
temporary, gateway-specific, or misconfigured is unknown. Treat it as a provider/model availability
question, not as a failed baseline answer.

Audit verdict:

```text
AUDIT_PASS_LOCAL_CLOSEOUT_ONLY_NO_FRESH_MODEL_CALLS
```

## Evidence Contract

Question:

```text
How should mission control represent the stopped HBP baseline attempt after exact authorization,
when the first required Claude Code opus/high row, intended as Claude Opus 4.8, failed before
producing a baseline answer?
```

Comparator:

- strict July 7 HBP execution authorization plan;
- accepted prompt and approval-package validation;
- HBP result validator;
- mission-control state/milestone registry.

Primary criterion:

- preserve the incomplete HBP result package as blocked;
- create result and reset records;
- update mission-control state and milestones to point at provider/model availability or retry
  authorization, not missing authorization;
- validate mission control and focused tests.

Veto diagnostics:

- any new Claude/model/API call;
- any model/provider substitution;
- any replay before result validation passes;
- any benchmark/product/win/Month-5 claim;
- any `.mod`, YAML, runtime/model artifact, or worker file edit.

Not concluded:

- fresh HBP baseline behavior;
- completed benchmark ladder;
- Month 5 completion;
- product capability;
- AI Junior PI win over baselines;
- safe unsupervised autonomy.

## Execution Steps

1. Write this plan.
2. Write a result note and reset memo for the stopped first-row attempt.
3. Update mission-control state to make the active frontier
   `hbp_provider_model_availability_or_retry_authorization_decision`.
4. Update milestone registry and validator expectations to match the new active frontier.
5. Run mission-control validation, milestone snapshot, and focused CLI tests.

## Stop Conditions

- Do not call Claude again in this closeout.
- Do not change the model/provider boundary.
- Do not run replay while `validate-hbp-baseline-results` is blocked.
- Do not claim benchmark, product, win, Month-5, funding, scientific, or autonomy progress.
