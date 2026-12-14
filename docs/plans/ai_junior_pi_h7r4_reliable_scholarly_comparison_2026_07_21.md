# H7R4 Reliable Scholarly-Authoring Comparison Plan

Date: 2026-07-21

Status: `LIVE_RUN_INVALID_CONCURRENT_RECOVERY_CANARY_GATE_VETO`

## Objective

Run a new comparison that can reach the reader and oracle endpoints that H7R3
never reached. H7R4 asks whether the complete bounded durable-state workflow
(C1/C2) produces more viable scholarly artifacts than the simpler recoverable
fresh direct-prompt workflow (B1) on the same two synthetic fixtures. B0 remains
a diagnostic persistent-conversation arm and is terminally vetoed after its
first post-call failure.

H7R4 is not an H7R3 recovery. It uses a new contract, fixture namespace, run
directory, and attempt ledger. H7R3 remains immutable incomplete evidence.

## Research Intent Ledger

Main question: does the bounded durable reader-state package improve complete
artifact readability and integrity relative to fresh direct prompting, while
preserving mathematics, source/claim boundaries, coverage, and rendered-page
quality?

Candidate mechanisms:

- B0: continuing direct-Codex conversation, diagnostic only because remote
  state cannot be rolled back;
- B1: fresh direct-Codex calls with the common artifact, reader standard, and
  task instruction, but no generated prior-output state;
- C1: B1 plus bounded generated reader state and ordered local regression;
- C2: C1 plus one scheduled global review and at most one repair/reverification
  branch.

Expected failure modes: response-binding transcription, unbounded accumulated
state, repeated render/tool loops, scratch-path leakage, timeouts, retry-budget
exhaustion, source or mathematical drift, incomplete reader answers, missed
oracle findings, and persistent-conversation state loss.

Promotion criterion: the unchanged blind-reader and frozen-oracle artifact
criterion on both fixtures. A durable condition must remain viable on both
fixtures and show a descriptive artifact-level benefit not matched by B1 before
retention is nominated.

Promotion veto: unresolved frozen oracle finding; incomplete reader questions;
missing motivation or necessity chain; mathematical, source, coverage,
preservation, or claim-boundary failure; or invalid attempt evidence.

Continuation veto: contract/implementation drift; packet above the frozen size
cap; failed live canary; persistent B0 post-call failure for that arm; a fresh
action exhausting its one permitted retry; infeasible remaining total call
budget; corrupted attempt evidence; or invalid controller state.

Repair trigger: one failed fresh invocation or validation may use that action's
single retry after exact pre-state restoration. C2 may use its one predeclared
global repair/reverification branch.

Explanatory diagnostics: packet bytes, tool-trace input tokens, output tokens,
wall time, render count, compilation, page count, and descriptive arm
differences. None is a readability promotion criterion.

Must not be concluded: causal isolation of durable state, statistical
superiority, universal writing capability, scientific correctness, publication
readiness, context-rot elimination, M7 improvement, or skill-integration
readiness.

## Evidence Contract

Exact comparator: B1 versus C1/C2 on unchanged f101/f102 TeX, PDF, reader
questions, claim boundaries, condition order, and planted oracle findings, using
`gpt-5.6-sol`, `xhigh`, and Codex CLI `0.144.5`. B0 is descriptive only after a
terminal veto.

Primary criterion: frozen blind-reader comprehension plus frozen-oracle hard
finding adjudication for both fixtures.

Hard validity screens:

- controller-owned binding links the unique invocation, packet, raw response,
  and accepted response without asking the model to transcribe a hash;
- durable state is deterministically compacted and packets cannot exceed the
  frozen byte ceiling;
- rendered evidence uses controller-prepared page images and one fixed worker
  scratch path;
- every fresh action has at most one retry and exact restoration is required;
- every attempt directory is immutable and retained;
- B0 is never retried after a post-call failure;
- the total attempt ceiling is feasible before each call.

Result artifact:

`docs/AIpostdoc/results/ai_junior_pi_h7r4_live_comparison_result_2026_07_21.md`

Run directory:

`/tmp/scholarly_harness_h7r4_live_2026_07_21`

## H7R3 Evidence Diagnosis

H7R3 attempted 35 calls and accepted 23 before its declared budget veto. Its 11
counted fresh failures comprised five model-transcribed packet-hash mismatches,
four 1,200-second timeouts, one page-map failure, and one stale PDF hash. A B0
validation failure was correctly terminal.

The packet JSON files were only 15--84 KB. The much larger reported input-token
totals (up to millions in the continuing B0 thread and roughly one million in
several fresh calls) therefore reflect accumulated tool traces, repeated
render/build/self-review loops, and for B0 conversation history, not packet
bytes alone. H7R3 also called B1 `size-matched` even though B1 packets were about
15--18 KB while late C2 packets reached 84 KB. That label was unsupported.

H7R4 therefore changes the valid estimand. It compares two complete practical
workflows under a common endpoint; it does not claim a size-controlled causal
effect of durable state alone.

