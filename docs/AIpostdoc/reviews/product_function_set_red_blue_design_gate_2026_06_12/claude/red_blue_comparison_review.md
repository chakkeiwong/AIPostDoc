# Claude Red/Blue Comparison Review

Status:

```text
PASS_FUNCTION_SET_WITH_REPAIRS
```

## Clearly Necessary

- `Decision Contract`: `KEEP / RENAME`. Strongest anchor; matches Objective-Output Contract Capture
  and explicit goals/gates.
- `Restart Memory`: `KEEP / RENAME`. Necessary if broadened from restart to durable state, resume,
  and handoff.
- `Claim Boundary Guard`: `KEEP / SPLIT / RENAME`. Necessary, but too narrow; should cover claim
  limits, authority limits, and human-decision boundaries.
- `Evaluation / Proof Fixture Support`: `KEEP / RENAME`. Necessary to resist fake progress.

## Overlap That Should Be Merged

These three are one subsystem, not three top-level product functions:

```text
Artifact Diagnosis
Same-Artifact Repair
Fixable Blocker Routine
```

Recommended merged function:

```text
Drift / Blocker Analyzer and Safe Repair Loop
```

This converges with the blinded design's `Drift and Blocker Analyzer` plus `Safe Repair Loop`.

## Missing Functions To Add Or Make Explicit

```text
ADD: Human Decision Inbox
ADD: Durable State and Handoff Ledger, unless Restart Memory is renamed and broadened
ADD: Boundary and Authority Register, unless Claim Boundary Guard is renamed/split
ADD or make explicit: Negative-Control / Prior-Failure Memory
DEFER: Multi-Agent Dissent Capture
```

## Names To Change

```text
Decision Contract -> Contract Register or Objective-Output Contract
Artifact Diagnosis -> fold into Drift / Blocker Analyzer
Same-Artifact Repair -> fold into Safe Repair Loop
Restart Memory -> Durable State and Handoff Ledger
Fixable Blocker Routine -> fold into Drift / Blocker Analyzer or Safe Repair Loop
Claim Boundary Guard -> Decision Boundary and Claim Gate
Meeting Packet -> Human Decision Inbox if decision-facing, or output surface if briefing material
Evaluation / Proof Fixture Support -> Evaluation and Negative-Control Fixtures
```

## Convergence Verdict

The blinded design converges substantially with the current set:

```text
contract/objective capture
durable state/handoff
blocker/repair logic
claim/boundary control
human escalation
```

The main divergence is granularity and naming. The current set is not random prompt residue, but it
is incomplete/overlapping as currently phrased.

## Recommended Minimal Set

```text
1. Contract Register
2. Decision Boundary and Claim Gate
3. Durable State and Handoff Ledger
4. Drift / Blocker Analyzer and Safe Repair Loop
5. Human Decision Inbox
6. Evaluation and Negative-Control Fixture Support
```

## Proposal-Language Changes

Change the proposal from a list of useful functions to a control architecture. Separate:

```text
state functions
boundary/governance functions
repair/execution functions
human escalation functions
evaluation fixtures
```

Say that some items are core control primitives and others are supporting surfaces. Meeting packet
generation is a derived output surface, not a top-level primitive. Do not claim the set is uniquely
correct or empirically validated.

