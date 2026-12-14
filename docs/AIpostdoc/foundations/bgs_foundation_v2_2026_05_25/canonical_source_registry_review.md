# Canonical Source Registry Review

Date: 2026-05-25

Target: `canonical_source_registry_review`

Artifact reviewed: `canonical_source_registry.md`

Verdict: ACCEPT_AS_SUBSTRATE

Authority status: this review is non-authoritative for foundation prose, thesis prose, package
readiness, or Snapshot rewriting. It only certifies that the source registry is a usable substrate
input for the next micro-deliverables.

## Row Checks

| check | result | evidence |
| --- | --- | --- |
| At least three technically inspected canonical/extension sources | PASS | SRC-001, SRC-003, SRC-004 are external technical papers; SRC-002 is companion code/docs; SRC-005 is project variation. |
| Rows cite exact technical locations | PASS | SRC-001 cites GI Sections 2 and 5 with Eq. (18), Eq. (19), and regime mapping; SRC-003 cites Sims-Wu Eqs. (3.1)-(3.6), (5.1); SRC-004 cites SW Eqs. (1)-(3), (10), (12)-(14). |
| Broad paper-family summaries excluded | PASS | No row is merely "New Keynesian", "Smets-Wouters style", or "Gertler-Karadi style". |
| BGS not treated as canonical baseline | PASS | SRC-005 is explicitly `project_variation`. |
| Durable-source caveat recorded | PASS_WITH_CAVEAT | Some external papers/code were inspected through `/tmp` downloads or raw URLs. They are valid inspection witnesses for this turn but should be copied into a durable source cache or replaced by repo-local manifests before foundation prose. |

## Accepted Row IDs

- SRC-001: primary candidate, Guerrieri-Iacoviello OccBin NK/ZLB paper.
- SRC-002: companion OccBin `model_dnk` code/docs.
- SRC-003: Sims-Wu QE/ZLB extension.
- SRC-004: Smets-Wouters medium-scale NK extension.
- SRC-005: BGS project variation.

## Blockers For Prose

This review does not authorize `foundation_chapters.tex`. Before prose:

- source PDFs/raw code inspection witnesses should be made durable or cited by stable URLs and hashes;
- equation inventory, notation contract, derivation ledger, code registry, primary foundation
  choice, and comparator must pass their own reviews;
- derivation obligations must be completed or precisely blocked.

Final substrate verdict for this file: `ACCEPT_AS_SUBSTRATE`.