## Engineering Design

### Controller-Owned Binding

For v4 calls, the worker schema omits `action_id` and `packet_hash`. The
controller binds the raw response to the unique running action, attempt
directory, immutable packet path/hash, and subprocess result, then writes a
separate controller-bound output used by existing semantic validation. Raw and
bound outputs are both retained.

### Bounded State And Packet Surface

Durable state uses a deterministic stage-specific projection of prior accepted
outputs rather than full historical JSON. It retains verdicts, exact findings,
reader/parent obligations, changed units, ledger verdicts, and the next open
question, subject to frozen per-field and total byte limits. Protocol fields,
verbose repeated prose, and tool traces never enter the next packet.

The v4 contract freezes:

- maximum durable-state JSON bytes: `24,576`;
- maximum complete packet JSON bytes: `49,152`;
- maximum compact findings retained per prior action: `12`;
- maximum compact text field: `1,200` characters.

Crossing either byte cap fires a pre-call continuation veto. Truncation is
explicitly marked in state; a truncated exact finding is a validity veto rather
than permission to discard it silently.

### Render And Scratch Policy

Before each action the controller renders the required current pages at 120 DPI
into `rendered/h7_current/` and binds their hashes into the packet. Read-only
workers inspect those images without creating scratch files. Edit workers may
overwrite only that fixed render directory after their final compile. The
prompt prohibits `.readback*` or additional render directories and asks for one
bounded edit/build/render/readback cycle rather than recursive self-repair.

### Timeout And Retry Policy

The per-call timeout is `1,500` seconds. This exceeds the longest accepted H7R3
call (1,186.7 seconds) but remains bounded. Timeout is a failed attempt, not a
quality verdict. Each fresh action may be retried once after exact restoration;
a second failure stops the whole comparison. B0 remains non-retryable.

The frozen ceiling is `82` attempts:

```text
62 mandatory actions
+ 4 conditional C2 actions
+ 16 globally reserved fresh retries
= 82 maximum attempts
```

The 16-retry reserve is intentionally above the six non-binding H7R3 fresh
failures observed in the first 35 calls. It is not a prediction that all retries
will be consumed. A per-action cap prevents one bad frontier from consuming the
global reserve indefinitely.

### Live Canary

The first scheduled action is the canary and counts as comparison evidence. It
must complete with controller-owned binding, a packet within the frozen cap, no
unauthorized path, retained raw/bound output, and wall time below the 1,500
second limit. Failure is handled by the frozen retry rule; a second failure
stops the run. No separate tuned canary task is introduced.

## Default And Assumption Audit

| Choice | Provenance | Justification | Failure mode | Early diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| Same two fixtures | H7R3 frozen evidence | preserves cross-genre endpoint | too small for ranking/generalization | descriptive-only inference | reviewed bounded baseline |
| B1 primary comparator | H7R3 design | recoverable simplest practical workflow | not token-size matched | remove causal/size-matched claim | reviewed package comparator |
| `gpt-5.6-sol`, `xhigh` | H7R3 | avoids model/effort drift | latency remains high | first-action canary | reviewed default |
| 49,152-byte packet cap | H7R3 15--84 KB distribution | bounds context while retaining source and compact state | may veto a necessary later packet | dry-run synthetic maximal state plus live packet manifest | hypothesis under test |
| 24,576-byte state cap | H7R3 late C2 state near 59 KB | forces relevant intellectual state rather than transcript accumulation | omitted decisive finding | explicit truncation veto and compact-state tests | hypothesis under test |
| 120 DPI fixed render | H7R3 workers used repeated 150 DPI renders | lower image/tool burden while retaining legibility on synthetic pages | equations become unreadable | deterministic image dimensions and first-call rendered inspection | hypothesis under test |
| 1,500-second timeout | H7R3 accepted maximum 1,186.7 seconds | separates slow valid calls from runaway loops | still expensive or still too short | canary and per-call manifest | reviewed experimental default |
| One retry per fresh action | H7R3 repeated failures on same frontiers | permits transient recovery without unbounded burn | second transient failure stops valid comparison | exact attempt-count test | reviewed stop rule |
| 82 total attempts | 66 scheduled plus 16 observed-risk reserve | feasible fixed maximum under new controls | remaining failure rate still too high | feasibility check before every call | reviewed ceiling |

## Pre-Mortem

The run could pass while misleading us if the compact state omits a decisive
qualification, if reader fields are populated without genuine rendered
inspection, or if two fixtures happen to favor one workflow. Exact state
truncation vetoes, rendered hashes, independent readers/oracles, PI inspection,
and descriptive-only language limit those risks.

The run could fail for invocation reasons rather than writing quality through
provider latency, Codex tool loops, a too-low packet cap, or image legibility.
The canary, raw event streams, packet manifests, and explicit failure classes
separate those explanations. A cap or infrastructure failure invalidates the
comparison; it is not evidence against durable state.

