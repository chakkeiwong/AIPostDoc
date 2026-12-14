# Red/Blue Function Set Decision

Date: 2026-06-12

Status:

```text
PASS_FUNCTION_SET_WITH_REPAIRS
```

## Question

Are the eight proposal functions the right Workbench design, or are they a random plausible list
from one prompt?

Current eight-function hypothesis:

```text
Decision Contract
Artifact Diagnosis
Same-Artifact Repair
Restart Memory
Fixable Blocker Routine
Claim Boundary Guard
Meeting Packet
Evaluation / Proof Fixture Support
```

## Evidence Considered

| evidence | result |
| --- | --- |
| blinded Claude independent design | converged on contract, boundary/claim gate, durable handoff, drift/repair, human decision, evidence/fixtures |
| external source comparison | supports state, guardrails, handoffs, interrupts, human checkpoints, tracing, evaluation, and agent-interface layers |
| Claude red/blue comparison | `PASS_FUNCTION_SET_WITH_REPAIRS`; current set is directionally right but overlapping and task-flavored |
| local red-team read | current eight are good reader-facing capabilities, not clean core architecture |

## Red-Team Attack

### Attack 1: The List Is Too Prompt-Flavored

The eight names sound like useful operations an agent might perform, but not all are stable product
primitives. `Same-Artifact Repair` and `Fixable Blocker Routine` are behaviors inside a repair
engine. `Meeting Packet` is an output surface, not necessarily a core function.

Verdict:

```text
VALID_ATTACK
```

### Attack 2: The List Overlaps

`Artifact Diagnosis`, `Same-Artifact Repair`, and `Fixable Blocker Routine` form one loop:

```text
diagnose drift/blocker -> classify repairability -> repair locally or stop -> rerun checks
```

Keeping them as separate top-level functions makes the architecture look arbitrary.

Verdict:

```text
VALID_ATTACK
```

### Attack 3: Missing Human Decision Surface

The current `Meeting Packet` points toward the human, but it sounds like a summary document. The
product needs a clearer human-decision endpoint: the place where true boundaries become options,
consequences, and paused actions.

Verdict:

```text
VALID_ATTACK
```

### Attack 4: Missing Negative-Control Memory

The Workbench story depends on not repeating prior false-positive patterns: readable but
unpersuasive proposal, no-run witness promoted to BGS truth, reset memo treated as state, and stale
plan drift. The current list mentions fixtures but does not clearly name prior failure memory.

Verdict:

```text
VALID_ATTACK
```

### Attack 5: External Sources Do Not Give The Same Eight

Public systems do not usually say `Decision Contract` or `Meeting Packet`. They say persistence,
interrupts, handoffs, guardrails, tracing, evaluator loops, and agent-computer interfaces.

Verdict:

```text
VALID_BUT_NOT_FATAL
```

The external pattern supports the underlying hard parts, but suggests different names and grouping.

## Blue-Team Defense

The current eight are not random. They cover the same failure families discovered independently:

| failure family | current coverage | blinded/external convergence |
| --- | --- | --- |
| wrong objective / wrong output kind | Decision Contract | Objective-Output Contract / contract register |
| overclaim or unauthorized action | Claim Boundary Guard | Boundary register, claim-evidence ledger, guardrails |
| session loss / wrong restart | Restart Memory | Durable state and handoff, persistence, resume |
| artifact polished but still blocked | Artifact Diagnosis | drift/blocker analyzer, evaluator checks |
| local repair versus true stop | Same-Artifact Repair + Fixable Blocker Routine | safe repair loop, interrupts/checkpoints |
| human-facing decision | Meeting Packet | Human Decision Inbox, handoffs, human approval |
| rejectable proof and regression | Evaluation / Proof Fixture Support | evaluator-optimizer loops, tests, tracing, negative controls |

Blue-team verdict:

```text
The current set has real design signal, but it should not be presented as the final architecture
without repair.
```

## Final Recommended Function Architecture

Use six core Workbench primitives:

### 1. Contract Register

Absorbs:

```text
Decision Contract
```

Job:

```text
Record objective, reader, output class, comparator/baseline, pass condition, non-claims, and fake
progress warnings before work begins.
```

### 2. Decision Boundary And Claim Gate

Absorbs:

```text
Claim Boundary Guard
Boundary and Authority Register
Claim-Evidence-Inference Ledger
```

Job:

```text
Classify what may be done, what may be claimed, what evidence supports it, and what still requires
human/runtime/scientific authorization.
```

### 3. Durable State And Handoff Ledger

Absorbs:

```text
Restart Memory
```

Job:

```text
Preserve current state, allowed restart, forbidden restart, unresolved blockers, evidence limits,
branch status, and next admissible action across sessions.
```

### 4. Drift / Blocker Analyzer And Safe Repair Loop

Absorbs:

