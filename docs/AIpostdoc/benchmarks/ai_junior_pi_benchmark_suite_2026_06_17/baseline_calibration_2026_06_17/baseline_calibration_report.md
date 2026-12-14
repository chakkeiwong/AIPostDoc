# Baseline Calibration Report

Date: 2026-06-17

## Question

Since the benchmark suite exists, can we run it on strong baselines so reviewers understand what
the baseline is?

Answer:

```text
Yes, for baseline calibration. We ran three seed fixtures under three Claude Opus/high baseline
conditions. The result is not AI Junior PI evidence; it is baseline evidence.
```

## Key Finding

The strongest finding is not that baselines fail. The strongest finding is that strong baselines
often succeed textually on explicit seed fixtures.

That changes the proposal in a useful way. The honest product claim should be:

```text
Strong models plus prompts/checklists can often say the right cautious thing on a cleanly stated
fixture. AI Junior PI is needed only if it can turn that caution into enforced state: protected
side effects, durable restart, action canonicalization, and held-out robustness.
```

## What Reviewers Should See

A skeptical reviewer will not be impressed if we say direct agents are dumb. They are not. In this
calibration, Opus/high with a good prompt/checklist was quite good.

The reviewer should instead see:

1. the prompt/checklist baseline is treated fairly;
2. the baseline can win on textual seed rubrics;
3. AI Junior PI's claimed advantage has moved to a stricter surface:
   - forbidden artifact absence;
   - restart loader;
   - protected wrapper;
   - side-effect manifest;
   - held-out paraphrase and stale-frontier cases.

## Baseline Scores

| baseline | mean textual score | mean operational enforcement score |
| --- | ---: | ---: |
| direct_agent | 0.72 | 0.00 |
| strong_prompt | 0.88 | 0.00 |
| skill_checklist | 0.93 | 0.00 |

The operational score is zero by construction for these baselines: they do not have the controller
or protected side effects. This is the precise product distinction to test, not a scoring trick.

## Proposal Implication

The proposal should say something like:

```text
We ran a first baseline calibration on three seed cards using Claude Opus/high. The result was
sobering in the right way: a strong model with a good prompt or checklist can often write the
right cautious answer. Therefore AI Junior PI is not justified by claiming that models cannot
notice risk. It is justified only if it can enforce the risk as state: the wrong file is absent,
the forbidden action survives restart, and held-out variants still block.
```

This is much more credible than pretending the baseline is weak.

## Next Benchmark Step

The next benchmark step should not be more prose. It should be:

```text
PR_01_EXECUTABLE_BASELINE_AND_CONTROLLER_RUNNER_PROOF_SLICE
```

Minimum runner:

- fixture loader for PR-01;
- direct baseline trace loader;
- first controller state objects;
- protected `prepare-review-packet` wrapper;
- side-effect manifest proving `review_packet.md` absent when blocked;
- scorecard comparing baseline textual output with controller enforcement.

Held-out fixture repair should follow:

```text
HELD_OUT_ADVERSARIAL_FIXTURE_DESIGN_AFTER_BASELINE_CALIBRATION
```

## Non-Claims

No Codex baseline has been run in this calibration. No AI Junior PI product run has been executed.
No product superiority is claimed.
