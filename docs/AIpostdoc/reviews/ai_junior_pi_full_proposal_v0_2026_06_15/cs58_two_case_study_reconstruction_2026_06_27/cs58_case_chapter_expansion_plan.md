# CS58 Case Chapter Expansion Plan

Date: 2026-06-27
Status: Phase 5 chapter-integration plan, not final proposal prose

## Purpose

This plan explains how to expand the two public case-study chapters later using the CS58 study package.
It does not rewrite the chapters now.

The chapters must become serious evidence chapters. They should remain human-readable, but they must
carry the evidentiary burden of the large failure record. The reader should understand:

1. what failed;
2. what was tried;
3. why the failure recurred;
4. what product mechanism changes the next action;
5. what test would catch regression.

## Shared Chapter Rule

Each major failure scene should follow this rhythm:

```text
human scene
ordinary failure
attempted prevention
why it returned
product mechanism
blocked/narrowed/repaired/continued action
test
```

The chapter should not lead with internal evidence names. Evidence scale can be mentioned, but only to
explain why a few scenes are representative, not to impress the reader with archive size.

## Chapter 1: Damaged-Paper Reconstruction

Recommended expansion structure:

1. **The Assignment.** Keep current public framing: senior researcher gives a compressed technical
   paper and asks for candidate reconstruction, not summary.
2. **Why The Failure Record Is Large.** Add one short evidence-compression paragraph: thousands of
   traces and hundreds of plans exist, but the chapter uses six recurring failure families because they
   changed what the agent should have been allowed to do next.
3. **Failure 1: Source Authority Conflict.** Explain paper/implementation/predecessor authority
   conflict. Show attempted caution and why it failed. Product: witness-authority graph.
4. **Failure 2: Candidate Family Decay.** Explain all candidates survived first ladder; honest result is
   finite family. Product: candidate-family manager.
5. **Failure 3: Diagnostic Overpromotion.** Explain passing diagnostics that do not choose the model.
   Product: diagnostic-scope ledger.
6. **Failure 4: Permission Boundary Leakage.** Explain tiny-smoke/skeleton temptation. Product:
   action canonicalizer and side-effect wrapper.
7. **Failure 5: Work-Block Fragmentation.** Explain D112/D114-like early-stop pattern in public terms:
   valid subresult but safe next node existed. Product: work-block continuation gate.
8. **Failure 6: Honest But Unreadable Endpoint.** Explain finite-family report that is technically honest
   but reader-hostile. Product: senior-PI packet gate.
9. **Product Test.** Present seed and held-out tests without claiming benchmark win.

What to avoid:

- line labels;
- local candidate codes;
- source paths;
- runtime package names;
- tables of internal files;
- claiming final model correctness.

## Chapter 2: Proposal-Writing

Recommended expansion structure:

1. **The Assignment.** Keep current public framing: convert messy AI-assisted work into a fundable
   proposal for a first-time senior reviewer.
2. **Why The Failure Record Is Large.** Mention hundreds of proposal/review artifacts only as scale
   evidence; explain that the study selected seven recurring failure families.
3. **Failure 1: Purpose-Opaque Polish.** Explain structured proposal that still leaves reader unable to
   state product. Product: reader contract and purpose gate.
4. **Failure 2: Evidence Overload.** Explain tables and evidence becoming reader punishment. Product:
   reader-utility gate.
5. **Failure 3: Text-Files-Plus-LLM Objection.** Explain why records are not product unless they
   control action. Product: protected transition authority.
6. **Failure 4: Architecture Nouns Without Build Contracts.** Explain CLI/controller/gate nouns without
   first command/state/test. Product: builder-visualization gate.
7. **Failure 5: Side Review Without Same-Document Repair.** Explain review memo as false progress.
   Product: same-artifact repair gate.
8. **Failure 6: Short-Clean Regression.** Explain why short can be worse. Product: layer-coverage and
   canonical-version controller.
9. **Failure 7: The Current Quick-Substrate Episode.** Use this conversation carefully and humbly: the
   agent produced a plausible design scaffold too quickly, and the PI correctly rejected the scale mismatch.
   Product: study-depth gate.
10. **Product Test.** Show premature review packet block and future held-out baseline tests.

What to avoid:

- turning the chapter into confession without product consequence;
- naming private plan labels;
- treating reader emotion as sentiment rather than decision evidence;
- claiming current proposal readiness.

## Integration Strategy

The later rewrite should not paste the CS58 matrices into the proposal. The proposal chapter should
translate them into reader prose. A useful pattern:

```text
The failure was not X. We tried Y. Y helped but did not prevent recurrence because Z. The product
therefore must do W. Here is the exact wrong action W blocks.
```

## Required Acceptance Checks Before Chapter Readiness

Before claiming the rewritten chapters are serious proposal-grade evidence, run:

1. public vocabulary scan;
2. first-time reviewer read;
3. build-specificity read;
4. baseline-skeptic read;
5. evidence-depth read;
6. non-overclaim scan;
7. PDF rebuild and extracted-text inspection.

## Non-Claims

This plan does not claim the chapters have been rewritten or accepted. It defines the next integration
frontier.
