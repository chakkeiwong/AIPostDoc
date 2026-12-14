# Local Common-Sense Review

Date: 2026-06-13

Target:

```text
six-primitives build-substance artifact package
```

## Reader Question

Does this package give real substance behind each Workbench primitive, in language a PI and small
engineering team can understand, without overclaiming that the product is already built?

## Verdict

```text
LOCAL_PASS_WITH_LIMITS
```

## What Works

The readable layer is much closer to real product substance than the previous proposal section. It
does not merely say "Contract Register" or "Handoff Ledger." It explains what the primitive does,
shows how a PI would use it, names the state object, names a first API/module direction, and gives a
fixture that can fail. That is the right answer to the reviewer who worries this is just a prompt
or a skill file with better branding.

The strongest product distinction is now visible: Workbench is not claiming that prompts are useless.
It claims that prompts can request careful behavior, while Workbench stores and validates state
across artifacts and restarts. The examples make that concrete: blocked internal-review packet,
non-claim footer that cannot save a forbidden action, reset memo rejected without forbidden restart,
meeting packet rejected without paused actions, proof story rejected without negative control.

The architecture path is also appropriately modest. ARCH-A is a local CLI/library plus
markdown/JSON state package. That is less glamorous than a platform, but it is exactly the right
first proof because it tests whether the wrong next action becomes unavailable.

## Remaining Limits

The package is still a design package. It does not include code, executed tests, UI, data store
implementation, or product usability evidence. A builder can estimate a first sprint from it, but
cannot treat it as implementation readiness.

Post-Claude repair strengthened this point by adding one stitched grant-abstract walkthrough and a
smaller day-one hard core: ContractRecord, ClaimBoundary, HandoffLedger, EvaluationFixture, state
store, minimal CLI, and four first fixtures. DriftVerdict and HumanDecisionPacket remain important,
but are now explicitly marked as deferred companion structure for the first proof.

The readable layer is long. For a panel-facing proposal, it should later be summarized into a
shorter chapter or appendix section while keeping this package as due-diligence material. Do not
paste all substrate files into the front proposal.

## Recommendation

Close this pass as a product-substance layer with limits. The most natural next frontier is to
integrate a compressed version into the proposal as the next Russian-doll layer, while preserving
the full artifact pack as due diligence. A separate implementation sprint should remain blocked
until explicitly authorized.
