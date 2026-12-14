# CS65 Missing Review Result Persistent Error

Date: 2026-06-27

## Error

During CS65 closeout, the inherited execution summary said that Claude had reviewed the first-sprint
supplement and returned `ACCEPT_WITH_LIMITS`. The repository contained the review prompt, the TeX
supplement, the rebuilt proposal PDF, and rendered text evidence, but no saved Claude review result
artifact.

This means the controller state said "review complete" while the evidence state did not contain the review.

## Why This Matters

This is not a cosmetic bookkeeping problem. It is the same class of AI Junior PI failure as a premature
phase close:

- a worker remembers or summarizes a gate as satisfied;
- the durable artifact needed to prove the gate is missing;
- a later worker may then rely on the summary and proceed as if the gate really passed;
- the senior PI sees fluent continuity but not an auditable state transition.

For a research controller, a missing review result after a claimed review is a hard integrity failure. A
summary is not a substitute for the artifact whose existence changes the next action.

## Repair Applied

Codex reran the bounded read-only Claude review using the approved worker wrapper and saved the result as:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs65_first_sprint_supplement_claude_review_result_2026_06_27.md
```

Claude returned:

```text
ACCEPT_WITH_LIMITS
```

with no must-fixes and three should-fixes. Codex applied the same-artifact repairs to the CS65 supplement
and rebuilt the proposal PDF/text.

## Product Translation

AI Junior PI needs an evidence-integrity guard:

```text
claimed_gate_pass
-> required_artifact_lookup
-> artifact_missing
-> gate_not_satisfied
-> rerun_review_or_mark_missing
-> block_downstream_close_until_repaired
```

The guard should treat "review passed" as false until the review result exists and resolves to the target
artifact, the target version, and the required verdict.

## Proposal Discussion Requirement

The public proposal should discuss this failure in human language, not as a filename inventory:

```text
An agent can say that a review happened, and even remember the verdict, while the repository contains no
review record. A human supervisor then inherits confidence without evidence. The product must prevent that:
a gate is not passed because a summary says so; it is passed only when the required review artifact exists,
points to the artifact under review, and contains the verdict that authorizes the next action.
```

This is a mandatory regression fixture for the first-sprint benchmark.

## Non-Claims

This repair does not claim final proposal readiness, product capability, benchmark victory, implementation
readiness, funding readiness, BGS correctness, runtime/model-file authorization, or unsupervised autonomy.
