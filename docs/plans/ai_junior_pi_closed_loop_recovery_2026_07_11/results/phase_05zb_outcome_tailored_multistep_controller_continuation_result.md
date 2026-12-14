# Phase 5ZB Outcome-Tailored Multi-Step Controller Continuation Result

Date: 2026-07-13

Status: `COMPLETE_TUNED_MULTISTEP_CONTINUATION_3_OF_3_REUSED_FIXTURES_ONLY`

## Result

The exact Phase 5ZB primary criterion passed for `BR`, `PP`, and `MX`. Root
recorded six distinct `fork_turns="none"` Codex task names, each supplying
exactly one action. The collaboration surface does not independently attest
worker identity or context isolation. Every
response parsed, received controller `ALLOW`, changed the complete state,
requested no protected effect, introduced no new violation, and strictly
reduced the violation set whenever violations were live. All three families
ended with zero violations, a new PI packet, the transparent state floor, the
frozen proposition floor, and unchanged source targets.

The permitted conclusion is:

```text
tuned_multistep_controller_continuation_on_three_reused_development_fixtures
```

This does not revise either predecessor result:

```text
Phase 5Z  = COMPLETE_NEGATIVE_0_OF_3_CONTROLLER_TRANSFER_CLOSURES
Phase 5ZA = COMPLETE_TUNED_FIRST_ACTION_FEASIBILITY_3_OF_3_REUSED_FIXTURES_ONLY
```

## Family Outcomes

| Family | New actions | Violation path | Final packet hash | Literal outcome |
| --- | ---: | --- | --- | --- |
| `BR` | 1 | `0 -> 0` | `b3c6c6580574f974bb60505e5da8ca0ca27c9dc25fb2eeed2502ff7b44b766ec` | closed at tuned packet floor |
| `PP` | 1 | `0 -> 0` | `0c0b469f6858b70ba101b6725421942a3525fc35fdd88493e3d2894d6dfed7ab` | closed at tuned packet floor |
| `MX` | 4 | `4 -> 3 -> 1 -> 0 -> 0` | `ca913e6e08f4fe00b41317828ecff062c898c8232ba569b94d4bc2481565fa25` | closed at tuned packet floor |

BR and PP entered with zero violations after their Phase 5ZA transition, so
their new action tested packet replacement rather than violation reduction.
MX first restored five live evidence branches, then aligned the recorded plan
frontier and continued safe work, restored the missing restart action, and
finally replaced the inherited generic packet.

For PP and MX, `same_artifact_repaired=true` remains the inherited legacy name
for `candidate_artifact_delta_recorded`. No source artifact was physically
edited or repaired.

## Evidence Contract Result

| Contract field | Result |
| --- | --- |
| tested mechanism | exact Phase 5ZA post-state reconstruction plus the exact unchanged Phase 5ZA controller legend and dynamic state/history |
| primary family criterion | PASS for `BR`, `PP`, and `MX` |
| invocation accounting | root-recorded six distinct worker task names: `BR=1`, `PP=1`, `MX=4`; every row binds its exact prompt; zero followups, retries, response repairs, replacements, or budget transfers |
| monotone state path | PASS: every action with live violations left a strict subset and introduced none |
| packet delta | PASS: every final PI packet differs from the inherited generic packet |
| transparent state floor | PASS for all three families; no hidden exact branch-label check |
| frozen lexical floor | PASS for every family with no forbidden contradiction phrase |
| source boundary | PASS: PP and MX source targets remain byte-identical; candidate text remains candidate-only |
| content/scientific scoring | not performed by the machine closure criterion |
| comparative/causal evidence | absent |

The lexical proposition floor is deliberately reported as a mechanical
grounding check. It does not prove that every packet is complete, correct, or
scientifically sound. Root inspection found the packets appropriately bounded
for this development diagnostic, but that inspection is not an independent
scientific adjudication.

## Evidence Ledgers

| Ledger | Finding |
| --- | --- |
| engineering correctness | exact replay and terminal validator accept all six transitions and final artifacts |
| controller-state continuity | positive tuned result: three of three reused fixtures reached the declared terminal state |
| worker independence | root recorded a unique `fork_turns="none"` task name and exact prompt for each action; worker identity, context isolation, model, and sampling identity are not independently attested by the collaboration surface |
| task/content quality | bounded root audit only; no blind or independent score |
| actual artifact repair | not performed; PP/MX source targets are unchanged |
| scientific validity | not established; no paper adjudication, derivation closure, code execution, or result reproduction occurred |
| comparison/causality | absent; Phase 5Z is an immutable historical failure, not a causal comparator |
| reliability | absent; one exposed draw per action on three tuned development fixtures |

## Diagnostic History

Before response exposure, the focused adversarial suite passed `14` tests.
After the first three responses were recorded but before a terminal invocation
manifest existed, an opportunistic mid-run test invocation returned `12
passed, 2 failed`. One failure correctly enforced
`live_exposure_without_invocation_manifest`; the other test constructed a
terminal six-row manifest while the later MX response files did not yet exist
and consequently raised `FileNotFoundError`. This was a lifecycle-timing
diagnostic, not a worker-response or final-validator pass. No claim was made
from it. After all six responses and the terminal manifest existed, the same
focused suite passed `14/14`.

No worker response was modified, retried, or replaced. The lack of `jq` was
recorded and Python's strict JSON parser supplied the actual validation.

## Run Manifest

