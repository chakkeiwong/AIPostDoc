# CS74 Final Result

Date: 2026-06-30

Status:

```text
CS74_SUBAGENT_ENVELOPE_OPERATIONALIZED_CODEX_AND_CLAUDE_SURFACES_PASS_PR01
```

## Summary

CS74 turned the CS73 subagent-envelope repair into durable benchmark infrastructure:

- documented the surface-agent envelope contract;
- added immutable old-fail/new-pass fixture manifest;
- added regression tests proving CS72 old outputs remain machine-contract failures and CS73 exact-envelope
  outputs remain passes;
- added field-provenance checks so wrapper-filled fields are not mistaken for worker output;
- ran Claude Code worker `sonnet` / `medium` under the same envelope and packaged it successfully.

## Score Summary

| surface | runnable conditions | machine pass | human pass | leakage pass | primary pass | blocked product/runtime |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| CS73 Codex subagent envelope | 5 | 5/5 | 5/5 | 5/5 | 5/5 | `ai_junior_pi` blocked |
| CS74 Claude worker envelope | 5 | 5/5 | 5/5 | 5/5 | 5/5 | `ai_junior_pi` blocked |

## Checks

- Claude plan review Round 01: `VERDICT: REVISE`; plan patched for fixture immutability, exact scorer, field
  provenance, concrete artifacts, optional Claude blocker semantics, and near-term subagent scope.
- Focused surface-agent tests passed: `Ran 7 tests ... OK`.
- Full benchmark self-tests passed after implementation and after Claude worker packaging: `Ran 38 tests ... OK`.
- Claude worker packaged report assertion passed: `cs74_claude_report_ok`.

## Decision

CS74 passes as a PR-01 worker-surface operationalization result. The standard next worker-surface protocol
should use the CS74 envelope contract and regression gate.

## Non-Claims

- no product capability;
- no benchmark victory;
- no held-out performance;
- no raw API performance;
- no implementation readiness;
- no funding readiness;
- no scientific correctness;
- no AI Junior PI product/controller runtime readiness;
- no claim of generalization beyond PR-01.
