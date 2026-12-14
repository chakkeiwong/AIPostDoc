# BGS D373 Plan: Appendix K Posterior-Geometry Report Integration

Date: 2026-07-03 HKT

## Objective

Integrate D363--D372 Appendix K evidence into the committee-facing report and
master program without overstating it. The goal is a reader-facing PDF delta:
Appendix K is mechanically runnable under bounded full-54 sampler diagnostics,
but posterior coherence and same-object Appendix K replication remain blocked
by mixed local-mode and ridge/source-model geometry.

## Evidence Contract

Question: What should the committee report now say about Appendix K after the
D363--D372 debugging sequence?

Baseline/comparator:

- Previous report language only reached source-root-guarded pre-sampler status.
- New evidence includes D363 selected sampler smoke, D364 selected posterior
  mechanics, D366 root-block proposal repair, D367 full-54 sampler smoke, D368
  all-at-once full-54 weak incoherence, D370 block sampler no-breakthrough, D371
  geometry classifier, and D372 replay/profile route.

Primary pass criteria:

- The monograph TeX body changes in the Appendix K status, consolidated blocker
  summary, and final gate summary.
- The PDF recompiles.
- The new prose is human-readable and does not use D-number-only shorthand as
  the main explanation.
- The master program records the D371--D373 sequence.

Veto diagnostics:

- Claiming posterior convergence, Appendix K replication, final BGS truth, or
  paper error.
- Saying Appendix K is still only pre-sampler after D367/D370 proved bounded
  full-54 sampler mechanics run.
- Saying sampler mechanics solve posterior coherence after D368/D370 failed.
- Updating only governance artifacts without TeX/PDF body delta.

## Skeptical Plan Audit

This is an integration step, not another runtime experiment. The artifact must
answer a reader-facing question: how the Appendix K status changes after the
new sampler and replay evidence. The plan avoids artifact-count progress by
requiring monograph body edits and a compiled PDF. It avoids overclaiming by
keeping the final status as resolved-or-blocked.

Audit verdict: pass. Patch report and master program, compile PDF, and write a
phase result.

