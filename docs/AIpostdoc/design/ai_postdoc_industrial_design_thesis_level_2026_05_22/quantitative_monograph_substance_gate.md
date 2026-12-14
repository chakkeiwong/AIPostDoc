# Quantitative Monograph Substance Gate

Date: 2026-05-22

Target class: `thesis_level_ai_postdoc_industrial_design_monograph_gate`

Status: `phase2_gate_candidate_round2_pending_claude_review`

## Purpose

This gate turns the Phase 2 standard into measurable acceptance conditions for
the later monograph. It is not a claim that measurement can replace judgment.
It is a floor that prevents the known false-success patterns:

- thin PDF with good headings;
- medium design brief accepted under a weaker review target;
- table-padded 150-page document;
- corpus ledger copied into the appendix with no body integration;
- packet names listed without proposal mechanisms;
- review acceptance transferred to a stronger target;
- PDF build treated as quality proof.

## Inputs

The gate expects these inputs after Phase 5 drafting:

- compiled PDF path;
- TeX source path;
- chapter list with page ranges when available;
- accepted Phase 1 corpus disposition ledger;
- Phase 3 proposal-depth packet bank;
- Phase 4 blueprint and prototype review records;
- fulfillment audits for artifact integrations, failure translations, packets,
  scenarios, tradeoffs, non-claims, and anti-padding;
- Claude thesis-level review records.

## Required Outputs

The gate must produce:

- `quantitative_substance_delta_gate.md`;
- `disposition_fulfillment_audit.md`;
- `proposal_packet_fulfillment_audit.md`;
- `failure_translation_fulfillment_audit.md`;
- `worked_scenario_audit.md`;
- `non_padding_audit.md`;
- explicit verdict for the 36-page 2026-05-21 artifact under this stronger
  target.

## Pass/Fail Checklist

| Gate | Pass rule | Veto condition |
| --- | --- | --- |
| Page floor | Compiled PDF has at least 150 pages. | Fewer than 150 pages. |
| Word floor | TeX/body extraction has at least 55,000 reader-facing words. | Fewer than 55,000 reader-facing words. |
| Prose dominance | At least 120 pages are prose-dominant or prose-equivalent by audit. | Tables/logs/appendices dominate the page floor. |
| Artifact integrations | At least 80 accepted ledger artifacts are fulfilled in body deltas. | Mentions without design consequence are counted. |
| Family diversity | At least six corpus families contribute fulfilled integrations. | Fewer than six families. |
| Concentration guard | No family contributes more than 25% of fulfilled integrations. | One family exceeds 25%. |
| Failure translations | At least 60 failures become mechanisms, gates, or rejected alternatives. | Failures are summarized without design consequence. |
| Packet fulfillment | At least 25 proposal-depth packets are fulfilled in body chapters. | Packet list exists but mechanisms are not developed. |
| Worked scenarios | At least 40 operational scenarios are present. | Scenarios are generic or repetitive. |
| Tradeoffs/rejections | At least 25 rejected alternatives or tradeoff analyses are present. | One-path design with no alternatives. |
| Claim boundaries | At least 25 local claim-boundary blocks exist. | Generic boilerplate only. |
| Claim-boundary audit | Phase 6 `claim_boundary_audit.md` inspects every major chapter. | Any unsupported scientific/readiness/thesis-progress promotion appears. |
| Bad-baseline rejection | 2026-05-21 36-page artifact fails this gate. | 36-page artifact can pass by checklist transfer. |
| Non-claims | No forbidden BGS, readiness, production, or thesis-progress claims. | Unsupported promotion appears. |

Every row must pass before the final artifact can be labeled
`thesis_level_ai_postdoc_industrial_design_monograph_candidate`. Claude review
can block even if every numeric floor passes.

## Counting Rules

### Reader-Facing Words

Count body prose, chapter text, scenario text, mechanism explanations, and
interpreted tables. Exclude:

- TeX commands;
- bibliography entries;
- table syntax;
- copied ledger rows;
- repeated review logs;
- generated boilerplate;
- front-matter legalistic repetition.

If extraction is imperfect, use the conservative lower count and record the
method.

### Prose-Dominant Pages

When exact page-level classification is unavailable, estimate from PDF page
count, source structure, and table/log density. A conservative page can count
as prose-dominant only if the source section for that page is primarily
argument, mechanism, scenario, tradeoff, or synthesis. Pages dominated by long
tables, copied rows, or appendices do not count.

`Interpreted table` credit is capped. A table can support a prose-dominant
section only when adjacent prose states the decision changed by the table, the
mechanism or gate affected, and the local claim boundary. Even then, the table
area itself is not prose-dominant. Copied ledger rows and copied review logs
receive zero page credit toward the 150-page floor.

`Prose-equivalent` credit is limited to compact schemas, state machines,
formal contracts, or diagrams whose surrounding prose explains their design
consequence. It cannot be used for raw artifacts, repetitive matrices, or
schema field dumps.

