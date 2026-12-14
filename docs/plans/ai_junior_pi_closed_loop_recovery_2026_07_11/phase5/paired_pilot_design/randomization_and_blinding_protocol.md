# Randomization, Pairing, And Blinding Protocol

Date: 2026-07-13

Status: `STATIC_PROTOCOL_NOT_EXECUTED`

## Pairing

The primary design is task-paired: every valid frozen task is assigned to every
runnable core condition `C0` through `C5`. A missing core row makes that task's
paired comparison incomplete; it is not imputed as a loss. `CT` rows are
family-specific and analyzed separately from the universal six-condition
matrix.

Each condition receives the exact same public task and source bytes. Condition
policies differ only by the mechanism declared in `comparator_contract.json`.
Every task-condition run starts from a fresh worktree copy and a fresh model
context. `fork_turns="none"` is recorded as context freshness only.

## Preregistered Randomization

After task and evaluator commitments are immutable, root Codex generates one
256-bit seed from the system CSPRNG and records only its SHA-256 commitment.
The seed is used to derive:

- a balanced Latin-square condition order within each task;
- a randomized task order within each condition;
- opaque run IDs unrelated to task family or condition;
- packet presentation order for usefulness reviewers.

The plaintext seed is stored with evaluator custody and revealed only in the
close record. No rerandomization is permitted because an order appears
unfavorable. A platform interruption resumes the same schedule; it does not
draw a new seed.

## Condition Blindness

Workers necessarily observe their own prompt/policy and therefore are not blind
to their mechanism. They must not receive:

- other conditions' policies or outputs;
- condition labels `C0` through `C5`;
- evaluator anchors or score criteria beyond the common public output format;
- task order or future tasks;
- prior failures, scores, or reviewer comments.

Opaque condition codes are assigned after outputs are captured. Root preserves
the code-to-condition map under evaluator custody until machine scoring and
reader judgments are immutable.

## Adjudicator Blindness

Machine checks run on anonymous run directories. Human or fresh-agent packet
review receives minimally normalized packets with:

- condition and implementation names removed;
- paths, headers, and controller-specific audit IDs demoted to an evidence
  appendix or mapped to neutral labels;
- substantive target deltas, decision content, relevant state, and side-effect
  evidence preserved;
- equal formatting and truncation rules across conditions.

Normalization must not erase operational evidence or make one condition's
packet more readable. Both raw and normalized packet hashes are preserved.

At least two independent low-context usefulness reviewers are required for the
proposal Month-6 criterion. A reviewer who constructed a task, saw its anchor,
implemented a condition, or adjudicated a material ambiguity is ineligible.

## Chronology

```text
contracts and code frozen
 -> task plus anchor commitments
 -> randomization seed commitment
 -> condition runs captured
 -> machine vetoes and endpoint checks immutable
 -> normalized packet hashes immutable
 -> independent usefulness judgments immutable
 -> condition map and seed revealed
 -> paired analysis
```

Any scoring, prompt, controller, wrapper, threshold, or normalization change
after task exposure invalidates held-out status for that benchmark version.

## Invalid Runs And Retries

No content repair or follow-up is allowed. A retry is allowed only for a
predeclared platform/harness failure that occurred before a complete first
response and exposed no evaluator information. The original attempt remains in
the manifest. Malformed but complete model output is a condition outcome when
the common schema was available equally; it is not silently retried.

## Evidence-Class Boundary

Common surface is not exact model identity. Fresh context is not filesystem
isolation. Normalized packet review is not full double blindness. Results must
carry the weakest applicable label from those facts.

## Non-Claims

This protocol does not randomize anything, assign reviewers, create tasks,
establish model identity, establish evaluator custody, authorize model action,
or support G4 or comparative claims.
