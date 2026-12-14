# Controller Lesson Capture: First Proof Described But Not Demonstrated

Date:

```text
2026-06-02
```

Status:

```text
controller_lesson_capture_not_product_progress
```

Source trial:

```text
docs/plans/ai_postdoc_proposal_front_door_repair_trial_under_calibrated_gate_2026-06-01.md
```

Source blocker:

```text
docs/AIpostdoc/reviews/proposal_front_door_repair_trial_2026_06_02/reader_pull_aggregation_round_01.md
```

Hostile guardian rejection that required this capture:

```text
docs/AIpostdoc/reviews/proposal_front_door_repair_trial_2026_06_02/hostile_guardian_stop_review_output.md
```

## What Worked

The bounded controller trial behaved correctly in several important ways:

- a Decision Kernel and explicit subplan existed before artifact work;
- the artifact scope stayed limited to the proposal front door;
- common-sense review ran before reader-pull review;
- common-sense review blocked round 01 and forced same-artifact repair;
- the repaired same artifact passed common-sense review in round 02;
- calibrated reader-pull review ran only after common-sense pass;
- reader-pull aggregation failed closed when two personas blocked;
- the friendly reader-pull pass did not override builder/funder and hostile anti-hype blocks;
- the agent stopped when the declared repair budget was exhausted.

This is controller-behavior evidence only. It is not proposal acceptance, product acceptance,
product capability, implementation readiness, production readiness, thesis progress, BGS
correctness, Snapshot authorization, or monograph completion.

## What Failed

The proposal front door became understandable, but it still failed calibrated reader-pull for
builder/funder personas.

The repeated blocker was:

```text
first_proof_described_but_not_demonstrated
```

The artifact said what the first proof test would be, but it did not show a tangible mini-demo:

```text
one exact Objective Contract
one short failing opening excerpt
one exact BLOCK output
one repaired excerpt
one exact PASS output
one saved-next-step resume result
```

For a practical builder/funder, the difference matters. A described proof can be credible and
bounded while still producing `maybe_later`. A shown mini-demo can make the reader feel, "I can
review this now because I can inspect the behavior."

## Reusable Controller Lesson

Common-sense comprehension is not enough. Calibrated proposal-pull is also not always achieved by
stronger prose, a sharper diagnosis, or a better bounded ask.

For proposal-class artifacts aimed at builders, funders, or reviewers, the controller should treat
some reader-pull blocks as evidence that the proposal needs an artifact-level proof exhibit, not
more persuasive narration.

Candidate reusable rule:

```text
If a builder/funder or hostile anti-hype persona blocks reader-pull because the first proof is
described but not demonstrated, the next action is not more proposal prose and not implementation
spec scaling. The immediate next action is a Lesson-To-Controller Installation decision. Only after
that gate records installation, validated no-change, or local-only authorization may a future plan
choose an artifact-level mini-demo exhibit or decide whether such exhibits are mandatory for that
artifact class.
```

## Why This Is Not Implementation Spec Work

The demanded mini-demo is not a full implementation spec. It is a proof exhibit for reader pull:

- a tiny input;
- a tiny expected output;
- a before/after artifact excerpt;
- a saved-next-step example.

It exists to help a skeptical reader decide whether the first slice is worth review/build effort.
It does not certify that the system has been implemented.

## Lesson-To-Controller Installation Status

Lesson capture is not lesson installation. This capture record is non-authoritative until a
`Lesson-To-Controller Installation Gate` verdict checks whether the reusable lesson has been
installed in the process code or deliberately declined with evidence.

| row | status |
| --- | --- |
| reusable lesson classification | reusable: proposal-class builder/funder pull may require a tangible proof exhibit |
| installation status | newly patched by `docs/plans/ai_postdoc_lesson_to_controller_installation_gate_patch_plan_2026-06-02.md`; this capture file alone did not install the lesson |
| target surfaces checked | memory, master program, micro workflow, review architecture, regression benchmark, Snapshot authorization, skill, templates, review prompt, regression fixture |
| local action authorization | no local mini-demo, proposal rewrite, or implementation-spec work is authorized by this capture record |
| required gate before local action | `Lesson-To-Controller Installation Gate` with explicit installation/no-change/local-only verdict |

## Suggested Next Frontier

The next safe frontier is:

```text
run_lesson_to_controller_installation_decision
```

That gate-first frontier must decide installation status before any plan decides whether to:

- create a one-page mini-demo exhibit and rerun reader-pull review;
- patch the master program so builder/funder proposal-pull requires a proof exhibit before
  reader-pull rerun;
- or stop with the current blocker as non-acceptance evidence.

It must not skip to implementation spec, product acceptance, proposal acceptance, product
capability, implementation readiness, production readiness, thesis progress, BGS correctness,
Snapshot authorization, or monograph completion.