```text
Artifact Diagnosis
Same-Artifact Repair
Fixable Blocker Routine
```

Job:

```text
Compare current artifact/plan against the contract and boundary gate, classify blocker severity,
repair locally when safe, rerun focused checks, and stop when the issue crosses a real boundary.
```

### 5. Human Decision Inbox

Replaces as core:

```text
Meeting Packet
```

Job:

```text
Turn true human boundaries into a decision card with options, consequences, recommendation, paused
actions, and forbidden continuations.
```

Meeting packets become an output surface of this primitive, not the primitive itself.

### 6. Evaluation And Negative-Control Fixture Support

Refines:

```text
Evaluation / Proof Fixture Support
```

Job:

```text
Turn product claims into rejectable fixtures with input artifact, expected output, negative control,
pass/fail criterion, trace/evidence record, and non-claims. Preserve prior false-positive patterns
as regression controls.
```

## Deferred Capability

```text
Multi-Agent Dissent Capture
```

Decision:

```text
DEFER
```

Reason:

```text
Important for mature Workbench review, but not required for the first proposal/MVP function set
unless the product claims multi-agent disagreement handling.
```

## Keep / Merge / Add / Remove Decision Table

| current function | decision | final location | reason |
| --- | --- | --- | --- |
| Decision Contract | KEEP + RENAME | Contract Register | necessary; independently converged |
| Artifact Diagnosis | MERGE | Drift / Blocker Analyzer and Safe Repair Loop | overlaps with repair/blocker loop |
| Same-Artifact Repair | MERGE | Drift / Blocker Analyzer and Safe Repair Loop | tactic inside repair engine |
| Restart Memory | KEEP + RENAME | Durable State and Handoff Ledger | broaden beyond reset memo/restart note |
| Fixable Blocker Routine | MERGE | Drift / Blocker Analyzer and Safe Repair Loop | local-drift repair behavior |
| Claim Boundary Guard | KEEP + RENAME/SPLIT | Decision Boundary and Claim Gate | must include authority and evidence scope |
| Meeting Packet | RENAME / DEMOTE | Human Decision Inbox output surface | packet is surface; decision inbox is primitive |
| Evaluation / Proof Fixture Support | KEEP + RENAME | Evaluation and Negative-Control Fixture Support | add negative controls and trace/evidence |
| Human Decision Inbox | ADD | core primitive | missing human-boundary endpoint |
| Boundary and Authority Register | ADD into gate | Decision Boundary and Claim Gate | claim guard alone too narrow |
| Negative-Control / Prior-Failure Memory | ADD into fixtures | Evaluation and Negative-Control Fixture Support | needed to avoid repeated false positives |
| Multi-Agent Dissent Capture | DEFER | later review layer | useful but not minimal v1 |

## Proposal Patch Instructions

The current proposal should not delete the eight human-readable functions immediately. They are
good explanatory material. But the next proposal repair should introduce a clearer architecture:

```text
The Workbench has six core primitives:
Contract Register;
Decision Boundary and Claim Gate;
Durable State and Handoff Ledger;
Drift / Blocker Analyzer and Safe Repair Loop;
Human Decision Inbox;
Evaluation and Negative-Control Fixture Support.
```

Then it can say:

```text
The earlier eight functions are the reader-facing capabilities that fall out of these primitives.
```

Specific prose changes:

```text
Decision Contract -> Contract Register
Restart Memory -> Durable State and Handoff Ledger
Claim Boundary Guard -> Decision Boundary and Claim Gate
Meeting Packet -> Human Decision Inbox / Meeting Packet output
Evaluation / Proof Fixture Support -> Evaluation and Negative-Control Fixture Support
Artifact Diagnosis + Same-Artifact Repair + Fixable Blocker Routine -> Drift / Blocker Analyzer and Safe Repair Loop
```

## Final Verdict

```text
PASS_FUNCTION_SET_WITH_REPAIRS
```

The function set is not random prompt residue. It has independent convergence and external-source
support. But it should be repaired before being presented as the correct design: fewer core
primitives, clearer names, explicit human-decision endpoint, explicit negative controls, and
meeting packet demoted from primitive to output surface.

## Non-Claims

```text
NO_PROPOSAL_ACCEPTANCE_CLAIM
NO_FUNDING_READY_CLAIM
NO_PANEL_READY_CLAIM
NO_PRODUCT_CAPABILITY_CLAIM
NO_IMPLEMENTATION_READINESS_CLAIM
NO_PRODUCTION_READINESS_CLAIM
NO_THESIS_PROGRESS_CLAIM
NO_BGS_CORRECTNESS_CLAIM
NO_MOD_OR_YAML_AUTHORIZATION
NO_RUNTIME_OR_MODEL_FILE_AUTHORIZATION
NO_UNSUPERVISED_AI_POSTDOC_AUTONOMY_CLAIM
```

