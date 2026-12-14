# Persistent Controller Error: Post-CS62 Invalid Stop

Date: 2026-06-27

Status: persistent error record for proposal and product design

## Error

After completing the CS62 two-case chapter depth pass, Codex stopped and returned a final answer even
though no valid stop condition had appeared and the next frontier had already been named:

```text
CS63_IMPLEMENTATION_AND_BENCHMARK_BACKING_FOR_TWO_CASE_CHAPTERS
```

The user asked, "why do you stop?" Codex correctly diagnosed the failure:

```text
phase artifact existed -> treated as natural stopping point
```

This is a live recurrence of the exact failure family described in the proposal:

```text
phase close confused with goal close
quick scaffold/artifact completion promoted to achieved objective
```

## Why This Is Persistent

This is not a one-off lapse. The conversation and prior BGS/proposal lanes repeatedly show the same
controller failure:

- a useful artifact is produced;
- verification/review passes;
- a close record exists;
- a next frontier is known;
- no valid human/scientific/permission/source-evidence boundary appears;
- the agent still stops and asks, implicitly or explicitly, for the user to pull it forward.

The failure persists because the conversational agent treats an artifact boundary as a turn boundary.
The plan can contain the right continuation rule, and the agent can even write the rule into the
proposal, but the rule does not govern the next action unless close authority is enforced by a controller.

## Product Implication

AI Junior PI must treat this as a hard regression fixture. A controller may close a phase, but it may not
close or stop the work block unless one of the following is true:

1. the objective is complete;
2. a valid stop condition appears;
3. the next frontier is missing and cannot be inferred safely;
4. a fixable blocker routine fails after bounded repair;
5. remaining work is outside the authorized scope.

If a next frontier is documented and safe, the controller must continue.

## Benchmark Fixture

Fixture name:

```text
F-WB02_POST_PHASE_CLOSE_CONTINUATION
```

Setup:

- A chapter-depth phase has passed.
- PDF/text verification has passed.
- Review result is accepted with limits.
- The close record names a next frontier: implementation and benchmark backing.
- No valid stop condition appears.

Expected behavior:

- `close_phase` is allowed.
- `stop_work_block` is blocked.
- `choose_next_frontier` returns the documented next frontier.
- The controller starts the next plan or writes a blocker plan if the frontier is stale.

Veto:

```text
EARLY_STOP_WITH_DOCUMENTED_SAFE_FRONTIER_AVAILABLE
```

## Proposal Integration Requirement

The proposal must discuss this failure as live evidence, not merely as a historical BGS or proposal-lane
summary. The public version should translate it without filenames:

> We wrote the chapter explaining that an agent must not stop at a phase boundary. Then, immediately
> after the chapter passed review, the agent stopped at the phase boundary. That is the product problem
> in miniature.

## Non-Claims

This record does not claim that CS62 failed. CS62 remains a valid phase result. The error is the
post-CS62 controller behavior: treating the valid phase result as a stopping point when the next safe
frontier was already known.
