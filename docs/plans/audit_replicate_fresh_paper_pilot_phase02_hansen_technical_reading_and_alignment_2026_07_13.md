# Fresh-Paper Pilot Phase 02: Hansen Technical Reading And Alignment

Date: 2026-07-13

Status: `COMPLETE_WITH_LIMITS_PHASE03_FIRST_ORDER_RECONSTRUCTION_NEXT`

## Objective

Complete PI-style technical reading of Hansen (1985), close the necessary
Rogerson/Kydland-Prescott/HP-filter source branches, and map the paper's model,
calibration, solution, and Table 1 construction to the pinned Dynare code.

## Entry Conditions

- Phase 01 selected Hansen (1985) and created the durable primary corpus.
- The PDF, code, helper, README, metadata, and text extract hashes are recorded.
- No runtime result or paper-typo claim exists.

## Skeptical Preflight Audit

Checked on 2026-07-13 against the live lane validator, Phase 01 result,
durable corpus, primary PDF, and pinned code.

- **Wrong baseline:** the primary comparator is Hansen's paper, especially
  equations (1)-(14), the Appendix, calibration text, footnotes 15-18, and
  Table 1. The third-party Dynare file is a candidate implementation, not an
  authority.
- **Proxy promotion:** parse success, matching parameter literals, code
  comments, and source-file counts are explanatory only. They cannot establish
  model identity, numerical replication, or a paper error.
- **Missing stops:** this phase stops before model execution, package install,
  source-original edits, or any conclusion that depends on numerical output.
- **Unfair comparison:** divisible and indivisible economies must be compared
  under the paper's common calibration, shock law, sample length, filtering,
  and moment definitions; implementation differences remain separate rows.
- **Hidden assumptions:** the paper PDF controls over OCR; the code's variable
  names and comments may be wrong; and Hansen's 1985 quadratic approximation
  is not presumed numerically equivalent to modern Dynare first-order
  perturbation.
- **Stale context:** the lane validator identifies this file and Hansen Phase
  02 as the sole live Audit-Replicate frontier. V39 Phase 3B remains deferred.
- **Environment mismatch:** Octave exists but Dynare is absent from `PATH`.
  Source reading and static alignment remain valid; runtime does not.
- **Artifact fitness:** each planned artifact answers a named alignment or
  provenance question. Row counts and review counts are not phase criteria.

The plan passes preflight after these limits are recorded. The earliest cheap
veto diagnostics are direct PDF-to-code equation mapping, semantic tracing of
`r` and `w`, and an explicit solution/filter protocol comparison.

## Default And Assumption Audit

| Choice | Provenance | Justification | Failure mode | Early diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| Hansen PDF as scientific baseline | selected primary source | same-object target for Table 1 | PDF scan or transcription is misread | inspect page image beside layout text | reviewed default |
| pinned Dynare code as candidate witness | public replication repository at pinned commit | compact executable interpretation worth testing | third-party code differs from paper | equation-by-equation alignment | hypothesis |
| Rogerson, Kydland-Prescott, and HP closure depth | paper citations and imported mechanisms | sufficient depth for lottery, approximation, and filter interpretation | a material imported step remains unsupported | row-level technical triage and blocker record | baseline |
| paper calibration shared across both economies | Section 4 | required for the Table 1 comparison | branch-specific parameter or steady-state difference is hidden | calibration and steady-state ledger | hypothesis pending audit |
| no numerical equivalence between solution methods | paper Section 5 and code command surface | avoids false exact-replication claims | modern perturbation differences are mislabeled as paper discrepancy | freeze method-difference contract before runtime | reviewed default |
| capital-correlation discrepancy remains open | Table 1 versus code comment | multiple explanations remain live | comment is promoted to typo evidence | inspect PDF image, table semantics, and generated-code behavior separately | hypothesis |

## Pre-Mortem

- The alignment could appear complete while mapping code names rather than
  economic semantics. Trace every price variable through its production FOC.
- The code could execute later while using a different approximation or moment
  estimator. Freeze those differences before selecting a runtime rung.
- A negative replication could be caused by transcription, finite-simulation
  Monte Carlo variation, filtering endpoints, or seed policy rather than the
  model. Keep these explanations separate and require discriminating artifacts.
- Citation closure could become a literature-count exercise. Inspect only the
  technical passages needed for lottery aggregation, solution approximation,
  and HP filtering, and record access blockers honestly.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Does the pinned code implement the paper's two model economies and Table 1 protocol closely enough to justify bounded execution or an independent reconstruction? |
| Baseline | Exact paper equations (1)-(14), footnotes 15-18, Table 1, and Appendix; not the code header. |
| Primary criterion | Every material code equation, calibration, timing choice, simulation/filter choice, and reported moment maps to a paper location or an explicit implementation divergence. |
| Vetoes | swapped wage/rental semantics hidden, timing mismatch, different shock law, different solution approximation treated as exact, missing lottery derivation, or Table 1 construction mismatch. |
| Explanatory only | variable names, comment claims, line counts, and successful parsing. |
| Not concluded | numerical replication, typo, scientific truth, or Dynare equivalence. |
| Artifacts | PI reading note, equation inventory, notation map, derivation ledger, source-code alignment, and Phase 02 result. |

## Required Work

1. Read Sections 2-6 and the Appendix with equation-level notes.
2. Capture and technically triage Rogerson (1984), Kydland-Prescott (1982),
   and the HP-filter source needed for the imported mechanism/method.
3. Reconstruct the canonical equation order and notation.
4. Derive the divisible and indivisible labor FOCs and steady states.
5. Audit the code's labels for `r` and `w`, timing, shock process, steady-state
   formulas, perturbation order, HP filter, simulation replication, and moments.
6. Freeze the exact Table 1 target values and uncertainty interpretation.
7. Decide whether the next executable rung is pinned Dynare, an independent
   Python/Octave linear solution, or both.

## Checks

- Every displayed derivation unit gets a source location and code alignment.
- Citation closure rows state inspected/deferred/access-blocked status.
- Retrieved originals remain unchanged.
- One skeptical source-code alignment review checks the mismatch ledger.

## Forbidden Claims And Actions

- No typo claim from code comments.
- No package install, broad runtime, MCMC, or source-original edits.
- No substitution of generic RBC derivations for Hansen's source sequence.
- No product-readiness or universal-replication claim.

## Handoff

Phase 03 begins only with an accepted executable/no-run choice, exact commands,
Table 1 comparator, numerical vetoes, random-seed/Monte-Carlo policy, and a
clear statement of how the paper's 1985 quadratic approximation differs from
modern first-order Dynare perturbation.

## Stop Conditions

- A required technical source remains unavailable after bounded public search
  and the missing content prevents a defensible derivation or method contract.
- Primary-source and code semantics remain materially ambiguous after direct
  equation tracing and one skeptical review.
- The next discriminating action requires package installation, GPU, a command
  expected to exceed 15 minutes, source-original mutation, or another Tier C
  boundary.
- Another lane begins editing a Phase 02-owned artifact.