The run could appear fair while comparing unequal information packages. H7R4
therefore does not claim equal token/context size. It compares the complete
bounded workflows and records packet/token differences as explanatory costs.

## Skeptical Plan Audit

- Wrong baseline: B1 remains the strongest recoverable simple workflow. H7R3
  is historical invalid evidence, not a comparator.
- Proxy promotion: build, packet size, calls, time, and schema validity are
  engineering screens only. Blind-reader/oracle evidence remains primary.
- Missing stop conditions: packet/state caps, canary, B0 veto, per-action retry,
  total budget, corruption, and implementation drift are explicit.
- Hidden assumptions: B1 is not size-matched; 120 DPI, compact-state limits,
  timeout, and retry reserve are hypotheses with early checks.
- Stale context: the H7R3 final supervisor record and result, not the older live
  mission-state wording, define the baseline.
- Environment mismatch: contract binds CLI/model/effort and disables web/MCP;
  workers use CPU-hidden execution and isolated fixture workspaces.
- Artifacts answer the question: raw/bound responses, packets, rendered hashes,
  attempts, blind artifacts, oracle decisions, score, and consolidated result
  preserve validity and endpoint evidence.
- Scientific boundary: fixtures remain synthetic; M7, the installed readability
  skill, scientific conclusions, publication, commit, and push are out of scope.

Audit verdict: `PASS_AFTER_REFRAMING_AS_COMPLETE_WORKFLOW_COMPARISON`.

## Deterministic Preflight Result

The implementation and contract passed the predeclared deterministic boundary:

- contract schema: `dynaremcp.scholarly_harness.h7_contract.v4`;
- contract SHA-256:
  `e752f60f02b741d1a73cb4bdd322de7cd014bef01133fc20f32f370bc406908b`;
- full scholarly-harness suite: `65 passed`;
- both mission validators: accepted;
- maximum live attempts: `82`;
- zero-call dry run: `64` actions completed, `2` conditional actions
  skipped, `0` model calls, no pending/blocked actions;
- the dry-run process was restarted after action 43 and completed from durable
  state without duplicate actions.

Preflight also found and repaired three validity defects not visible in H7R3's
final summary:

1. the H7R2/H7R3 f101 TeX and frozen PDF contained different benchmark decision
   rules; H7R4 regenerated only its new f101 PDF from the intended TeX and now
   validates TeX/PDF extracted-text and page-count alignment;
2. `pdftoppm` zero-padded filenames in 11-page documents; H7R4 renders each
   page to an explicit stable filename; and
3. a correctly terminal B0 veto would have prevented blind freezing despite B0
   being diagnostic-only; H7R4 omits only that vetoed diagnostic arm and still
   requires complete B1/C1/C2 blind-reader/oracle evidence.

H7R2 and H7R3 fixture and run evidence remain untouched. These preflight fixes
do not establish readability or authorize M7/skill changes.

## Live Stop

H7R4 launched two calls and then stopped as an invalid engineering run. The
first call, `f101__C1__unit-001__diagnosis`, completed successfully, but the
outer execution session returned before the still-live controller wrote its
terminal artifacts. Recovery was therefore invoked against a process that was
still running. When the original process completed, the detached retry command
selected the next action and started it before the promised canary inspection.

This fired:

```text
continuation_veto_concurrent_recovery_canary_gate_violation
```

The already-started edit call was allowed to finish so its evidence would not be
corrupted. It then failed post-edit validation because the edit reflowed unit 1
from pages 2--3 to page 2 while its rendered readback still declared pages
2--3. No third call, recovery, score, or ranking is authorized under H7R4.

The successor deterministic repair is H7R5: an OS-level exclusive controller
lock rejects concurrent recovery/dispatch, and validation-failed call records
close with usage and exact errors. H7R5 model execution remains unauthorized.

## Execution Sequence

1. Implement v4 controller-owned binding, compact state, packet/render caps,
   fixed scratch paths, retry exhaustion, and call-feasibility logic.
2. Add focused deterministic tests for every repaired failure path.
3. Create `tests/fixtures/scholarly_harness/h7r4/` from unchanged h7r3 scholarly
   inputs, update only the v4 contract, and bind the final implementation hashes.
4. Validate both mission controls, compile both fixture PDFs, run focused and
   full scholarly-harness tests, and dry-run the entire schedule with zero model
   calls.
5. Prepare `/tmp/scholarly_harness_h7r4_live_2026_07_21` and execute serially.
6. Inspect status after every attempt. Recover only eligible fresh failures.
7. Score only if every required reader/oracle action completes. Otherwise stop
   at the exact continuation veto and preserve the incomplete result.
8. Write one result and one reset memo, then verify M7, skill, `HEAD`, attempt
   preservation, and absence of commit/push.

## Nonclaims

H7R4 cannot establish statistical superiority, causal isolation of context
state, universal authorship, scientific correctness, publication readiness,
product readiness, improvement to M7, or authority to modify the installed
readability skill.
