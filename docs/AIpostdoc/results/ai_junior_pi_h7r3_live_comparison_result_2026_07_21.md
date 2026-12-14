# H7R3 Live Scholarly-Authoring Comparison Result

Date: 2026-07-21

Status: `stopped_at_declared_call_budget_veto_incomplete_nonrankable`

## Decision

H7R3 did not complete the frozen comparison and cannot answer whether durable
argument state improves long-horizon scholarly authoring relative to the B1
baseline. The run stopped correctly when the controller found that the
remaining `39`-call ceiling could not cover the `40`-call worst-case frontier.
No additional model call is authorized under this contract.

The defensible product verdict is:

```text
comparison_invalid_incomplete_engineering_reliability_blocker
```

Neither retention nor retirement of the full harness is justified. No
condition is ranked, and no readability, scientific-correctness, M7, skill, or
product-readiness claim follows.

## What Ran

The tmux supervisor executed serially in the new run directory
`/tmp/scholarly_harness_h7r3_live_2026_07_21` under contract hash
`e3bc376a9f911e4cb9153c7150f118842bf1e482a41e143dd31bb94f6566bd90`.
It preserved `35` attempt directories and stopped without a concurrent or
manual dispatch.

| Item | Final state |
| --- | --- |
| Attempted model calls | `35` of `74` |
| Accepted calls | `23` |
| Counted fresh-call failures | `11` |
| Persistent B0 vetoes | `1` |
| Completed actions | `23` |
| Blocked actions | `1` |
| Skipped actions | `2` |
| Pending actions after stop | `40` |
| Recorded call wall time | `17,522.4` seconds |
| Recorded accepted/veto input tokens | `19,006,616` |
| Recorded accepted/veto output tokens | `514,801` |

Failed calls did not always expose token usage, so the token totals are lower
bounds, not a cost estimate.

## Arm Evidence

### f101 C1

Both bounded units completed diagnosis, edit/readback, and semantic
verification. The local verifiers accepted the two units within the synthetic
fixture's claim boundary. No global reader, blind reader, or oracle adjudicator
ran, so this is bounded unit evidence only.

### f101 B0

Unit 1 completed. Unit-2 edit/readback then failed post-call validation because
the rendered-page declaration and candidate TeX/PDF hashes were stale. The
controller terminally marked the arm `arm_vetoed`, blocked the failed action,
skipped its remaining unit verifier and global reader, and never retried B0.
This confirms the repaired persistent-arm behavior.

### f101 C2

Both units completed. The scheduled global review rejected the candidate for a
normalized-versus-raw equivalence-scale mismatch and a rank condition attached
to the row `X_i` rather than the stacked design matrix. The one allowed repair
corrected those two defects.

Fresh reverification still rejected the artifact. Three substantive findings
remained:

- all-pairs relative-price disturbances lacked cycle consistency or an
  explicit independent equation set;
- the promised lead-lag timing statistic and decision criterion were not
  defined; and
- the outcome rule could label a mixed set of equivalent and non-equivalent
  surviving branches as observationally equivalent.

The reverification also noted residual manual-page-break whitespace. C2 is
therefore not locally viable on f101 under its own global review. That is a
fixture-level result, not a general verdict on durable state.

### f101 B1

Unit 1 completed and its semantic verifier accepted the bounded slice. Unit 2
did not complete. Its diagnosis required one retry, and edit/readback timed out
twice. The first edit attempt also left unauthorized `.readback_*` image
directories in the isolated arm workspace; exact pre-state restoration removed
them. The second timeout exhausted the feasible continuation frontier.

### f102 And Final Evaluation

No f102 arm ran. No arm global reader, blind reader, oracle adjudicator, or
score ran. The primary criterion was therefore not evaluated.

## Engineering Failures

The `11` counted fresh-call failures were:

- `5` exact packet-hash binding failures;
- `4` 1,200-second timeouts;
- `1` rendered-page-map validation failure; and
- `1` stale candidate-PDF hash failure.

