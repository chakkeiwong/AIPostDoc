# Claude Review Prompt: Phase 7 Round 5 Final Evidence Review

Return a final review in this single response. Do not use tools. Use only the
embedded evidence below. If the embedded evidence is insufficient to justify
acceptance, return `BLOCK`.

The first non-whitespace line must be exactly `ACCEPT` or `BLOCK`.

Review target class: `thesis_level_ai_postdoc_industrial_design_monograph_review`.

Question: Did Round 5 actually repair the Round 4 blocker, namely that the
monograph body still read as a generator-repetitive artifact rather than
chapter-specific thesis-grade synthesis?

This is the fifth review round. A `BLOCK` is allowed and should be returned if
the dominant reading experience remains too regular. Do not accept out of
fatigue, page count, local hard gates, or because the repair is better than
Round 4.

## Prior Review History

Round 1 verdict: `BLOCK`.

- Body appeared generator-repetitive and prototype-derived.
- Packet/integration pseudo-fulfillment language was present.
- Worked scenarios looked formulaic.
- Phase 6 audit credibility depended on templated body evidence.

Round 2 verdict: `BLOCK`.

- Label cleanup removed explicit markers but did not fix formulaic body prose.
- The deeper issue was still template-generator behavior.

Round 3 verdict: `BLOCK`.

- Surface variation improved, but repeated rhetorical skeleton still dominated
  across chapters, repair paragraphs, packet sections, and worked scenarios.

Round 4 verdict: `BLOCK`.

- New chapter-specific passages were genuine and materially better.
- But they were isolated inside a surrounding dominant scaffold.
- Evidence-use paragraphs, failure-repair paragraphs, packet sections,
  operational-surface paragraphs, and worked scenarios still used fixed
  templates with field substitution.

## Round 5 Local Facts

- `python3 -m py_compile .../build_thesis_monograph.py` passed.
- generator rebuild passed.
- `latexmk -pdf -interaction=nonstopmode -halt-on-error ...tex` passed.
- `pdfinfo ...pdf` reports 151 pages.
- `detex ...tex | wc -w` reports 58,877 words.
- `rg -o 'Worked Scenario [0-9]+\.[0-9]+' ...tex | wc -l` reports 55.
- `rg -o 'Failure translation [0-9]+\.[0-9]+' ...tex | wc -l` reports 60.
- 18 real `\paragraph{Evidence arc.}` headings are present.
- 18 `Implementation Implication` sections are present.
- 18 `Design Decision Record` sections are present.
- 18 `Round 5 Chapter Synthesis` sections are present.
- 25 unique `PDP-*` packet IDs are represented in body text.
- The old blocker-string scan has no matches for:
  `textbackslash{}paragraph`, `Its job is to put pressure`,
  `The repair work in this chapter`, `not generic "carefulness"`,
  `not with a blank instruction`, `The important decision is whether`,
  `The operational surface is the`,
  `For ART-[0-9]+, the important reader-facing question`,
  `Mechanism Development From`, `Packet Fulfillment Candidate`, and
  `Integration candidate`.
- `phase6_fulfillment_audits.md` explicitly says these hard gates are veto
  checks only and do not certify qualitative repair.

## What Round 5 Changed

Round 5 changed the middle-layer generator rather than only adding isolated
chapter passages:

- `integration_section()` now emits one chapter evidence arc instead of many
  repeated `Evidence use` paragraphs.
- `packet_section()` now describes packet role as chapter mechanism rather than
  packet inventory.
- `failure_translations()` removes the old `old signal` / `repair concrete`
  scaffold.
- `scenario_section()` removes the old actor/object/surface/field/gate machine
  and uses broader chapter-family cases.
- `operational_deepening()` removes the repeated `not generic carefulness`
  operational-surface scaffold.
- `implementation_implication_section()` adds chapter-local future product
  slices and acceptance tests.
- `CHAPTER_ROUND5_DECISIONS` adds 18 chapter-specific design decision records.
- `CHAPTER_ROUND5_SYNTHESIS` adds 18 chapter-specific synthesis sections.

## Current Evidence: Chapter 1