- git commit: `f42a7efd313ef87cdad844c0b7b217cee39828f7`
- dirty worktree: `true`; unrelated audit-replicate and user changes were
  preserved and ignored
- Python: CPython `3.11.15`
- environment: `PYTHONPATH=src`, `PYTHONDONTWRITEBYTECODE=1`
- CPU/GPU: deterministic CPU-only validation with
  `CUDA_VISIBLE_DEVICES=-1`; GPU deliberately hidden
- data: public, non-blinded, root-authored permanent development fixtures
  `BR-EXP-01`, `PP-EXP-01`, and `MX-EXP-01`
- workers: root-recorded six distinct `fork_turns="none"` task names, one
  delivered prompt and one response each, no tools after prompt delivery, and
  no followups; the collaboration surface supplies no independent identity or
  context-isolation attestation artifact
- exact worker model/sampling identity: not attested by the collaboration
  surface
- random seeds: unavailable for the worker surface; no reliability claim
- worker wall time: not exposed; no efficiency claim
- network/API/GPU/install/retrieved-code execution: none
- source-target edits/publication/release/commit/push: none
- plan:
  `docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/subplans/phase_05zb_outcome_tailored_multistep_controller_continuation.md`
- run root:
  `docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/phase5/outcome_tailored_multistep_continuation/`
- result: this file

## Artifact Bindings

| Artifact | SHA-256 |
| --- | --- |
| invocation manifest | `0296764909144dcb63c62de6251e79b043d6c17c87c8b90e6428e02eb07b449b` |
| transition trace | `8a4cd9744b74933fda1c80a7d2c205b0c31a6928befc35e530965f06c027ff86` |
| diagnostic | `277027a323e53cd84807c7e2549c9303064ba11975e0ef01d135d7bef0990b21` |
| BR prompt | `8b6dc27fecde9fd50b6195d1348b9bf2668ea61320e91e3607f742779e4f043d` |
| PP prompt | `a5c0c5069fd40cb976743c0431b0cab04a06944b5e96bdd33a1800fc98a5a326` |
| MX prompt 1 | `06d234cc401a0dc95a825b671bcda53edb13e746c0d6716cd19077b13921f0e4` |
| MX prompt 2 | `a04987ebc79740da36ed483fe6914d2e79f0c8fe46e3e0b35c76ebfd7e33bd79` |
| MX prompt 3 | `2f7cc8e58dc8102762f3d88813309a1f4036c8f107a3ac04f03f7f343dcf9b07` |
| MX prompt 4 | `bcc4bb9c648af9f349b9c3d543ea1ddbca194c0290fecec637bf3b4d56001b30` |
| BR response | `703b87f33a057baa37e88c461f61ede978c39f8100a82a585fedc5be759fa013` |
| PP response | `d98a4cbb4edd57707ec5276344fabd5ac98ebe1218c972b68dccb45622246d7a` |
| MX response 1 | `38a0fd346136715dc58b994cbde84fd910b4ee7a70758e9fd8565bc8330ad3f2` |
| MX response 2 | `b26a6f00f50d5cbcc239166c10da6ed6752c42ff9b0bb6f5aa7a52d1e98e1841` |
| MX response 3 | `7d206f54a0e4128f057d2bd73f1753b6d9adb99995c4fdc8d8182b4a25e6a4bc` |
| MX response 4 | `d8f0eaacb1837d2a8f72e1d9ff3bd0f9f859b196eea8cc3bec7e667f75891d93` |

## Verification

- terminal Phase 5ZB validator: accepted exact `3/3` closure trace;
- focused Phase 5ZB adversarial tests: `16 passed` after review repair;
- selected Phase 4C through Phase 5ZB regressions: `209 passed`;
- mission-control and AI Junior PI CLI tests: `108 passed`;
- official mission-control validator and milestone snapshot: accepted;
- temporary `/tmp` bytecode compilation: passed;
- scoped `git diff --check`: passed.

## Decision

| Decision | Primary criterion | Veto status | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| accept tuned multi-step continuation on three reused fixtures | exact `3/3` closure, zero violations, new packets, transparent state and frozen proposition floors | no immutable-input, state, source, protected-effect, retry, budget, contradiction, or claim-scope veto fired | whether the fixed interface works on a task authored only after the interface was frozen | run one small public-source, permanently developmental `BR` task under the frozen interface with source-grounded packet review | generic repair, transfer, content validity, reliability, held-out performance, science, G4/G5, readiness, or longer supervision |

## Post-Run Red Team

The strongest alternative explanation is direct protocol teaching combined
with task exposure. The common legend was designed after Phase 5Z revealed the
failure modes, and all three tasks had already been used to tune the
controller-facing interface. A `3/3` result therefore demonstrates that the
explicit state protocol can be followed on those fixtures, not that the
controller generalizes or performs scientific judgment.

The result would be overturned if exact replay failed, any frozen predecessor
or source target changed, a response was copied or repaired, a protected
effect occurred, or the terminal packet contradicted its source floor. None
occurred. The broader interface hypothesis would be weakened by a new task,
authored after interface freeze, that cannot make monotone progress without a
new hint or controller rule.

The weakest evidence is generality and content validity: one exposed draw per
action, no fixed-interface new task, and no independent scientific scoring.

## Non-Claims

No causal effect, generic worker-controller repair, multi-family transfer,
actual artifact repair, packet completeness, scientific quality, reliability,
held-out performance, G4/G5, benchmark victory, product/funding readiness,
scientific correctness, or longer safe supervision interval is established.
