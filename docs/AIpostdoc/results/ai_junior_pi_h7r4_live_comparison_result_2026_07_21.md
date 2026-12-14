# H7R4 Live Scholarly-Authoring Comparison Result

Date: 2026-07-21

Status: `invalid_concurrent_recovery_canary_gate_veto_nonrankable`

## Decision

H7R4 is invalid and non-rankable. It stopped after two model-backed calls when
recovery raced a still-live controller and caused action 2 to begin before the
predeclared canary inspection. No comparison, retention, retirement,
readability, scientific-correctness, M7, skill, or product claim follows.

The exact continuation veto is:

```text
continuation_veto_concurrent_recovery_canary_gate_violation
```

## Evidence Reached

The first C1 diagnosis completed and passed the v4 invocation boundary:

| Field | Value |
| --- | --- |
| Packet | `16,218` bytes |
| Durable state | `2` bytes |
| Input tokens | `104,545` |
| Cached input tokens | `45,568` |
| Output tokens | `4,102` |
| Wall time | `136.9` seconds |
| Unauthorized paths | none |
| Binding | controller-owned raw-to-bound response accepted |

This is descriptively lower than H7R3's first C1 diagnosis input count of
`293,188`, but one call cannot establish a reliable cost reduction or writing
benefit.

The already-started C1 edit also completed its provider invocation:

| Field | Value |
| --- | --- |
| Packet | `20,521` bytes |
| Durable state | `3,720` bytes |
| Input tokens | `304,405` |
| Cached input tokens | `147,968` |
| Output tokens | `13,464` |
| Wall time | `715.6` seconds |
| Unauthorized paths | none |

The edit was rejected locally. It reflowed unit 1 from controller-derived pages
`[2,3]` to `[2]`, but its final rendered declaration and fixed render directory
still contained `[2,3]`. It also self-reported a nearly empty continuation page,
an overfull moment-map line, and an unresolved temporal-history justification.

## Engineering Verdict

H7R4 did repair the H7R3 packet-hash transcription failure: neither worker was
asked to copy a packet hash, and the controller bound both raw responses. It
also kept packets within the frozen cap and fixed scratch paths.

H7R4 nevertheless exposed two new hard defects:

1. there was no exclusive liveness lock between dispatch and recovery, allowing
   recovery to race a still-running original controller; and
2. a fresh post-call validation failure left its call row as `started` instead
   of closing it with usage and validation errors.

H7R5 repairs both defects deterministically. That repair is engineering
evidence only and does not authorize another live comparison.

## Decision Table

| Decision field | Verdict |
| --- | --- |
| Primary reader/oracle criterion | Not evaluated |
| Hard validity veto | Fired: concurrent recovery crossed the canary inspection boundary |
| Candidate evidence | One accepted diagnosis; one rejected edit; no complete arm |
| Ranking | None |
| Next justified action | Preserve H7R4; validate H7R5 deterministic repair; require new PI authorization for any live run |
| Not concluded | No workflow advantage, readability gain, scientific correctness, M7 improvement, or skill integration |

## Run Manifest

| Field | Value |
| --- | --- |
| Git commit | `8976ed05eda3be36c3b54df6ae9ab24f9fc58bf3` |
| Contract | `tests/fixtures/scholarly_harness/h7r4/h7_contract.json` |
| Contract hash | `e752f60f02b741d1a73cb4bdd322de7cd014bef01133fc20f32f370bc406908b` |
| Model | `gpt-5.6-sol`, `xhigh` |
| Codex CLI | `0.144.5` |
| Run directory | `/tmp/scholarly_harness_h7r4_live_2026_07_21` |
| Attempts | `2` |
| Accepted actions | `1` |
| Plan | `docs/plans/ai_junior_pi_h7r4_reliable_scholarly_comparison_2026_07_21.md` |

## Protected Surfaces

M7, the installed readability skill, git `HEAD`, and the remote repository were
not changed. No commit or push occurred.

