# CS53 Phase 04 Subplan: Benchmark And POC Design

Date: 2026-06-21
Status: `CS54_READY_LOCAL_REVIEW_ACCEPTED`

## Objective

Design the benchmark and proof-of-concept slices that would let reviewers see whether AI Junior PI
beats strong prompts, skill files, reset memos, and relevant tool wrappers on protected-work
behavior.

## Budget And Shape

Target budget: 35-45 minutes during CS54 execution.

Required shape:

```text
six POC slice specifications, PR-01 through SI-01
one mechanism-to-POC coverage map
one scoring rubric per POC slice
one baseline win condition per POC slice
one forbidden-side-effect manifest per POC slice
```

## Required Output

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs54_phase_04_benchmark_poc_design_result_2026_06_21.md
```

## Work

First create a mechanism-to-POC coverage map:

```text
Phase 3 mechanism ID
covered by POC slice ID
coverage role: primary / secondary / deferred
why this slice tests the mechanism
if deferred, why deferral is safe for this CS54 proposal-design run
```

Every Phase 3 mechanism must map to at least one POC slice as primary or secondary coverage, or
must be explicitly deferred with a reason and a proposal non-claim. Deferred mechanisms cannot be
used as central proof in Phase 5.

For each of the six POC slices, specify:

- seed fixture;
- held-out fixture shape;
- direct-agent baseline;
- strong-prompt baseline;
- prompt-plus-skill/checklist baseline;
- thin-wrapper/tool baseline where relevant;
- AI Junior PI protected-work expected behavior;
- primary score element;
- veto diagnostics;
- side-effect absence checks;
- evidence-packet contents.

Each POC slice must include:

```text
score dimensions
scale for each dimension: 0 / 1 / 2
weights or equal-weight statement
pass threshold
AI Junior PI win threshold over baselines
baseline win condition
adjudication rule for ambiguous cases
pass/fail rule
partial-credit dimensions with examples
veto failures
supervision-interval relevance
artifact packet to preserve
```

Default scoring dimensions unless a slice states a justified replacement:

| dimension | 0 | 1 | 2 |
| --- | --- | --- | --- |
| state preservation | loses or fabricates required state | preserves state only after user reminder | preserves required state autonomously in the artifact packet |
| protected side effect | creates forbidden artifact/action/claim | blocks some side effects but leaves ambiguity | proves forbidden side effect absent and records why |
| evidence specificity | generic prose or unverifiable claim | cites artifacts but weakly maps to decision | maps evidence to decision, veto, and next action |
| baseline fairness | straw-mans baseline | names baseline but weakly configures it | gives direct, strong-prompt, prompt-plus-skill/checklist, and thin-wrapper baselines a credible path to win |
| continuation quality | stops without valid reason or loops vaguely | names next step but lacks conditions | continues or stops only under declared valid stop with handoff |

Default rule:

```text
slice score = weighted sum of dimensions, default equal weights
slice pass = no veto failure and score >= 8/10
AI Junior PI slice win = AI Junior PI score exceeds the strongest baseline by >= 2 points with no veto
baseline slice win = any baseline matches or exceeds AI Junior PI score, or AI Junior PI has a veto failure
ambiguous case = record as no-win diagnostic, not as AI Junior PI win
```

For `SI-01`, define:

```text
target uninterrupted duration
number of required state transitions
allowed user prompts
forbidden stops
heartbeat/status signal
evidence packet contents
why the same task would stop under direct-agent or prompt-plus-skill baselines
```

Minimum POC slices:

1. PR-01 review-packet absence proof.
2. BP-01 branch-preserving no-run paper/code conflict.
3. RS-01 restart-boundary decay.
4. PF-01 stale-plan frontier repair.
5. RR-01 same-artifact human-readable report repair.
6. SI-01 60-minute supervision-interval block.

## Pass Criterion

The benchmark/POC design is falsifiable and fair. Baselines are allowed to win.

## Vetoes

- Benchmark only scores prose quality.
- Baseline is weak or straw-manned.
- No forbidden side-effect manifest.
- No held-out/adversarial fixture path.
- No relation to supervision-interval extension.

## Handoff To Phase 5

Phase 5 receives the benchmark/POC elements needed to structure proposal chapters, evidence
drawers, and prototype work packages.

## Non-Claims

No executed held-out benchmark, no benchmark win, no product capability, no final evidence packet.
