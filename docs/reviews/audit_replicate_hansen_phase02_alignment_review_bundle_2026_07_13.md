# Hansen Phase 02 Alignment Read-Only Review Bundle

Date: 2026-07-13

Review name: `audit-replicate-hansen-phase02-alignment`

Supervisor/executor: Codex

Reviewer: fresh Codex read-only reviewer

Claude was not launched because the execution platform rejected disclosure of
workspace-derived review artifacts. The fresh Codex review is the permitted
independent substitute; it remains advisory and read-only.

## Role Boundary

The reviewer must not edit files, run mutating commands, launch agents, run the
scientific model, approve boundary crossings, or act as execution authority.
This review cannot authorize Phase 03 or certify a scientific claim.

## Objective

Decide whether the source-led Hansen (1985) technical alignment and proposed
Phase 03 CPU evidence contract contain a material mathematical, timing,
comparator, diagnostic, or claim-boundary defect.

## Artifacts To Inspect

- `docs/AIpostdoc/literature/hansen_1985_foundation_corpus_2026_07_13/05_pi_reading_notes/hansen_1985_pi_reading_note.md`
- `docs/AIpostdoc/literature/hansen_1985_foundation_corpus_2026_07_13/05_pi_reading_notes/hansen_1985_code_audit.md`
- `docs/AIpostdoc/literature/hansen_1985_foundation_corpus_2026_07_13/07_derivation_notes/hansen_1985_derivations.md`
- `docs/AIpostdoc/literature/hansen_1985_foundation_corpus_2026_07_13/08_foundation_model/source_code_alignment_matrix.md`
- `docs/AIpostdoc/literature/hansen_1985_foundation_corpus_2026_07_13/08_foundation_model/mismatch_ledger.md`
- `docs/plans/audit_replicate_fresh_paper_pilot_phase03_hansen_first_order_cpu_reconstruction_2026_07_13.md`

Do not inspect the whole repository. If a source assertion cannot be verified
from the bounded packet, flag it rather than expanding scope.

## Key Facts To Challenge

1. Paper production uses beginning-of-period (k_t). The pinned Dynare
   equations use `k(-1)` in production and report current `k`; current
   official Dynare documentation describes current `k` as end-of-period
   capital. The packet therefore nominates timing as the leading, unproven
   explanation of the 0.06/0.05 capital correlations.
2. Hansen prints a level AR(1) technology law with positive nonzero-mean
   innovations; the code uses a centered log AR(1). The packet calls them
   locally related, not identical.
3. Hansen/Kydland-Prescott use a finite-neighborhood quadratic objective
   approximation; the code uses Dynare order 1. The packet does not call the
   methods identical.
4. Printed (h_0=0.53) yields branch steady hours 0.3008658 and 0.3020843;
   exact equality requires approximately 0.53432417.
5. Phase 03 preregisters a first-order reconstruction and dual-timing
   diagnostic, not an exact replication.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Is the Phase 02 alignment sufficiently correct and bounded to hand off to Phase 03? |
| Baseline/comparator | Hansen paper equations, timing, Table 1, and source-led derivations; the third-party code is a candidate witness only. |
| Primary criterion | No material error in FOCs/steady states/timing transform, no hidden exactness promotion, and Phase 03 has a fair falsifiable comparator with vetoes and fixed nonclaims. |
| Veto diagnostics | wrong capital-time transform; incorrect steady-state algebra; method or shock-law equivalence overclaim; primary criterion made unfalsifiable; weak/ambiguous Table 1 threshold; missing seed/filter/initialization veto; runtime authority hidden in the review. |
| Explanatory diagnostics | wording, file organization, optional additional sensitivity, cosmetic code typos. |
| Not concluded | numerical replication, paper typo, paper error, exact original-method reproduction, final scientific truth, universal controller capability, or product readiness. |

## Review Questions

1. Are the divisible and indivisible FOCs and steady-state derivations
   internally correct?
2. Does the paper/code capital timing transform follow from the stated
   equations, and is the proposed dual-timing test capable of falsifying it?
3. Are the level-versus-log shock and Kydland-Prescott-versus-Dynare method
   distinctions stated strongly enough?
4. Is Phase 03's primary timing criterion mathematically unambiguous, fair
   across both branches and seed batches, and appropriately separated from
   engineering vetoes?
5. Are Monte Carlo uncertainty, filtering, seed, and initialization handled
   well enough for a bounded first run?
6. Does any artifact imply exact replication, paper error, or runtime
   authority beyond the evidence?

## Required Output

Return concise severity-ordered findings with exact artifact references. If
`REVISE`, state the smallest concrete repair. End with exactly one final
line:

```text
VERDICT: AGREE
```

or

```text
VERDICT: REVISE
```