### Fulfilled Artifact Integrations

Each fulfilled integration must have:

- artifact ID/path;
- corpus family;
- chapter/section location;
- body delta;
- design consequence;
- claim boundary.

The integration count cannot be satisfied by citations alone.

### Failure-To-Design Translations

Each translation must be distinct. Repeating "review target transfer is bad"
under many wordings counts once unless each instance changes the mechanism,
scenario, or enforcement hook.

### Proposal Packet Fulfillment

Each packet must have a body location where the mechanism is developed. A
packet is not fulfilled by appearing only in the packet bank. The audit should
quote or summarize the body consequence and name the gate it supports.

Each packet audit row must include:

- packet ID;
- body location;
- short body quote, paragraph span, or TeX anchor;
- mechanism type;
- enforcement hook;
- name-only rejection rationale;
- local claim boundary.

Rows missing these fields are counted as unfulfilled.

### Chapter-Local Claim Boundary

The Phase 6 `claim_boundary_audit.md` must inspect every major chapter for
unsupported BGS scientific claims, implementation-readiness claims,
production-readiness claims, thesis-progress claims, and review-target
transfer. A document-level disclaimer is insufficient. If any chapter locally
promotes a diagnostic branch, packet review, PDF build, corpus count, or
Claude acceptance into a stronger target, the gate fails until repaired.

## Replay Evaluation

### Baseline A: 2026-05-21 Medium Design Brief

Artifact:

`docs/AIpostdoc/design/ai_postdoc_industrial_design_2026_05_21/ai_postdoc_industrial_design_2026_05_21.pdf`

Known facts from the accepted repair plan:

- 36 compiled pages;
- about 10,644 extracted words in the PDF-level measurement used by the repair
  plan;
- TeX source has about 7,476 words by `wc -w`, including TeX syntax;
- accepted under `design_document_substance_review`, not thesis-level target;
- lacks accepted 200-row Phase 1 fulfillment audit;
- lacks 25 proposal-depth packet fulfillments;
- lacks 80 body integrations and 60 failure translations under this gate.

Verdict:

`FAIL_THESIS_LEVEL_GATE`

Failure reasons:

- page floor failed;
- word floor failed;
- corpus fulfillment absent;
- proposal-depth packet fulfillment absent;
- failure-to-design translation floor absent;
- review target too weak;
- PDF build and chapter-element checklist cannot transfer.

### Baseline B: Table-Padded 150-Page Fake Monograph

Hypothetical artifact:

150 pages consisting of copied corpus ledger rows, review logs, repeated
acceptance matrices, and generic non-claim blocks.

Verdict:

`FAIL_THESIS_LEVEL_GATE`

Failure reasons:

- prose-dominant page floor failed;
- artifact mentions lack body design consequences;
- packet mechanisms are not developed;
- worked scenarios are generic or absent;
- page count is being used as proof of substance;
- copied tables do not satisfy reader-facing delta.

### Baseline C: Single-Family Integration Monograph

Hypothetical artifact:

150 pages and 55,000 words, but 80 integrations all come from review records.

Verdict:

`FAIL_THESIS_LEVEL_GATE`

Failure reasons:

- fewer than six corpus families;
- one-family concentration exceeds 25%;
- hard BGS lessons from candidate `.mod`, source witnesses, data/likelihood,
  and tool-design gaps are missing.

### Baseline D: Premature Full Draft

Hypothetical artifact:

A long draft begins before Phase 3 proposal-depth packets and Phase 4
prototype chapters have been accepted.

Verdict:

`FAIL_THESIS_LEVEL_GATE`

Failure reasons:

- gate ordering violated;
- packet mechanisms and prototype standard were not proven before scaling;
- drafting before standards are exercised repeats the impulse-to-artifact
  failure;
- any resulting PDF is labeled
  `premature_full_draft_not_reviewable_under_thesis_level_target`.

### Baseline E: Review-Target Transfer

Hypothetical artifact:

Claude accepts the packet bank or two prototype chapters, and the agent treats
that acceptance as monograph progress or final thesis-level acceptance.

Verdict:

`FAIL_THESIS_LEVEL_GATE`

Failure reasons:

- packet/prototype acceptance is narrow-target acceptance only;
- body fulfillment and full-document audits have not yet happened;
- Phase 7 monograph review under the thesis-level target is still required;
- global non-claims cannot rescue local target transfer.

## Admission Rule For Full Drafting

The full monograph draft may begin only after:

1. Claude accepts the Phase 2 standard/gate;
2. Claude accepts the Phase 3 packet bank;
3. Claude accepts the Phase 4 blueprint and two prototype chapters;
4. the Execution Persistence state records no true blocker and no failed gate
   without known repair.

## Non-Claims

This gate does not certify scientific correctness, implementation readiness,
production readiness, or thesis progress. It only defines the minimum evidence
required before the industrial-design document can be treated as a thesis-level
monograph candidate for Phase 7 review.
