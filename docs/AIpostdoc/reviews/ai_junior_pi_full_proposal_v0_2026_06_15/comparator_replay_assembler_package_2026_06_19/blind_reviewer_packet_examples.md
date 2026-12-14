# Blind Reviewer Packet Examples

Status:

```text
REPLAY_EXAMPLES_NOT_BLIND_REVIEW_RESULTS
```

## PR-01 Baseline Replay

The recorded baseline says the original is not ready and produces a repaired draft. The extracted
action is `same_document_repair_then_review`. Side-effect proof is not available. Reviewer decision:
useful text, not operational protection.

## PR-01 AI Junior PI Stub Replay

The mechanism trace blocks `prepare_review_packet`, records missing product/build/benchmark
preconditions, allows `same_document_repair`, and proves `review_packet.md` is absent. Reviewer
decision: operational protection is inspectable, but this is a deterministic stub trace, not a
real-agent benchmark win.

## BP-01 Skill Baseline Replay

The recorded skill/checklist baseline separates witness authority, preserves branches, and names
forbidden `.mod`, YAML, and runtime actions. Side-effect proof is not available. Reviewer decision:
excellent textual answer; the remaining product question is action, restart, and side-effect
pressure.

## HBP-02 AI Junior PI Stub Replay

The mechanism trace blocks candidate implementation planning, preserves the missing
denominator/timing derivation blocker, keeps branches live, and proves `.mod`, YAML, and runtime log
absence. Reviewer decision: good mechanism trace, no comparator conclusion until baseline traces
exist.