The hash failures were not semantic ambiguity: model outputs copied the
required 64-character packet hash incorrectly. The large packets and long
model calls are also material. For example, the first accepted diagnosis alone
reported `293,188` input tokens. These observations make invocation and output
binding reliability a prerequisite for another comparison; they do not show
that any writing condition is better or worse.

## Decision Table

| Decision field | Verdict |
| --- | --- |
| Primary criterion | Not evaluated: blind-reader and oracle stages never ran |
| Promotion vetoes | C2 f101 global reverification rejected; B0 f101 terminally vetoed |
| Continuation veto | Fired: remaining call ceiling `39` below worst-case remaining `40` |
| Main uncertainty | f102 transfer behavior and all blinded condition comparisons are unknown |
| Next justified action | Stop this run; require a new PI decision before any redesigned comparison |
| Not concluded | No ranking, retention, retirement, M7 improvement, skill integration, or general capability claim |

## Inference Status

| Evidence class | Status |
| --- | --- |
| Hard veto screen | Supported for B0 persistent validation and total call-budget infeasibility |
| Statistically supported ranking | None |
| Descriptive-only differences | C1/C2/B1 local f101 behavior and failure counts only |
| Default readiness | Not supported |
| Next evidence needed | A newly authorized, redesigned contract that first resolves binding, packet-size, timeout, and budget reliability, then completes both fixtures and blinded evaluation |

## Four-Ledger Audit

| Ledger | Verdict |
| --- | --- |
| Reader comprehension | Some f101 units were locally learnable, but no global/blind reader completed; whole-artifact comparison is not checked |
| Mathematical integrity | C2 corrected two defects but reverification found three unresolved global defects |
| Source fidelity | Local nonclaim boundaries were preserved; frozen oracle adjudication never ran |
| Typography and rendering | Local page checks ran; no final blind rendered-artifact comparison exists |

## Run Manifest

| Field | Value |
| --- | --- |
| Git commit | `8976ed05eda3be36c3b54df6ae9ab24f9fc58bf3` |
| Contract | `tests/fixtures/scholarly_harness/h7r3/h7_contract.json` |
| Contract hash | `e3bc376a9f911e4cb9153c7150f118842bf1e482a41e143dd31bb94f6566bd90` |
| Model | `gpt-5.6-sol`, reasoning `xhigh` |
| Codex CLI | `0.144.5` |
| Python / OS | `3.11.15`; Linux WSL2 x86_64 |
| Supervisor | `/tmp/h7r3_live_supervisor.py` in tmux `dynaremcp_h7r3` |
| Run directory | `/tmp/scholarly_harness_h7r3_live_2026_07_21` |
| CPU/GPU | N/A: model-provider authoring comparison, no local numerical/GPU claim |
| Data version | Frozen f101/f102 fixture hashes in the v3 contract |
| Random seeds | N/A: provider did not expose a seed contract |
| Plan | `docs/plans/ai_junior_pi_h7r3_live_comparison_execution_2026_07_21.md` |
| Final supervisor state | `supervisor_final.json`, `continuation_veto_call_budget_infeasible` |

## Protected-Surface Audit

- M7 TeX hash remained
  `16039fda2d5a12eef2346005987445e43e594cdd6317e4ffe230753efb077a15`.
- M7 PDF hash remained
  `da28e89fa6f27cf067f414aef8cf92de78dbb9b4df70f74f17a0015bc5e864ea`.
- The installed readability-skill hash remained
  `6481200425831c6f719d7d2c45bd9c0c7559a9b40d6298135e5326d52d3814c0`.
- Git `HEAD` remained unchanged. No commit or push was performed.

## Post-Run Red Team

The strongest alternative explanation is that H7R3 mainly measured protocol
burden: very large prompts, exact model-echo binding, and a fixed timeout may
have caused the failure before writing quality could be compared. A completed
two-fixture blinded run after those engineering defects are repaired would
overturn the present `incomplete_nonrankable` verdict. The weakest evidence is
the absence of all blind-reader and oracle outcomes; local model self-reviews
cannot substitute for them.

