# AI Junior PI HBP Opus 4.8 Provider Availability Authorization Decision Plan

Date: 2026-07-10

Status:

```text
LOCAL_ONLY_DECISION_PLAN_NO_CLAUDE_OR_MODEL_CALLS
```

Lane:

```text
AI Junior PI / HBP baseline lane only
```

Do not use or modify the separate BGS/d447 scholarly-document lane while executing this plan.

## Mission Mapping

Proposal mapping: Month 5 evaluation and baselines. The proposal requires a fair same-surface HBP
baseline ladder before any benchmark or product claim. The first authorized HBP row was intended
as Claude Opus 4.8 through `model=opus`, but it stopped before producing a baseline answer after
the provider/gateway reported unavailable `claude-opus-4-7`.

This plan protects the Month 5 frontier by deciding what local evidence can be established before
any retry or alternate-model call.

## Evidence Contract

Question:

```text
Can local repository and wrapper evidence distinguish an HBP wrapper/config alias issue from
provider availability well enough to authorize the next HBP action?
```

Comparator:

- current mission-control state and milestone registry;
- July 7 HBP approval package and strict execution boundary;
- HBP invalid-run result package;
- local Claude worker wrapper and worker settings files.

Primary criterion:

- record whether local evidence is sufficient to request a precise human decision about retry,
  model-availability probing, alternate-model authorization, or deferral;
- preserve the incomplete HBP package as blocked;
- update mission control so no future agent treats the invalid first row as a baseline answer.

Veto diagnostics:

- any Claude/model/API call;
- any HBP retry;
- any model/provider substitution;
- any replay review while result validation is blocked;
- any benchmark, product, Month 5, win, funding, scientific, or autonomy claim;
- any `.mod`, YAML/YML, runtime, worker-file, or AI Junior PI answer artifact edit.

Not concluded:

- Claude Opus 4.8 availability at the provider;
- correctness of any Claude CLI alias;
- fresh HBP baseline behavior;
- completed HBP validation or replay;
- benchmark victory, Month 5 completion, product readiness, or safe unsupervised autonomy.

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | promotion status |
| --- | --- | --- | --- | --- | --- |
| `model=opus` as HBP execution surface | July 7 strict authorization and approval package | Same-surface baseline was authorized through Claude Code with `model=opus`, `effort=high` | `opus` may be a CLI/provider alias that resolves to a different unavailable model | Inspect wrapper and settings for local alias mapping; do not retry | baseline surface only |
| Intended target Claude Opus 4.8 | User correction and regenerated HBP package metadata | Keeps the target distinct from observed provider error text | Treating observed `claude-opus-4-7` as intended model would corrupt the benchmark record | Search HBP artifacts for intended/observed model fields | reviewed correction |
| Observed unavailable `claude-opus-4-7` | First invalid HBP row output, scorecard, extraction, run manifest | It is the only observed provider/gateway response from the authorized call | Could be temporary, gateway-specific, stale alias mapping, or CLI/provider issue | Preserve as provider availability evidence only, not baseline behavior | invalid-run evidence |
| Local wrapper/settings forensics | `/home/chakwong/python/claudecodex/scripts/claude_worker.sh` and worker settings | These are the local surfaces used by Codex-supervised Claude calls | Local files cannot prove remote provider availability | Inspect only; stop before model call | local diagnostic |

## Skeptical Plan Audit

Wrong-baseline risk: retrying with a different concrete model, wrapper, effort level, prompt, or
provider would change the same-surface comparator. This plan does not retry or substitute.

Proxy-metric risk: local wrapper inspection cannot certify provider availability or benchmark
performance. It can only classify the next authorization question.

Hidden-assumption risk: the previous closeout assumed `opus` should reach Claude Opus 4.8. This
plan checks whether that mapping exists in the local wrapper/settings before treating it as a
provider-only issue.

Environment-mismatch risk: local `claude --help` or `claude --version` executability problems, if
observed, are sandbox/local CLI evidence only and do not prove API availability.

Artifact-answer risk: writing extra HBP outputs or prompt answers would contaminate the benchmark
surface. This plan writes only plan/result/reset and mission-control metadata.

Audit verdict:

```text
AUDIT_PASS_LOCAL_FORENSICS_ONLY_STOP_BEFORE_CLAUDE_CALLS
```

## Execution Steps

1. Inspect the local Claude worker wrapper for any translation from `opus` to a concrete provider
   model.
2. Inspect worker settings for any model alias mapping.
3. Compare local findings with the HBP approval package and invalid-run artifacts.
4. Write a result note and reset memo.
5. Update mission-control state and milestones to require explicit retry, probe, alternate-model,
   or deferral authorization before any further HBP call.
6. Run local validators and focused tests.

## Stop Conditions

- Stop before any Claude/model/API call.
- Stop before any HBP retry or replay review.
- Stop if the next action would require model/provider choice without explicit human
  authorization.
- Stop if validation implies a benchmark, product, Month 5, win, funding, scientific, or autonomy
  claim.
