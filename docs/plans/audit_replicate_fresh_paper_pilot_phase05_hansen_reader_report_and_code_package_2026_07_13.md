# Hansen Fresh-Paper Pilot Phase 05: Reader Report And Code Package

Date: 2026-07-13

Status: `REVIEWED_COMPLETE_WITH_LIMITS`

Lane: `audit_replicate_controller`

Milestone: `arc_milestone_05_fresh_small_paper_pilot`

## Objective

Turn the reviewed Hansen source, derivation, Phase 03 reconstruction, and Phase
04 same-object evidence into a compact self-contained scientific report and a
locally verifiable reproduction package. The report must teach the economic
mechanism and capital-timing diagnosis without requiring the reader to traverse
phase plans, governance notes, or raw run directories.

## Entry Conditions

- The durable Hansen corpus contains the primary paper, bounded method and
  mechanism sources, pinned third-party code, technical reading, derivations,
  notation, study copy, and source-code alignment.
- Phase 03 is `REVIEWED_COMPLETE_WITH_LIMITS` and reports `STRONG_SUPPORT` from
  the independent first-order reconstruction.
- Phase 04 is `REVIEWED_COMPLETE_WITH_LIMITS`; its independent review returned
  `AGREE` after checking the generated transformation, all raw rows and timing
  aggregates, numerical vetoes, deterministic rerun evidence, and exact
  implementation hashes.
- No new numerical question, model variant, parameter tuning, source retrieval,
  or Tier C action is needed for this synthesis phase.

## Skeptical Plan Audit

The wrong baseline would be the Phase 04 result note or an auto-generated
artifact index. Both are evidence-rich but organized around execution and
review, not reader understanding. The correct baseline is a short scholarly
replication note that explains the paper's mechanism, reconstructs the disputed
statistic, distinguishes paper and code timing, reports uncertainty and
validity checks, and provides exact reproduction entry points.

The audit explicitly checks:

- **Wrong comparator:** Hansen's printed Table 1 remains the scientific target;
  the third-party code is a witness, not the source of truth.
- **Proxy promotion:** test counts, manifest hashes, reviewer agreement, and
  successful PDF compilation cannot establish the scientific conclusion.
- **Hidden assumption:** modern first-order Dynare/Python agreement does not
  identify Hansen's finite-neighborhood approximation algorithm.
- **Stale context:** the report must use reviewed Phase 04 evidence, not the
  corpus README's former Phase 02/03 status.
- **Artifact fitness:** the report body, rendered PDF, package manifest,
  verifier, and readback answer the phase question; another governance memo
  does not.
- **Unfair presentation:** paper-timed and code-timed capital must use the same
  shocks, samples, HP filter, and uncertainty calculation.
- **Stop conditions:** any unresolved source/run mismatch, report claim beyond
  reviewed evidence, broken manifest, failed build/readback, or Tier C need
  blocks closeout.

The audit passes. This phase synthesizes accepted evidence and performs local
build/readback checks; it does not run another scientific comparison.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can a technically literate macroeconomics reader understand and locally reproduce the strongest defensible Hansen reconstruction from one compact package? |
| Source baseline | Hansen (1985) Sections 2-6, Appendix, and Table 1, with the primary paper controlling mathematical and tabular facts. |
| Code baseline | Pinned third-party `Hansen_1985.mod` and helper, plus the reviewed independent Phase 03 and generated-copy Phase 04 implementations. |
| Primary criterion | The rendered report explains the divisible/indivisible mechanism, the paper/code capital-timing map, comparable numerical results with uncertainty, numerical vetoes, ranked remaining explanations, and exact nonclaims; the package manifest and verifier resolve every reproduction entry point and hash; common-sense readback finds no material opacity or unsupported claim. |
| Vetoes | Source sequence or equation misstatement; current code `k` mislabeled as production-period `k_t`; Phase 03/04 values or uncertainty copied incorrectly; helper failure treated as scientific rejection; method/runtime gap hidden; manifest hash/path failure; PDF build or extracted-text readback failure; governance prose substituted for scientific explanation. |
| Explanatory only | Page count, equation count, file count, test count, review count, hash count, and build success. |
| Not concluded | Hansen's original algorithm or RNG recovered; author-runtime, Dynare 7.1, or exact replication; paper/code error as final truth; universal paper replication; product readiness; publication acceptance. |
| Preserved result | `10_report_and_code_package/` containing TeX, PDF, text extract, package README, manifest, verifier, validation result, and reader readback, plus one consolidated Phase 05 result. |

## Default And Assumption Audit

