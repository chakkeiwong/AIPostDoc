# Generic Hierarchical Scholarly Authoring Program

Date: 2026-07-23
Status: SKEPTICAL_PREFLIGHT_PASSED_EXECUTION_REVIEWED_AND_REPAIRED

## Product Objective

Improve AI Junior PI's reusable long-document writing behavior. The current
industry-DSGE dossier is a regression fixture only. No rule, template,
classifier, or source-specific exception may mention industries, DSGE, fiscal
procurement, or any current source title.

The program must address the actual gaps:

- flat exhaustive ledgers encourage boilerplate at every heading;
- structural coverage can be mistaken for semantic understanding;
- local section repairs can leave Parts and the document spine unchanged;
- equation inventory is not equation exposition;
- dense technical inventories can interrupt the teaching path;
- independent-reader and PI boundaries must remain explicit.

It must make progress toward a better artifact, not merely add governance.

## Design Principles

1. **Hierarchy before forms.** The document is represented as a tree:
   document -> Parts/chapters -> argument sections -> support sections ->
   equations. Every node is covered, but detailed semantic obligations are
   concentrated at argument-bearing nodes.
2. **Rollup, not duplication.** A support heading inherits its parent argument
   contract and records only its local role, evidence anchor, and unresolved
   question. It must not repeat the full Part-level form.
3. **Artifact delta is mandatory.** A successful execution must change the
   reader-facing TeX/PDF or produce an explicit no-delta failure. Ledgers alone
   are not progress.
4. **Evidence quality is a veto, not a score.** Reject placeholders,
   title-substitution sentences, unsupported pass/fail labels, and excessive
   duplicated evidence. Do not calculate a readability score.
5. **Genericity is testable.** The program source and tests must contain no
   current-topic vocabulary or section-name assumptions.
6. **Human boundaries remain.** The program can establish current process
   evidence; it cannot certify readability, mathematical truth, source truth,
   independent-reader acceptance, or PI acceptance.

## Program Surface

Implement one reusable command-line program:

`scripts/scholarly_hierarchical_readability.py`

Commands:

- `init --tex FILE --pdf FILE --output MANIFEST`
  - reuse the existing structural parser;
  - emit a hierarchy with stable IDs, parent/child links, page spans,
    displayed-equation links, and a generic node class;
  - classify nodes as `document`, `part`, `argument_section`,
    `support_section`, or `equation`;
  - classification is a structural starting point, never a prose verdict.
- `validate --manifest MANIFEST`
  - require a document contract;
  - require one substantive spine judgment per Part and argument section;
  - require one compact rollup judgment per support section;
  - require every equation to be classified and every mechanism-bearing equation
    to satisfy the exposition rubric;
  - require exact TeX/PDF hashes and current rendered evidence;
  - require Part, cumulative, and document regressions;
  - require independent-reader/PI evidence only for those claim scopes.
- `brief --manifest MANIFEST --output FILE`
  - emit an authoring brief that lists the ordered frontier, unresolved
    semantic obligations, density candidates, and missing artifact deltas;
  - this is a navigation aid, not a completion certificate.

No command edits TeX automatically. Automatic prose generation would turn the
program into a topic-shaped template and would create false confidence. The
regression execution uses the brief to make a bounded, content-preserving
reader-facing repair, then validates the resulting candidate.

## Generic Contract

### Document

- target reader and prerequisites;
- purpose and claim boundary;
- whole-document question;
- answer target;
- final decision or unresolved frontier;
- introduction-to-conclusion promise/payoff statement.

### Part

- why this class of evidence is needed now;
- parent-level question it advances;
- competing explanation or unresolved tension;
- cumulative belief update;
- why the next Part becomes necessary;
- density/layering disposition;
- exact rendered anchors.

### Argument Section

- local puzzle or decision;
- prior insufficiency;
- smallest new object;
- mechanism/evidence contribution;
- source/result/inference boundary;
- exit question;
- removal, swap, entry, exit, promise, and distinct-contribution verdicts.

