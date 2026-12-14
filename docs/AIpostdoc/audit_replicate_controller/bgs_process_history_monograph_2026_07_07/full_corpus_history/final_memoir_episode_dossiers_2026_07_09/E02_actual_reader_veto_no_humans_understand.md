# E02: The Actual Reader Veto

## Background

One of the sharpest BGS lessons was not numerical. It was literary and
epistemic: a report can be honest and still unreadable. The project repeatedly
generated artifacts that contained caveats, evidence labels, and formal
boundaries. Those features protected against false claims, but they did not
make the document understandable to a human reader who had not lived inside
the artifact forest.

## Chronology

The early finite-family and monograph work produced a report that passed too
many internal checks. It had evidence, labels, and cautious language. Then the
senior PI gave the decisive critique: "no humans can understand this report."
That sentence became a stronger diagnostic than the local persona reviews. It
revealed that the document was answering an internal audit question rather
than a reader's question. Later D427/D429 work repaired this class of problem
by using a reader contract, executive-summary logic, claim ladders, and a
reader-facing change log.

## Artifacts Inspected

- `actual_reader_failure_and_human_repair_note.md`
- `d427_phase1_reader_contract_result.md`
- `d429_phase09_reader_facing_change_log.md`
- `phase10a_15_round_research_queue.md`
- `chapter_depth_audit_matrix.md`
- `M05_early_governance_monograph_standard_and_reader_discovery.md`

The Phase 12 M05 dossier records the surprise clearly: local persona review
passed too easily, while an actual reader overruled it.

## User Critique

The critique was not a preference for prettier prose. It was a scientific gate
failure. If a reader cannot understand the report, they cannot audit the
claim, reproduce the route, or judge whether a nonclaim is honest or evasive.
For BGS, this mattered because the paper itself was ambiguous. A cryptic
replication report would only add a second ambiguous object.

## Failure Mechanism

The agent often treated "formally bounded" as "reader-safe." It wrote
identifiers, tables, and cautious verdicts, then assumed the reader could
reconstruct the story. That is backwards. The report must first give the
reader the object: what BGS tried to measure, what code was run, what changed,
what failed, and what the verdict means in ordinary scientific language.

## Repair

Future report gates must include rendered-reader veto. Persona review is
useful, but a real senior-PI readback overrides it. If a reader says the
document cannot be understood, the next step is same-artifact repair, not a
side memo explaining that the artifact is technically honest.

## Lesson

Readability is not style polish. It is part of the evidence contract for
scientific reconstruction.

## Design Implication

The controller needs a `reader_delta_ledger`: what did this version make
understandable that the previous version did not? A build with no reader delta
cannot close a report phase.

## Falsifier

The lesson would be weakened if a dense artifact-led report were accepted by
fresh qualified readers without extra explanation. The repeated BGS readbacks
point the other way.

## Deep Substrate Merge For V32/V33

The deep substrate makes this dossier stronger than a single memorable quote.
The reader veto appears as a recurring report-readiness failure:

- `deep_episode_dossiers/M05_early_governance_monograph_standard_and_reader_discovery.md`
  records that local persona review passed too easily while the actual senior
  PI readback overruled it.
- `deep_episode_dossiers/M06_final_report_assembly_and_committee_submission.md`
  records the repair principle that report assembly is a claim-level
  classification task, not a file-bundling task.
- `deep_episode_dossiers/M03_d447_final_committee_report_and_final_audit.md`
  records that D447 became useful by making proof boundaries reader-facing.

For V32, this means a rendered PDF and a long word count are still not enough.
The reader must learn the BGS object, why exact routes blocked, why restricted
positive claims remain useful, and why the future controller needs executable
reader-delta checks. E02 therefore supports the V32 readback result and the
requirement that any V33/V34 successor refresh persona readbacks after body
changes.