| Choice | Provenance | Justification | Failure mode | Earliest diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| compact scholarly note | master program Phase 6 | enough space for mechanism, evidence, and limits without monograph drift | terse report remains phase-language dependent | two-minute reader questions and extracted-text scan | reviewed format hypothesis |
| source-led equation order | Hansen study copy | keeps the paper rather than code primary | synthetic RBC exposition replaces the selected source | equation/source cross-check | reviewed default |
| Phase 04 as main numerical table | reviewed same-object evidence | strongest current fixed-shock reconstruction | modern first-order agreement mislabeled exact | explicit evidence ladder and method-limit section | reviewed default |
| local TeX/PDF | lane mission asks for a human-readable PDF | rendered artifact supports real readback | build success masks poor explanation | extracted-text and common-sense readback | delivery format |
| manifest references rather than copied raw outputs | immutable canonical runs | avoids stale duplication while preserving exact paths and hashes | referenced artifacts drift or disappear | local package verifier | reviewed default |
| no new simulation | Phase 04 closes the planned numerical question | synthesis is now the highest-value frontier | report hides an unresolved scientific veto | Phase 04 review and result audit | fixed boundary |

## Report Contract

The report must contain reader-facing sections for:

1. question and bottom line;
2. divisible versus lottery-indivisible labor mechanism;
3. source model, calibration, timing, and Table 1 protocol;
4. paper-to-code equation and timing map;
5. reconstruction ladder and fair comparison design;
6. main Table 1 results and paired uncertainty;
7. engineering/numerical validity before interpretation;
8. strongest scientific explanation and ranked alternatives;
9. reproducibility instructions;
10. limitations, falsifiers, and precise verdict.

Artifact IDs belong in citations, footnotes, or the reproducibility appendix;
they must not carry the main narrative.

## Required Artifacts

Root:
`docs/AIpostdoc/literature/hansen_1985_foundation_corpus_2026_07_13/10_report_and_code_package/`

- `hansen_1985_replication_note.tex`
- `hansen_1985_replication_note.pdf`
- `hansen_1985_replication_note_pdf_text.txt`
- `README.md`
- `package_manifest.json`
- `verify_hansen_pilot_package.py`
- `package_validation.json`
- `reader_readback.md`

Consolidated result:
`docs/AIpostdoc/results/audit_replicate_fresh_paper_pilot_phase05_hansen_reader_report_and_code_package_2026_07_13.md`

## Checks And Commands

1. Verify corpus rows and the Phase 03/04 canonical run manifests.
2. Run the package verifier in check mode.
3. Build with `latexmk -pdf -interaction=nonstopmode -halt-on-error`.
4. Extract text with `pdftotext` and inspect headings, equations, tables,
   values, uncertainty, limitations, and reproduction commands.
5. Run a common-sense readback against the two-minute questions.
6. Run 14 Phase 04 focused tests, 50 lane-control tests, both mission-control
   validators, and `git diff --check`.
7. Obtain one independent read-only review of the material report/package
   before closing the pilot.

## Pre-Mortem

- The report can compile while merely restating phase logs. Defense: reject if
  a reader needs governance history to explain the mechanism or conclusion.
- The capital correlation can look causal because both implementations share a
  modern first-order approximation. Defense: state the evidence ladder and
  original-method falsifier in the body, not only a sidecar.
- The package can point to mutable files without identifying their bytes.
  Defense: manifest every required input and generated output and verify hashes.
- A polished table can hide failed numerical diagnostics. Defense: present
  determinacy, path parity, HP residual, pairing, counts, and rerun evidence
  before the scientific verdict.
- A long report can appear stronger without adding understanding. Defense:
  page count is explanatory only; every section must answer a named reader
  question.

## Forbidden Claims And Actions

- Do not edit retrieved paper, model, helper, metadata, or citation sources.
- Do not add a new model, numerical sweep, parameter tuning, source retrieval,
  package install, GPU use, paid model call, external disclosure, publication,
  commit/push, destructive action, or another lane's files.
- Do not call the result exact replication, original-method recovery, proof of
  a typo/error, final truth, universal controller success, or product readiness.
- Do not let reviewer agreement, PDF build success, or manifest integrity
  substitute for scientific argument.

## Handoff And Stop Conditions

Close Phase 05 only when the report, PDF, reproduction package, verifier,
readback, consolidated result, and independent review all pass with no material
scientific or reproducibility finding. Then close the fresh-paper pilot and
record a short failure-derived controller backlog; do not automatically enter
product-readiness hardening.

Stop for an unresolved source/result contradiction, a failed package hash or
rendered readback after focused repair, a material review blocker, concurrent
overlap in Phase 05-owned files, or any Tier C boundary.
