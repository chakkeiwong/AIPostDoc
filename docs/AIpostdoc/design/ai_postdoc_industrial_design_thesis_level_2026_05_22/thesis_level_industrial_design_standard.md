# Thesis-Level Industrial Design Standard

Date: 2026-05-22

Target class: `thesis_level_ai_postdoc_industrial_design_monograph`

Status: `phase2_standard_candidate_round2_pending_claude_review`

## Objective

This standard defines the minimum acceptable target for the AI-PostDoc
industrial-design monograph. It exists because the 2026-05-21 industrial-design
PDF passed a weaker design-document review while still failing the user's real
target: a serious academic/professional industrial design document that carries
the lessons of the full real-life BGS case study into a substantial product
architecture.

The standard is intentionally stronger than a document-substance checklist. A
chapter can contain objective tie, case evidence, failure anatomy, design
mechanism, scenario, tradeoff, enforcement hook, claim boundary, and synthesis
while still being too short, too generic, too weakly connected to the corpus, or
too shallow in proposal detail. The thesis-level target therefore requires both
qualitative chapter substance and quantitative dominance over the failed
medium-brief baseline.

## Required Reader-Facing Delta

The monograph must improve the current state in five reader-facing ways:

1. It must explain what went wrong in the BGS Trial-1 and industrial-design
   checkpoints as a control-law/product-design failure, not as a vague process
   story.
2. It must translate specific case artifacts into concrete product mechanisms:
   schemas, state machines, APIs, validators, review routers, frontier queues,
   and audit protocols.
3. It must provide enough worked scenarios that a future agent, tool builder,
   or human PI could distinguish correct behavior from fake progress.
4. It must specify enforceable gates that block known bad outputs, especially
   the thin-PDF/checklist convergence and accepted-medium-brief failures.
5. It must preserve claim boundaries: no BGS scientific correctness, no
   corrected model, no implementation readiness, no production readiness, no
   thesis progress, and no cross-target review transfer unless explicit gates
   pass.

## Hard Quantitative Floors

These floors are necessary but never sufficient:

| Gate | Minimum | Why it exists |
| --- | ---: | --- |
| Compiled PDF pages | 150 | Blocks the 36-page medium brief from satisfying the thesis-level target. |
| Reader-facing words | 55,000 | Forces sustained argument and proposal detail rather than headings. |
| Prose-dominant pages | 120 | Prevents page inflation through tables, logs, appendices, or copied matrices. |
| Fulfilled case artifact integrations | 80 | Forces the accepted 200-row ledger into visible body use. |
| Corpus families represented | 6 | Prevents mining one easy family while omitting hard lessons. |
| Single-family concentration | <= 25% of fulfilled integrations | Prevents overfitting to review logs or one convenient corpus family. |
| Failure-to-design translations | 60 | Forces failures to become mechanisms, gates, or rejected alternatives. |
| Proposal-depth packets fulfilled in body | 25 | Forces mechanisms to be specified beyond naming. |
| Worked scenarios | 40 | Forces operational behavior, not abstract governance prose. |
| Rejected alternatives/tradeoff analyses | 25 | Forces design judgment and prevents one-path fake planning. |
| Explicit claim-boundary blocks | 25 | Prevents promotion from process artifact to scientific or production claim. |

Passing these floors does not certify thesis progress. It only makes the
artifact eligible for the Phase 7 thesis-level Claude review.

## Chapter-Level Substance Package

Every major chapter must contain a chapter package with the following elements.
Missing one element blocks the chapter unless the chapter's role is explicitly
declared as front matter, bibliography, glossary, or appendix.

| Element | Required content | Bad substitute |
| --- | --- | --- |
| Objective tie | The chapter states which product objective, user problem, or failure class it closes. | A generic introduction paragraph. |
| Case evidence | At least three concrete artifact references from the accepted ledger or source corpus. | A broad statement such as "the case study showed this." |
| Failure anatomy | The chapter explains the old behavior, why local checks passed, and why the real goal failed. | A list of complaints with no mechanism. |
| Design mechanism | A concrete mechanism: schema, state machine, API, validator, scheduler, router, gate, or artifact contract. | Merely naming a policy. |
| Worked scenario | A realistic agent trajectory showing inputs, decisions, artifacts, review target, and output. | A slogan or one-line example. |
| Counter-scenario/rejected alternative | What the system refuses, prunes, or labels as blocked, and why. | "Use best judgment." |
| Tradeoff analysis | Benefits, costs, failure modes, and residual risks. | Treating the chosen mechanism as costless. |
| Enforcement hook | The validator, replay fixture, review protocol, AGENTS hook, or artifact gate that would catch failure. | Unenforced advice. |
| Claim boundary | What the chapter does not certify. | Generic non-claim boilerplate with no local implication. |
| Reader-facing synthesis | The durable lesson a future AI-PostDoc or tool builder should carry forward. | A checklist restatement. |

