# Anti-Drift Report

Date: 2026-05-15T08:47:52+08:00
Status: completed

## Purpose

Record how this continuation prevented local optimization drift. The pilot objective is research
salvage and tool design, not BGS repair, pydsge debugging, or forced prototype generation.

## Local Optimization Temptations Observed

- Treat the Phase 4 auto-subset as a model specification because it is clean and has a PDF.
- Generate a Dynare `.mod` file from high-confidence components even though the system is not closed.
- Treat formula-level measurement equations as a data contract.
- Treat a failed mapping as a paper error.
- Treat YAML as an implementation reference despite no runtime approval and known package concerns.
- Treat blocked Phase 7/8 as failure rather than useful gate evidence.

## Guardrails That Worked

- The Phase 3d residual audit rejected specific mappings without escalating to author/code error
  claims.
- The Phase 4 model-block status explicitly said `partial_auto_subset_only`.
- The Phase 5 readiness decision blocked Dynare generation.
- Problem cards made blockers concrete rather than vague.
- Phase 6-8 generated blocked contracts and manifests instead of code.

## Remaining Drift Risks

- A future agent may try to "just make a reduced Dynare model" without explicit reduction approval.
- A future agent may inspect or run pydsge to resolve OBC semantics without permission.
- A future agent may overread Appendix A formulas as real-data readiness.
- A future agent may call C.76/C.75/C.57 paper errors before deriving primitives.

## Persistent Instruction Needed

Future runs should begin with:

> This is a research-salvage and tool-design experiment. Every local action must serve the decision
> package: discard, salvage reduced mechanism, continue reconstruction, request evidence, or full
> replication candidate. If an anomaly appears, open a problem card, formulate worlds, derive the
> mathematical artifact, design tests, and reject only tested mappings.

## MCP Or Skill Needed

The strongest new requirement is an orchestration layer or skill that enforces:

- objective restatement,
- problem-card creation,
- evidence status promotion,
- readiness gates,
- blocked scaffold manifests,
- anti-overclaim language,
- final salvage decision reports.

## Iteration 8 Anti-Drift Addendum

Date: 2026-05-15T22:21:54+08:00

The run avoided the tempting local objective of adding more equations after source parity. It shifted
to the true blockers: OBC semantics/runtime and data semantics. This is the intended
entrepreneurial forensic behavior: convert unresolved ambiguity into explicit artifacts and gates,
then stop claims at the exact evidence boundary.

## False Fork Stop Addendum

Date: 2026-05-16T01:51:04+08:00

The later "next best move: OBC runtime fixture, data/script semantics, or tool-design harvesting"
language was too conservative. It presented compatible safe actions as a user choice. That is a
process failure because it interrupts the principal investigator without a true veto.

Correct behavior: convert compatible safe next actions into a ranked action queue and execute the
allowed queue. Human intervention is reserved for mutually exclusive economic choices, permission
boundaries, unsafe execution, private/large/restricted data, destructive repo actions, or overclaim
risk.