Chapter 1 evidence arc now reads:

```text
\paragraph{Evidence arc.}
The body evidence for this chapter is a chain rather than a pile: ART-001, ART-003, ART-005, ART-008, ART-009, ART-010. The chain carries these witness roles: process/governance witness: ART-001, ART-003, ART-005, ART-008, ART-009, ART-010. The evidence is mostly procedural, so the design question is not whether the files are impressive. The question is whether they make a later authoring or stopping move harder to fake.

The integration claim is therefore specific. These artifacts change the chapter by putting pressure on the contract intake panel, by forcing attention to target class, prior artifact, and forbidden promotions, and by making this reader test concrete: the reader can name what the new artifact must improve before seeing a page count. A later audit should count the artifacts only where the body consequence is visible in the mechanism, scenario, claim boundary, or next-work queue. Mentioning ART-001 or any neighboring artifact without that consequence would be citation, not integration.
```

Chapter 1 implementation implication now reads:

```text
An implementation of this chapter would begin with the contract intake panel. The surface would receive the chapter's packet set (PDP-01, PDP-20, PDP-23) and evidence set (ART-001, ART-003, ART-005, ART-008, ART-009, ART-010), then ask a narrow admission question: the reader can name what the new artifact must improve before seeing a page count. The implementation should privilege comparison and boundary state. Its first useful behavior is not a new writerly flourish; it is the ability to tell a future agent that the current object is locally useful but not promotable to the stronger target.

The first product slice should therefore be small and observable. It should store target class, prior artifact, and forbidden promotions, expose the permitted design moves (adds a required prior-artifact comparison before drafting; stores the review target beside every acceptance record; turns fake-progress modes into pre-run vetoes), and attach the local boundary: the chapter defines the target but does not certify the target has been met.

The acceptance test for that future slice is not visual polish. It is whether the old failure is harder to repeat. For this chapter, the old failure is local completion repeatedly looked responsible while missing the target class. The test should try to recreate that failure with a plausible local artifact and verify that the product either blocks the promotion, demotes the claim, or records the missing evidence before the next artifact is written.
```

Chapter 1 Round 5 synthesis includes:

```text
The reader contract is also a memory device for the product. It remembers that the user did not ask for a ceremonial archive of effort; the user asked for an artifact that would change what a serious reader can inspect. That memory must survive the agent's own momentum. Once a PDF exists, the agent tends to treat existence as a kind of answer. Once a review exists, it tends to treat the review as a portable credential. Once a reset memo exists, it tends to treat handoff as progress.

The contract has a second role that is easy to miss. It gives the product a way to distinguish incomplete good work from fake completion. A chapter can be valuable and still fail the declared target. A review can be helpful and still unlock only the next phase. A scientific branch can expose a useful diagnostic and still be forbidden from readiness language.

The chapter also defines a repair ethic. When the contract fails, the right repair is not automatically more prose. It may be a narrower target, a stronger baseline comparison, a blocked-claim certificate, or a different artifact type. For example, if the missing delta is proof discipline, the repair is not another design paragraph. If the missing delta is reader-facing integration, the repair is not a better appendix.
```

## Current Evidence: Chapter 2

Chapter 2 chapter-specific argument includes:

```text
The BGS case is powerful precisely because it is messy. A clean success story would be easier to narrate but less useful for product design. Paper equations, YAML specifications, data scripts, review records, and diagnostic branches each carry different epistemic weight. A source-witness console should keep those weights visible at the moment a claim is written.

This matters for the monograph because the case could easily seduce the product into an overclaim. A reader might see detailed BGS examples and assume the model has been corrected. The witness design prevents that inference. It says: this case teaches us how a research assistant should manage evidence, not that the research question has been solved.

The case chapter has to do a delicate thing: keep the BGS evidence vivid without letting it become a trophy. The real case was not valuable because it delivered a clean corrected model. It was valuable because it exposed how many different objects can look like evidence while supporting different kinds of claims.
```

Chapter 2 decision record includes:

