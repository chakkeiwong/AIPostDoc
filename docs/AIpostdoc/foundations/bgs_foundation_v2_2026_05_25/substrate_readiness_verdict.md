# BGS Foundation v2 Substrate Readiness Verdict

Date: 2026-05-25

Foundation package path: `docs/AIpostdoc/foundations/bgs_foundation_v2_2026_05_25/`

Target stage: Stage 2, pre-prose foundation substrate.

Verdict: SUBSTRATE_READY_FOR_CLAUDE_REVIEW__FOUNDATION_PROSE_BLOCKED

Authority status: this file is non-authoritative for foundation prose, package readiness, thesis
progress, or Snapshot rewriting. It summarizes Stage 2 substrate artifacts for external review.

## Required Files

| required file | status | review artifact | review verdict |
| --- | --- | --- | --- |
| `canonical_source_registry.md` | present | `canonical_source_registry_review.md` | ACCEPT_AS_SUBSTRATE |
| `executable_code_registry.md` or certificate | present | `executable_code_registry_review.md` | ACCEPT_AS_SUBSTRATE_WITH_NO_RUN_CAVEAT |
| `selected_primary_foundation.md` | present | `primary_foundation_selection_review.md` | ACCEPT_AS_SUBSTRATE |
| `source_equation_inventory.md` | present | `source_equation_inventory_review.md` | ACCEPT_AS_SUBSTRATE_WITH_PROSE_BLOCKER |
| `source_grounded_notation_contract.md` | present | `notation_provenance_review.md` | ACCEPT_AS_SUBSTRATE_WITH_PROSE_BLOCKER |
| `derivation_obligation_ledger.md` | present | `derivation_obligation_review.md` | ACCEPT_AS_BLOCKING_SUBSTRATE |
| `gold_standard_foundation_chapter_comparator.md` | present | `gold_standard_comparator_review.md` | ACCEPT_AS_SUBSTRATE |

## Primary Foundation

The selected primary foundation is:

```text
PF-001 = Guerrieri-Iacoviello OccBin New Keynesian ZLB model,
        Section 5 plus companion model_dnk code pair.
```

Extension sources:

- Sims-Wu for QE and endogenous QE at the ZLB;
- Smets-Wouters for the medium-scale real/nominal block;
- BGS as the project-specific variation to be mapped, not the baseline.

## What This Stage Admits

This stage admits a source/code/equation/notation/derivation/comparator substrate for review.

It does not admit:

- foundation chapters;
- a baseline model run;
- a completed foundation package;
- Snapshot 07 or any thesis rewrite;
- claims that BGS equations are corrected;
- claims that pydsge or Dynare execution has succeeded.

## Blocking Status For Stage 3

Foundation prose is currently blocked by:

```text
foundation_chapters_blocked_pending_derivation_ledger
```

Rationale:

- derivation obligations are identified but mostly pending;
- some key BGS extension derivations are explicitly blocked;
- external source/code witnesses should be made durable or cited through stable manifests before
  prose;
- no displayed equation may be written until it can carry 100% source, notation, derivation, and
  code/certificate linkage.

## Next Review

Run Claude substrate review with target:

```text
bgs_foundation_substrate_review
```

The review must inspect actual files in this directory and must reject if it sees foundation prose,
Snapshot prose, composite-primary foundation leakage, broad literature-summary rows, missing IDs, or
unhonest code/run claims.