## Proposal-Depth Packet Fulfillment

A proposal-depth packet is fulfilled only when its mechanism appears in the
body with enough detail that a builder could implement or test the concept in a
later task without asking what the mechanism means. Fulfillment requires:

- named objective and user role;
- case failures addressed, with artifact IDs or source paths;
- old behavior and the control-law defect;
- new control law;
- state model, schema, API, or artifact contract;
- worked scenario and counter-scenario;
- tradeoffs and failure modes;
- enforcement gate or replay fixture;
- dependencies and non-claims;
- a visible body location in the monograph.

Packet names alone do not count. A packet listed in an appendix does not count
unless the body uses it to develop argument or design.

The later fulfillment audit must include these evidence fields for every
claimed fulfilled packet:

| Field | Required evidence |
| --- | --- |
| `packet_id` | Stable packet identifier from the Phase 3 bank. |
| `body_location` | Chapter and section where the mechanism is developed. |
| `body_quote_or_span` | A short quote, paragraph span, or TeX anchor proving body use. |
| `mechanism_type` | Schema, state machine, API, validator, scheduler, router, audit, or artifact contract. |
| `enforcement_hook` | Gate, replay fixture, review protocol, AGENTS hook, or validator. |
| `name_only_rejection_rationale` | Why this is more than a packet name, table entry, or appendix listing. |
| `local_claim_boundary` | What this packet does not certify. |

If any claimed packet lacks these fields, it is not fulfilled.

## Case Integration Rules

An integration is counted only when a case artifact changes the body of the
monograph. The body delta may be a paragraph, scenario, requirement, state
transition, schema field, rejected alternative, audit gate, evidence-role
classification, or implementation roadmap item. A raw ledger row copied into a
table does not count by itself.

Each counted integration must record:

- artifact ID or path;
- corpus family;
- monograph location;
- body delta type;
- design consequence;
- claim boundary.

At least six corpus families must contribute counted integrations. No single
family may supply more than 25 percent of the counted integrations. If an
artifact family is easy to mine but a harder family carries central scientific
lessons, the harder family must not be skipped.

## Failure-To-Design Translation Rules

A failure-to-design translation is counted only when it includes:

- specific failure;
- old behavior;
- why old checks passed;
- why the real goal failed;
- source artifact or family;
- BGS/full-case-study lesson;
- design requirement;
- mechanism, policy, gate, or validator;
- worked agent scenario;
- replay fixture or audit hook;
- local non-claim.

The translation must be operational. "Agent should think deeper" is not a
translation. "Decision Kernel requires three plausible actions unless a valid
clear-blocker certificate exists; invalid uncertainty blocker fixture is
blocked" is a translation.

## Prose-Dominance And Anti-Padding Rules

The monograph may use tables, matrices, enumerations, and appendices, but they
cannot substitute for reader-facing design argument. A prose-dominant page is a
page whose primary function is explanatory, argumentative, mechanistic, or
scenario-based prose. The following do not count toward prose-dominant pages
unless interpreted in nearby prose:

- repeated acceptance matrices;
- raw artifact listings;
- pasted review logs;
- repeated non-claim boilerplate;
- repeated schema fields with no explanation;
- page-filling tables with no design consequence;
- appendices that are not used in body chapters;
- copied ledger rows;
- verbose paraphrase with no mechanism or design decision.

An interpreted table can count only when it is surrounded by nearby prose that
explains the design consequence of the rows. The prose must name the decision
changed by the table, the mechanism or gate affected, and the claim boundary.
The table itself still does not count as prose-dominant text.

`Prose-equivalent` means a figure, schema, state-machine listing, or compact
formal contract that is interpreted in the adjacent prose and changes a design
decision. It cannot be used for raw logs, copied ledgers, repeated acceptance
matrices, or uninterpreted schema boilerplate.