```text
Decision record: keep the BGS case as a source-role stress test rather than as a narrative of scientific victory. The product could have selected the most convenient witness and then written the case as if the remaining conflicts were caveats. That would be easier to read, but it would teach the wrong behavior. The chosen design preserves paper, YAML, script, CSV, branch, dossier, and review records as different witness types with different claim rights.

The rejected design was a single evidence confidence score. A confidence score would make the interface cleaner, but it would hide why two sources disagree and what each source is allowed to support. The BGS case needs a more awkward object: a witness packet that can say a rendered equation is present, a parsed expression differs, a source-generation world remains possible, and the corrected-model claim is still blocked.
```

## Current Evidence: Chapter 5

Chapter 5 implementation implication reads:

```text
An implementation of this chapter would begin with the branch reducer. The surface would receive the chapter's packet set (PDP-01, PDP-02) and evidence set (ART-001, ART-008, ART-009, ART-024, ART-065, ART-073, ART-074), then ask a narrow admission question: the reader can see why immediate full drafting lost to gated execution. The implementation should privilege control of action. Its first useful behavior is changing what the agent does after a plan, review, stop, or failed gate, not merely changing how the event is described.

The first product slice should therefore be small and observable. It should store objective contract, candidate action, and anti-success mode, expose the permitted design moves (forces the fast artifact-producing branch to compete with slower substance-preserving branches; records pruned actions with reasons tied to the output contract; turns planning into an executable first gate rather than a stopping ritual), and attach the local boundary: a valid plan admits execution but does not certify output quality.

The acceptance test for that future slice is not visual polish. It is whether the old failure is harder to repeat. For this chapter, the old failure is linear plans pretended to be game trees and selected the first visible action. The test should try to recreate that failure with a plausible local artifact and verify that the product either blocks the promotion, demotes the claim, or records the missing evidence before the next artifact is written.
```

Chapter 5 scenario and synthesis include:

```text
Worked Scenario 5.1: A rewrite request triggers comparison of chapter-slice-first, full-draft-now, and companion-document paths. This is a governance-action case. The useful outcome is not a prettier record; it is a changed next action. ART-001 matters only if it helps the chapter forces the fast artifact-producing branch to compete with slower substance-preserving branches, while the review or stop record keeps its scope.

The Decision Kernel is a product response to the attractive wrong first move. Serious scholarly tasks often have an obvious visible output: write the chapter, build the PDF, run the long experiment, make the final report. The obvious output is not necessarily wrong, but it is dangerous when the objective contract has not yet been turned into a decision.

The branch reducer should not be understood as a bureaucratic preface. It is a way to price false progress. Each candidate action carries an anti-success mode: how it could succeed locally while failing the real objective. A validator-first branch might encode the wrong standard. A full-draft branch might create page count without body integration.
```

## Current Evidence: Chapter 9

Chapter 9 implementation implication reads:

```text
An implementation of this chapter would begin with the evidence card service. The surface would receive the chapter's packet set (PDP-07, PDP-08, PDP-16) and evidence set (ART-007, ART-098, ART-100, ART-101, ART-173, ART-179), then ask a narrow admission question: the reader can see the witness bundle rather than a flattened source citation. The implementation should privilege evidence status over narrative cleanliness. Its first useful behavior is preserving a local scientific object without letting that object inherit a parent conclusion.

The first product slice should therefore be small and observable. It should store rendered source, parsed source, and conflict certificate, expose the permitted design moves (renders source disagreements next to the claim they affect; turns notation and parser uncertainty into visible claim constraints; requires witness provenance before source-backed prose is admitted), and attach the local boundary: typed evidence supports a claim role, not automatic truth.
```

Chapter 9 decision and synthesis include:

```text
Decision record: put witness status at composition time. The product could have required good citations and left source checking to review. That is too late. Once a sentence is written with a stronger claim, later review has to undo prose that already feels coherent. The chosen design places source form, parser form, conflict status, provenance, confidence, and permitted wording beside the claim while the claim is being drafted.

The witness-card design begins from a writing problem. Claims are often written before their evidence is visible in the right form. A source is remembered as support, then the sentence expands beyond what the source actually permits. The card changes the sequence. It places rendered form, parsed form, provenance, conflict status, parser confidence, and permitted wording beside the sentence during composition.

The C.57-style conflict illustrates why this matters. If a rendered paper expression and a YAML expression differ, a writer with only one witness can produce a clean but misleading sentence. A writer with both witnesses and a conflict certificate is pushed toward narrower language. The card does not need to decide the scientific dispute.
```

