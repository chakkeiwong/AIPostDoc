# Phase 5ZB Result And Phase 5ZC Plan Fresh Codex Review

Date: 2026-07-13

Reviewer: fresh `fork_turns="none"` Codex read-only agent

Round: 1

## Verdict

```text
REVISE
```

## Findings

1. Moderate: the Phase 5ZB result claimed six distinct context-isolated
   workers, but the preserved manifest lacked worker identifiers and prompt
   paths/hashes. Bind every invocation to a root-recorded worker task name and
   exact prompt, or qualify the identity/isolation claim as not independently
   attested.
2. Moderate: Phase 5ZC allowed two workers but listed only its first prompt as
   a required artifact. Preserve and hash one prompt per consumed slot and bind
   each in the invocation manifest.
3. Low: the Phase 5ZC two-action path is selected by source/task fit. Interpret
   any pass as new-task feasibility conditional on that fit, not task transfer.

The reviewer independently confirmed that the then-published Phase 5ZB hashes
matched, the diagnostic/trace/manifest agreed on `BR=1`, `PP=1`, `MX=4`, and
the controller/content/science, source-target, proxy, and stop boundaries were
otherwise sound.

## Repair

- added root-recorded unique worker task names and prompt path/hash bindings to
  every Phase 5ZB invocation row;
- made the terminal validator enforce prompt bindings, worker-ID uniqueness,
  and the non-attested identity scope;
- added an adversarial prompt-binding and worker-reuse test;
- qualified all worker identity/context-isolation language in the result;
- added all six prompt hashes to the result bindings;
- added the second Phase 5ZC prompt and per-slot manifest binding contract;
- narrowed Phase 5ZC to feasibility conditional on source/task fit.

Focused rereview is required before activation.

Post-repair focused checks: terminal validator accepted and `15` adversarial
tests passed.

## Focused Rereview

Round 2 verdict: `REVISE`.

The rereviewer found that terminal validation enforced only per-row upper
bounds, so an empty terminal manifest could bypass prompt and worker bindings
while replaying existing disk responses. It also found one residual use of
"task transfer" in the Phase 5ZC default audit.

Round 2 repair:

- terminal validation now requires the exact six-key invocation set
  (`BR1`, `PP1`, and `MX1` through `MX4`);
- an empty-terminal-manifest regression was added;
- the residual wording now says fixed-interface feasibility conditional on the
  source/task-fit screen.

One final focused rereview is required before activation.

## Final Rereview

Round 3 verdict:

```text
AGREE
```

The final reviewer found no remaining material defect. It confirmed that the
terminal manifest requires exactly `BR1`, `PP1`, and `MX1` through `MX4`, that
every row binds a unique root-recorded worker task name and prompt path/hash,
that the empty-terminal regression fails closed, and that Phase 5ZC is
consistently limited to one-task fixed-interface feasibility conditional on
the predeclared source/task-fit screen.

Final focused checks after the round-2 repair: terminal validator accepted and
`16` adversarial tests passed.