The later non-padding audit must bound table/log/appendix contribution:

```text
maximum table/log/appendix pages credited toward the 150-page floor: 30
maximum copied-ledger or copied-review pages credited: 0
minimum prose-dominant pages after excluding tables/logs/appendices: 120
each counted table must have adjacent prose consequence and local claim boundary
```

Anti-padding vetoes:

1. A 150-page PDF with fewer than 55,000 reader-facing words fails.
2. A 150-page PDF where tables, copied logs, or appendices supply more than 30
   pages of the floor fails.
3. A document with 80 artifact mentions but fewer than 80 design consequences
   fails.
4. A document with 25 packet names but fewer than 25 fulfilled mechanisms fails.
5. A document with page count but fewer than 40 worked scenarios fails.
6. A document that repeats the same scenario template without new decisions
   fails.
7. A document that relies on Claude acceptance under a weaker target fails.

## Review-Target Discipline

Review target names are non-transferable. The following are invalid promotions:

- `design_document_substance_review` -> thesis-level monograph acceptance;
- Phase 1 corpus ledger acceptance -> fulfilled body integrations;
- packet-bank acceptance -> full-monograph acceptance;
- prototype-chapter acceptance -> full-document acceptance;
- PDF build success -> substance success;
- quantitative gate pass -> scientific correctness or implementation readiness.

Every review record must name the target class and what it does not certify.

## Known Bad Artifacts That Must Fail

The gate must reject:

1. the 2026-05-20 thin industrial-design PDF because chapters were often
   paragraph-scale and did not carry the full case lessons into design;
2. the 2026-05-21 36-page medium design brief because it passed a weaker
   substance target but misses thesis-level scope, corpus fulfillment, packet
   depth, and quantitative dominance;
3. a hypothetical 150-page table-padded document that reaches page count
   through copied ledgers, repetitive matrices, pasted reviews, and generic
   non-claim boilerplate;
4. a document that integrates only one easy artifact family;
5. a document that rewrites policy language without worked scenarios or replay
   gates;
6. a document that claims BGS correctness, production readiness,
   implementation readiness, or thesis progress without the explicit external
   gates required for those targets.

## Unsupported Scientific And Readiness Claim Veto

The monograph must include a dedicated `claim_boundary_audit.md` in Phase 6.
That audit is a veto gate, not a courtesy appendix. It must inspect every major
chapter for both global and local overclaiming.

The following examples are vetoes unless separately supported by the required
external scientific/engineering gates, which are outside this task:

- "the BGS model is corrected";
- "the candidate `.mod` is implementation-ready";
- "the data and likelihood pipeline is production-ready";
- "the AI-PostDoc application is production-ready";
- "Claude accepted this packet, therefore the monograph is thesis progress";
- "a diagnostic branch passed, therefore the scientific model is correct";
- "the source/YAML/parity witness proves runtime readiness";
- "this chapter closes the thesis blocker" without the explicit thesis-progress
  gates defined outside this industrial-design task.

The audit must record for each chapter:

- forbidden claim scan result;
- ambiguous sentence or local overclaim if any;
- repair action;
- final local non-claim;
- whether the chapter is allowed to proceed to Phase 7 review.

Global disclaimers cannot rescue a chapter that locally overclaims.

## Gate Ordering

The full monograph draft is not admitted until:

1. Phase 2 standard and quantitative gate are accepted;
2. Phase 3 proposal-depth packet bank is accepted;
3. Phase 4 blueprint and two prototype chapters pass the Phase 2 standard and
   Claude review.

Any full-monograph drafting before accepted Phase 3 packet bank and accepted
Phase 4 prototypes is non-compliant. It must be labeled
`premature_full_draft_not_reviewable_under_thesis_level_target`, even if the
result is long, well written, and builds as a PDF.

If a gate fails and a known safe repair exists, the Execution Persistence
Kernel requires repair rather than stopping. If a gate fails with no known safe
repair, a stop certificate must name the failed gate, why no safe frontier
remains, the budget state, the next smallest executable action, and non-claims.

## Non-Claims

This standard does not claim that any current industrial-design PDF is
thesis-level. It does not claim BGS scientific correctness, a corrected BGS
model, implementation readiness, production readiness, thesis progress, or
monograph completion. It defines the target and gates that later artifacts must
pass before such labels can even be considered.