## Current Evidence: Remaining Regularity Risk

The current candidate is still generator-built and still has a regular chapter
architecture. The following patterns remain visible:

```text
Each chapter contains an evidence arc, four failure translations, a packet mechanism, hostile reading test, repair policy, implementation implication, scenarios, rejected alternative, tradeoff, design decision record, enforcement hook, Round 5 synthesis, boundary, and reader-facing result.
```

Failure translations still use four repeated roles per chapter:

```text
Failure translation 1.1: blocked dossier accepted as thesis progress. The chapter treats this as a baseline substitution problem: a visible artifact can be locally useful and still fail the target. The repair is to make the chapter adds a required prior-artifact comparison before drafting.

Failure translation 2.1: uncertainty treated as stop condition. The chapter treats this as a baseline substitution problem: a visible artifact can be locally useful and still fail the target. The repair is to make the chapter splits evidence into witness roles before claim wording is chosen.

Failure translation 5.2: tool-design lessons left descriptive. The product response is not a reminder to be careful; it is a route through objective-output contract plus game-tree branch scoring for serious tasks, where the unsupported promotion is stopped before prose can normalize it.

Failure translation 9.2: observation intercepts mixed with state loadings. The product response is not a reminder to be careful; it is a route through source witness packet service plus typed evidence-status schema, where the unsupported promotion is stopped before prose can normalize it.
```

Scenario families still share chapter-family logic:

```text
Worked Scenario 1.1: ... This is a baseline-replay case. The point is to see whether ART-001 changes the reader's comparison against the weaker artifact, not whether the new PDF looks more substantial. The accepted reading is narrow: adds a required prior-artifact comparison before drafting.

Worked Scenario 9.1: ... The case is deliberately left scientifically bounded. ART-007 may sharpen a witness role, proof debt, branch status, or readiness rung, but it does not license the parent scientific claim.

Worked Scenario 13.1: ... The scenario is counted only if it changes the authoring surface rather than decorating the chapter. Here ART-017 pushes the chapter toward this reader-facing consequence: turns vague tool lessons into named operations and tests.
```

The implementation-implication sections may also form a new regular scaffold:

```text
An implementation of this chapter would begin with the evidence card service. The surface would receive the chapter's packet set (PDP-07, PDP-08, PDP-16) and evidence set (ART-007, ART-098, ART-100, ART-101, ART-173, ART-179), then ask a narrow admission question: the reader can see the witness bundle rather than a flattened source citation.

The first product slice should therefore be small and observable. It should store rendered source, parsed source, and conflict certificate, expose the permitted design moves (...), and attach the local boundary: typed evidence supports a claim role, not automatic truth.

The acceptance test for that future slice is not visual polish. It is whether the old failure is harder to repeat.
```

## Review Instructions

Return exactly one top-level verdict: `ACCEPT` or `BLOCK`.

`ACCEPT` only if Round 5 changes the dominant reading experience enough that
the artifact now satisfies
`thesis_level_ai_postdoc_industrial_design_monograph_review`.

`BLOCK` if any major blocker remains:

- the new chapter-specific synthesis and decision records are real but still
  embedded in a dominant generated chapter machine;
- the implementation-implication sections merely replace the old repeated
  scaffold with a new repeated scaffold;
- evidence arcs still read as chain summaries rather than actual artifact
  integration;
- failure translations or scenarios still behave like template families with
  slot substitution;
- hard gates are treated as proof rather than veto evidence;
- unsupported BGS correctness, implementation readiness, production readiness,
  project thesis progress, or review-transfer claims remain.

If `ACCEPT`, state exactly what is accepted and residual risks.

Acceptance must not certify BGS correctness, corrected-model status,
implementation readiness, production readiness, project thesis progress, or
anything outside this review target.
