# SYNTH-SG300-289: Operation Budget Integrity Audit

Date: 2026-05-20
Operation id: `OP-289`
Operation type: `critic_revision_operation`
Review target: `research_depth_and_duration`

## Audit

The run reaches 300 operations only if OP-254..300 are counted as distinct synthesis operations
with concrete artifacts and deltas. The stop certificate itself is not counted as an operation.

## Integrity Rule

Any operation with no new evidence, claim-status change, chapter-readiness delta, badge delta,
hypothesis-world delta, or tool-design delta must be listed as invalid. The synthesis tranche
therefore uses separate artifacts for matrices, chapter packages, certificates, review checklists,
and final assembly inputs rather than table rows alone.