### Support Section

- parent argument node;
- local role;
- exact evidence anchor;
- one non-repeated unresolved question;
- rollup disposition: `supports_parent`, `qualifies_parent`,
  `technical_detail`, or `appendix_candidate`.

### Equation

- `mechanism_bearing` or `non_mechanism_display`;
- for mechanism-bearing equations, the existing exposition rubric;
- for non-mechanism displays, a precise reason and anchor;
- no claim that inventory equals mathematical validation.

## Generic Density Handling

The program may nominate dense runs using structural evidence only:

- long tables or lists;
- many consecutive support nodes;
- high display density;
- repeated callout environments;
- abrupt page-load changes.

It must not decide that content should be deleted. The authoring brief requires
one of:

- retain in the main argument with a teaching bridge;
- layer as technical detail with an explicit reader route;
- move to an appendix while preserving a concise argument-level synthesis;
- leave unresolved with a human decision.

## Execution Loop

freeze baseline -> initialize hierarchy -> complete diagnosis without editing
-> validate diagnosis -> write the generic authoring brief -> edit candidate in
argument order -> compile -> inspect rendered pages -> validate local section and
Part regressions -> validate cumulative regressions -> complete-document read
-> independent reader -> PI.

## Skeptical Plan Audit

- **Wrong baseline:** avoided. The regression baseline is actual M16, while the
  program remains topic-neutral.
- **Proxy promotion:** avoided. Counts and density nominations are diagnostics;
  no score or automatic readability verdict exists.
- **Missing stop condition:** true blockers are build failure, stale hashes,
  source/math contradiction, or missing authorized artifact. Ordinary prose
  failures trigger repair or remain unresolved.
- **Hidden assumption:** target reader is a prepared scholarly reader; this is
  explicit and must be supplied per document.
- **Stale context:** hashes bind every candidate and regression.
- **Governance proliferation:** one hierarchy manifest and one authoring brief
  replace flat duplicate forms; no controller, ladder, or model-call harness.
- **Genericity risk:** tests will fail if source code contains current-topic
  terms. M16-specific terms may appear only in regression fixtures/result notes.
- **Artifact relevance:** the M17 PDF must show a reader-facing delta; a
  manifest-only run is a failed execution.
- **Local optimization:** Part and cross-Part regressions remain mandatory.
- **Human limit:** independent reader and PI acceptance remain pending.

## Acceptance Boundary

The program is complete when its focused tests reject:

- skipped hierarchy nodes;
- missing Part/argument/support obligations;
- duplicated boilerplate;
- stale candidate hashes;
- density nominations with no disposition;
- unsupported independent-reader claims;
- no-delta final candidates.

A passing validator means current process evidence only. It does not certify
human readability. The M17 regression result must state whether the generic
program improved the artifact, what remains unresolved, and that the topic was
not used to specialize the program.

## Implementation Review Repairs

The first implementation was subjected to an adversarial contract review before
the regression was treated as evidence. The review found and closed these
generic defects:

- equations were counted and linked but were not literal hierarchy nodes;
- support rows could name an arbitrary argument instead of their actual
  argument-section ancestor;
- a final candidate could self-report `body_changed` without naming a baseline
  TeX file whose bytes established the delta;
- one arbitrary cumulative regression row could satisfy a whole-document
  schedule;
- malformed equation and regression rows could raise implementation errors
  instead of returning explicit validation failures;
- the authoring brief exposed structural frontier entries but not unresolved
  semantic and artifact-delta obligations.

The corrected program now rejects each condition and the focused suite contains
adversarial tests for each one. This review did not add a topic rule, a prose
generator, a readability score, or a deletion policy. The density candidate is
still a nomination for human layering; the M17 fixture revealed that even a
conceptual route can become list fatigue, so the regression repair expresses its
four-pass route as prose rather than a second numbered list.
