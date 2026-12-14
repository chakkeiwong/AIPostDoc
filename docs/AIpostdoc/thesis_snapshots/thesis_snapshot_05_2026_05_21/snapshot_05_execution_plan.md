# Snapshot 05 Execution Plan

Date: 2026-05-21

## Objective-Output Contract Summary

The contracted output is a thesis-body delta: `thesis_snapshot_05.tex` and compiled PDF that
materially improve the reader-facing monograph chapters relative to v1, Snapshot 03, and Snapshot
04. The intended reader is a macro-finance reader with no pilot history. Progress is not certified
by file existence, PDF compilation, honest labels, integration ledgers, or Claude acceptance under
the wrong target.

## Candidate Action Tree

| Candidate action | Contract satisfaction | Expected body delta | Expected math delta | Expected reader value | Integration feasibility | Fake-progress risk | Verdict |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| A. Edit only Snapshot 04 prose and audits | 2 | 2 | 1 | 2 | 9 | 9 | Reject: repeats marginal reauthorship failure. |
| B. Build a fresh thesis from the SG300 synthesis packages only | 6 | 7 | 5 | 7 | 6 | 5 | Reject: risks losing prior v1/v4 substance and producing another compressed report. |
| C. Preserve Snapshot 04 as spine, disposition 200 artifacts, and integrate at least 20 selected artifacts into expanded chapters with new propositions/tables | 9 | 9 | 8 | 9 | 8 | 3 | Select. |
| D. Focus on one chapter deeply, e.g. banking only | 5 | 6 | 7 | 5 | 8 | 4 | Reject: violates category floors and monograph breadth. |

Scores are on a 1--10 scale. The selected action is C because it is the only action designed around
the objective-output contract and the N/M quantitative gates.

## Selected Action

Use `thesis_snapshot_04.tex` as the spine, preserve its already-authored chapters, and add a
substantial Snapshot 05 integration layer:

1. a new chapter explaining the research-artifact disposition method and turning selected corpus
   artifacts into thesis claims;
2. deeper banking, household, real-side, data/OBC, Dynare, and tool-design sections;
3. new proposition/negative-result statements and tables;
4. a quantitative dominance audit comparing pages, display math, propositions, tables, and
   integrated artifacts against v1, Snapshot 03, and Snapshot 04.

## Exact Source Classes To Synthesize

- SG300 synthesis packages `SYNTH_SG300_260`--`SYNTH_SG300_275`.
- SG300 node packets for banking, household, real side, OBC/data, Dynare/mod, and tool design.
- Phase 10a research dossiers and proposition packets.
- Candidate `.mod` portfolio and branch badge matrices.
- Prior thesis artifacts v1, Snapshot 03, and Snapshot 04.

## Fake-Progress Vetoes

- A ledger row does not count as integration unless the fulfillment audit names a thesis body
  location.
- An appendix table does not count unless the chapter uses it to teach a claim, proof boundary, or
  negative result.
- Claude acceptance does not override failed quantitative floors.
- Honest failure triggers repair cycles unless the declared repair budget is exhausted.

## Claude Review Prompt Target

Claude will review under `quantitative_substantive_thesis_dominance_review` and must inspect the
actual `.tex`, `.pdf`, disposition ledger, fulfillment audit, quantitative gate, reader-facing delta,
and final dominance verdict.
