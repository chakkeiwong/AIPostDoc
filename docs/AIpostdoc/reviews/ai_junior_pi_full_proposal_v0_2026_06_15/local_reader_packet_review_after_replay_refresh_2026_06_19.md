# Local Reader-Packet Review After Replay Refresh

Date: 2026-06-19

Plan:

```text
docs/plans/ai_junior_pi_local_reader_packet_review_after_replay_refresh_2026-06-19.md
```

Verdict:

```text
PASS_LOCAL_READER_PACKET_REVIEW_WITH_LIMITS
```

## Reviewed Artifacts

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.pdf
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.txt
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/ai_junior_pi_proposal_submission_packet_index_2026_06_18.md
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/comparator_replay_assembler_package_2026_06_19/
```

## Reader Finding

The refreshed packet passes the local reader-navigation test. It no longer reads as a raw artifact
registry. It gives a busy skeptical reviewer a fast reading path, maps common doubts to seven
evidence drawers, and puts the replay evidence under the questions where a reviewer would naturally
look:

- "Is this just a prompt, skill file, or text-file archive?"
- "How will success or failure be measured?"

The packet now says, in plain terms, that the replay package uses recorded PR-01/BP-01 baselines,
current AI Junior PI stub traces, and explicit missing-baseline rows for HBP-01/HBP-02. It also
states that the local `replay-comparator` command regenerates the package shape without external
agent calls, model runs, `.mod` files, YAML files, or runtime logs.

The PDF itself now carries the same story in the proof ladder: the replay surface is not a victory
line but a missing evidence line. HBP-01 and HBP-02 baseline rows are marked as not recorded yet.

This should reduce a reviewer objection. A skeptical reader can still reject the project for
missing held-out benchmark results, but they should not have to guess whether those results already
exist or whether the proposal is hiding them.

## Human-Readability Judgment

The packet is useful because it serves the reader's impatience. It tells the reader where to go for
the objection they already have. It also preserves emotional honesty: the strongest proof is the
protected transition ladder, while the missing proofs are named as the build program.

The remaining weakness is not mainly prose. It is evidence. A reviewer can now understand the
current proof, but the next skeptical question is fair:

```text
What happens when the same HBP-01/HBP-02 cases are given to direct-agent, strong-prompt, and
skill/checklist baselines under the same model budget?
```

That question cannot be answered locally without fresh external model calls.

## Pass/Limit Table

| reader question | verdict | reason |
| --- | --- | --- |
| Can the reviewer find the replay evidence? | PASS | Packet Drawer 1 and Drawer 6 point to the replay and assembler packages; PDF proof ladder names `replay-comparator`. |
| Can the reviewer understand what is proven? | PASS | The language frames the package as replay/provenance evidence and protected-transition mechanism evidence. |
| Can the reviewer understand what is missing? | PASS | HBP-01/HBP-02 baselines are explicitly marked not recorded yet; benchmark execution and product capability are non-claims. |
| Does the packet avoid feeling like a file ledger? | PASS_WITH_LIMITS | The packet uses reader questions and fast reading path, though file names remain necessary as evidence pointers. |
| Does this prove AI Junior PI beats baselines? | BLOCKED_BY_DESIGN | It explicitly does not; fresh same-model baselines are needed. |

## Non-Claims

No fresh external-agent execution, fresh HBP baseline run, real-agent benchmark, held-out benchmark
result, benchmark completion, product capability, implementation readiness, funding readiness,
proposal acceptance, AI Junior PI win over baselines, branch truth, singleton corrected model,
completed derivation, BGS correctness, thesis progress, runtime/model-file authorization,
`.mod`/YAML authorization, or unsupervised-autonomy claim is made.

## Recommended Next Decision

The next fair decision is a selector:

```text
AUTHORIZE_FRESH_HBP_BASELINES_OR_DEFER_TO_CONTROLLER_BUILD_PATH
```

If the priority is comparator credibility, authorize fresh same-model HBP-01/HBP-02 baselines under
the CS19 protocol. If external calls should remain deferred, move locally to a controller build-path
subplan that turns the repo-local proof-slice spike into the first broader controller lifecycle.
