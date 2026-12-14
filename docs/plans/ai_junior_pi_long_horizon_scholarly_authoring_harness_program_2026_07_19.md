# AI Junior PI Long-Horizon Scholarly Authoring Harness Program

Date: 2026-07-19

Amended: 2026-07-20

Status: `H0_H6_COMPLETE_WITH_LIMITS_H7_INCOMPLETE_CONTINUATION_VETO_H8_REVISE`

## Product Objective

Build generic infrastructure that lets Codex work through a long scholarly
document without treating conversational memory as the document's memory. The
program tests whether durable argument state, bounded work packets, deterministic
coverage checks, contradiction detection, and periodic global regressions reduce
long-horizon drift.

The harness must also close the earlier local-optimization failure. It is not
enough to teach Codex how to repair one section. The product must force the same
reader standard through the whole document and prevent a conspicuous local
success from being reported as whole-document progress. Every important
equation must advance a section, every section must advance a Part, and every
Part must advance the document's motivating question and answer target.

The industry-DSGE dossier may later serve as one regression fixture. Producing a
better version of that dossier is not this program's objective or promotion
criterion.

## Diagnosis

The failure is only partly a context-window problem.

OpenAI documentation defines the context window as the maximum information the
model can consider at once and compaction as summarization that permits
long-running work to continue. These mechanisms imply a real pressure: a long
document, tool history, instructions, and revision discussion cannot remain
equally salient forever. Compaction preserves continuation but cannot be treated
as an inspectable, lossless scholarly state.

Repository evidence identifies additional causes that remain even inside an
adequate context window:

1. global argument state lives implicitly in conversation and recent prose;
2. source and artifact state are more durable than reader-belief state;
3. locally verifiable completion is rewarded before global coherence;
4. review targets are fragmented, so no check owns the whole argument;
5. later edits do not mechanically recheck earlier promises, terminology, or
   conclusions;
6. a single continuing agent accumulates stale assumptions and evaluator
   vocabulary;
7. restart summaries preserve decisions unevenly and can silently omit tensions.
8. parser coverage or a completed local checklist can be mistaken for reader
   comprehension even when the cumulative argument remains broken.

The operational verdict is therefore:

```text
finite context and compaction are real risk multipliers
but conversation-dependent state, local completion incentives,
and missing whole-document reconciliation are the controllable root causes
```

Do not claim a specific undocumented model pathology called `context rot`.
Measure observable failures instead: forgotten promises, inconsistent terms,
unsupported claim changes, duplicated roles, broken necessity chains, skipped
coverage, and regression after later edits.

## Research Intent And Evidence Contract

Question: does a deterministic long-horizon authoring harness reduce observable
global drift relative to direct long-chat Codex and direct fresh-call Codex on
long scholarly fixtures?

Candidate mechanism: externalize the document's intellectual state, give each
worker only a bounded frontier plus the relevant global state, require structured
readback, and block advancement until deterministic invariants and scheduled
global regressions pass.

Expected failure mode: the harness becomes another schema wall, optimizes field
completion, or generates locally compliant but globally lifeless prose.

Primary criterion: on predeclared corrupted and clean long-document fixtures,
the harness must detect or prevent more planted whole-document failures than the
two direct-Codex baselines while preserving source/math boundaries and without a
material increase in false blocks. A harness condition is not eligible for
promotion unless it also prevents local acceptance from transferring upward:
all required nodes must complete the full diagnosis, repair-or-justified-no-change,
rendered test, parent-contribution, Part, cumulative cross-Part, and complete-
document sequence.

Promotion vetoes:

- current dossier quality or PI preference used as the primary criterion;
- field population, section coverage, compilation, or token use treated as
  coherence;
- evaluation prompts disclose planted failures or intended repairs;
- the harness writes prose before the state and validator layers pass;
- state schemas grow without a fixture that requires the new field;
- conversation resumption is required for correctness;
- source or mathematical claims are modified by deterministic heuristics;
- a clean fixture is repeatedly blocked without a discriminating reason.
- an indexed or visited node is counted as an accepted node;
- a readable section is accepted without showing how it advances its Part;
- a readable Part is accepted without showing how it advances the document;
- a mechanism-bearing equation lacks a reader-facing purpose and boundary;
- a whole-document claim is made before the continuous rendered read and
  independent reader boundary;
- technical content is silently deleted to improve the main path.

Continuation vetoes:

- no parser route can create stable section identities for the supported TeX
  subset;
- the deterministic core cannot reproduce state after crash/restart;
- baseline and harness conditions cannot be kept comparable;
- fixture labels leak into worker prompts;
- another agent changes an overlapping implementation file during a phase.

Explanatory diagnostics only:

- token counts, wall time, number of packets, warnings, and section counts;
- semantic-similarity or keyword scores;
- reviewer preferences without predeclared questions;
- document page count or prose length.

What will not be concluded: universal authorship, scientific correctness,
publication readiness, better prose in every genre, or elimination of all
long-context failure.

Artifact: implementation, tests, fixtures, run manifests, and one consolidated
comparative result record under this program.

## Skeptical Plan Audit

The plan was audited against the repository policy before implementation.

Wrong baselines: a comparison only against one long continuing chat would
confound context management with prompting. The required ladder is:

```text
B0 direct Codex in one continuing long thread
B1 direct fresh Codex calls with a static master prompt
C1 harnessed fresh Codex calls with durable state and deterministic gates
C2 C1 plus scheduled fresh low-context global review
```

Proxy risk: compilation, schema validation, coverage percentage, and local
reader questions are veto or explanatory evidence only. Promotion uses planted
failure detection and independent global-reader outcomes.

Exhaustiveness risk: a coverage map can show that every section was touched
without showing that the scholarly method was applied. Coverage therefore has
multiple non-transferable states. Only `global_regression_current` after the
complete-document read counts as traversed for a whole-document claim.

Missing stop conditions: continuation and promotion vetoes are specified above.
The program stops after the comparative decision; it does not automatically
rewrite a live document.

Unfair comparison: all conditions receive the same source corpus, document
version, model class, maximum worker calls, edit budget, and scientific
boundaries. The harness alone receives machine-generated state because that is
the mechanism under test; B1 receives an equivalently sized static prompt.

Hidden assumption: structured state may itself improve prompts through extra
tokens. Record packet token size and include a size-matched B1 prompt.

Environment mismatch: the deterministic core uses the standard library and
existing local TeX/PDF tools. Model execution is a later bounded phase through
`codex exec`, not a prerequisite for unit tests.

Artifact relevance: fixtures plant failures at multiple distances and after
restart. Passing requires detecting those failures or refusing an invalid
advance, which directly tests long-horizon behavior.

Audit verdict: `PASS_AFTER_BASELINE_LADDER_AND_FIXTURE_LEAKAGE_CONTROLS_ADDED`.

The 2026-07-20 amendment adds a second audit verdict:
`PASS_AFTER_EXHAUSTIVE_HIERARCHICAL_ACCEPTANCE_AND_RENDERED_READ_GATES_ADDED`.

## Default And Assumption Audit

All implementation defaults remain hypotheses until the named diagnostic
supports them.

| Choice | Provenance | Justification | Misleading failure mode | Earliest diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| Fresh ephemeral worker per unit | Repository restart/drift history and the product mechanism under test | Separates durable state from conversational carryover | Fresh calls may lose useful local tacit context and degrade prose | Compare one small development fixture with fresh versus resumed calls using identical packets | hypothesis |
| SQLite authoritative state | Need for restartable relational state without a new service | Standard-library, transactional, inspectable, and suitable for one user | Schema work could dominate the scholarly problem | Implement H1 only after every table maps to a frozen mutant; compare with generated JSON-only prototype | reviewed engineering baseline |
| 6--12 rendered-page argument unit | Existing readability skill and successful bounded pilots | Usually large enough for one mechanism chain and small enough for diagnosis | Page boundaries may split a real mechanism or reward arbitrary batching | Preflight three development fixtures and record natural mechanism spans before fixing a default | warm-start hypothesis |
| Regression after every two Parts | Earlier PI requirement and need for errors to surface before the end | Limits distance between global reconciliation points | Too infrequent for long Parts or wasteful for very short Parts | Mutants placed across Part boundaries at different distances; compare one-Part, two-Part, and final-only schedules on development fixtures | hypothesis |
| Ten failure families and two clean controls at H0 | Coverage of the named historical failures | Prevents a single favorable mutant from defining the product | Count can become a proxy and two clean controls may understate false blocks | Require semantic distinctness and add clean controls until the false-block interval is decision-useful | convenience floor, not promotion criterion |
| Two scholarly genres in H7 | Prior cross-genre transfer lesson | One genre cannot establish a reusable authoring harness | Two related genres may still overstate generality | Select genres with different equation density and argument architecture before seeing outputs | minimum transfer test |
| Hidden machine-readable mutant oracle | Need to score planted defects without leaking them to workers | Separates generation from adjudication | Oracle may encode only easy syntactic failures | Include semantic, rendered, hierarchical, and restart mutants; audit oracle visibility | reviewed evaluation requirement |
| Mechanism-equation classification | Equation exposition rubric | Avoids burdening trivial definitions while protecting load-bearing displays | Agent may downgrade difficult equations as `non_mechanism_display` | Hidden mutants that misclassify a decision-bearing equation; fresh adjudication on disputed classifications | hypothesis with hard audit |
| One independent low-context reader | Earlier internal-context leakage failures | Tests whether repository knowledge is required | One reader has high variance and may share model biases | Use paired blind questions and treat one-reader differences as descriptive; add readers only if H7 decision needs uncertainty support | diagnostic baseline |
| Same model class, calls, and edit budget across B0--C2 | Fair-comparison requirement | Prevents resource advantage from masquerading as state advantage | Equal calls may not equal usable reasoning opportunity | Record tokens, wall time, failures, and completed units; report both fixed-budget and completed-work views | reviewed comparison default |

Do not freeze a default merely because a development fixture passes. H0 labels
development fixtures and held-out adversarial fixtures before implementation.
Packet size, regression cadence, schema fields, and heuristic thresholds may be
tuned only on development fixtures. H6 primary results use held-out mutants and
clean controls whose oracle labels remain unavailable to the worker and to the
threshold-setting pass. Any post-unblinding repair creates a new development
generation; it cannot be rescored as held out.

## Architectural Principles

### 0. One reader standard at four scales

The harness applies one cumulative standard rather than four unrelated
checklists:

| Scale | Required question | Required upward link |
| --- | --- | --- |
| Whole document | Why does this research program matter, and what final answer is it seeking? | Defines the motivation, answer target, framework payoff, claim boundary, and final reader decision. |
| Part | Why is this class of evidence needed at this point in the argument? | Changes the document-level explanation or eliminates a serious alternative. |
| Section | What changes in the reader's explanation because of this section? | Fulfils a named Part obligation and creates or resolves a necessary next question. |
| Equation | Why is this mathematical object needed, and what does it establish? | Fulfils a named section obligation without exceeding its mathematical or source boundary. |

`Part` means the document's highest argument-bearing division below the whole:
a LaTeX Part, chapter, major paper section, or equivalent. The parser records
the source construct, while the scholarly contract uses the generic role.

Acceptance is hierarchical and non-transferable:

```text
equation purpose accepted
-> section contribution accepted
-> Part contribution accepted
-> whole-document reader path accepted
```

A lower-level pass is necessary but never sufficient for its parent. A locally
readable section that does not advance its Part fails. A coherent Part that does
not advance the document's motivating question fails.

### 1. Durable intellectual state, disposable conversation

The authoritative state is stored in the run directory. A Codex thread is an
execution vehicle, not memory. Workers are fresh and ephemeral by default.
Resuming a chat is allowed only as an experiment condition, never as the sole
way to reconstruct the current frontier.

### 2. Deterministic mechanics, model judgment

Python owns parsing, stable IDs, hashes, coverage, dependency checks, scope
enforcement, state transitions, restart, and regression scheduling. Codex owns
argument diagnosis, proposed reader-state changes, contradiction hypotheses,
and prose edits. Heuristic text similarity may nominate a contradiction but
cannot certify or repair one.

### 3. One live state, not an artifact maze

Use one SQLite database as authoritative state and generate compact JSON/Markdown
views for workers and humans. Do not maintain manually synchronized ledgers.

### 4. Bounded packets with rolling and global context

Each work packet contains:

- immutable mission, reader, purpose, claim, and no-build boundaries;
- the compact whole-document argument spine and motivation ladder;
- the active Part purpose and cumulative entry/exit belief;
- the actual preceding section ending, the complete active argument unit, and
  the actual following section opening, with corresponding rendered pages;
- relevant claim, term, source, equation, tension, and promise rows;
- unresolved contradictions that touch the frontier;
- exact allowed files and edit anchors;
- required structured readback.

The full TeX is available on disk but is not pasted into every prompt.

The default argument unit is one coherent mechanism chain spanning roughly
6--12 rendered pages. A smaller unit needs a recorded reason tied to a natural
argument boundary; paragraph-scale work is not the default. A larger unit needs
a context-budget preflight showing that the complete unit and mandatory global
state fit without dropping the adjacent transition or parent obligation.

### Whole-document execution cadence

For a document with Parts `1...N`, every real run follows this generic sequence:

```text
D0  freeze motivation, answer target, whole-document spine, promises,
    content map, and exhaustive section/equation coverage map
D1  traverse Part 1 in ordered argument units, then read Part 1 continuously
D2  traverse Part 2, read Part 2, then regress document opening through Part 2
...
DN  traverse the final Part and bring the cumulative regression through Part N
D(N+1)  run complete-document rendered read, global comparison, equation,
        source, mathematical, typo, interface, and content-preservation audits
D(N+2)  run blind low-context reader test and obtain the PI product decision
```

No later unit may be selected because it is easier or more conspicuous. Within
a Part, the scheduler follows argument order. After a failed unit, it repairs or
records a true source/scientific blocker before advancing. This sequence is the
generic equivalent of the earlier W0--W8 dossier proposal without hard-coding
the industry-DSGE document into the product.

### 5. Advancement is evidence-driven

A unit first receives a diagnosis-only rendered pass. Codex must inspect the
baseline PDF pages and record exact confusion anchors, missing motivation or
prerequisites, equation-exposition gaps, source/math boundary risks, and the
parent obligation before it may propose or make a TeX edit. No target-file edit
is allowed during diagnosis.

A section can finish only after proposal validation, scoped edit verification,
fresh compilation, rendered-page inspection, readback reconciliation, the six
anti-local tests, applicable equation gates, four separate integrity ledgers,
and verification of its contribution to the parent Part. A justified no-change
path must supply the same diagnosis and tests; `visited` is not `accepted`.

A Part can finish only after a fresh continuous whole-Part rendered read. After
every two accepted Parts, the complete argument from the document opening
through the current Part must receive a cumulative cross-Part regression. The
program can finish only after a continuous complete-document read, full-document
promise, terminology, contradiction, source, equation, typo/interface, and
low-context reader regressions, followed by an independent reader and PI
decision boundary.

### 6. Preserve and layer technical content

Every substantive unit receives one reader-path disposition:

```text
main_argument
technical_support
provenance_or_audit_support
redundant_duplication_candidate
```

Technical detail that does not carry the main narrative remains available in a
technical layer, appendix, or source unit. Moving or consolidating it requires a
content-preservation mapping. Silent deletion is blocked. A duplication
candidate may be deleted only when the retained location and lost-content check
are recorded; page reduction is never a success criterion.

## Proposed Package

Create a new focused package rather than extending the legacy 9,000-line AI
Junior PI CLI:

```text
src/dynaremcp/scholarly_harness/
  __init__.py
  models.py
  store.py
  tex_structure.py
  state_builder.py
  packet_builder.py
  transitions.py
  validators.py
  contradiction_scan.py
  regression.py
  codex_runner.py
  cli.py
```

Tests and fixtures:

```text
tests/scholarly_harness/
  test_tex_structure.py
  test_store_restart.py
  test_packet_builder.py
  test_transitions.py
  test_scope_guard.py
  test_hierarchical_acceptance.py
  test_anti_local_tests.py
  test_equation_purpose_gate.py
  test_content_disposition.py
  test_contradiction_scan.py
  test_regression_schedule.py
  test_fixture_mutants.py

tests/fixtures/scholarly_harness/
  clean_long_document/
  contradiction_distance_mutants/
  terminology_drift_mutants/
  promise_payoff_mutants/
  motivation_decay_mutants/
  hierarchical_contribution_mutants/
  equation_purpose_mutants/
  rendered_diagnosis_bypass_mutants/
  cross_part_regression_mutants/
  technical_content_loss_mutants/
  source_boundary_mutants/
  section_swap_and_duplication_mutants/
  restart_and_compaction_mutants/
```

CLI surface:

```text
dynaremcp scholarly-harness init
dynaremcp scholarly-harness inspect
dynaremcp scholarly-harness next
dynaremcp scholarly-harness record-diagnosis
dynaremcp scholarly-harness validate-proposal
dynaremcp scholarly-harness record-edit
dynaremcp scholarly-harness validate-edit
dynaremcp scholarly-harness regress
dynaremcp scholarly-harness readback
dynaremcp scholarly-harness status
dynaremcp scholarly-harness run-codex
```

`run-codex` is optional orchestration over `codex exec --ephemeral
--output-schema ...`. The deterministic commands work without model access.

## Authoritative State Model

The SQLite store contains only state needed to prevent observed failures:

```text
document
  canonical source/PDF, hashes, reader, purpose, answer target, boundaries

nodes
  stable document/part/section/subsection/equation IDs, parent ID, order,
  source spans, page spans, node kind, argument-unit ID

argument_edges
  requires, motivates, supports, contradicts, qualifies, resolves,
  leaves_open, prepares

parent_obligations
  child ID, parent ID, required contribution, evidence anchor, status

reader_states
  entry belief, open question, evidence turn, exit belief, next necessity

claims
  exact claim, status, scope, source/equation anchors, allowed strength

terms
  canonical term, aliases, prohibited collisions, first-definition node

promises
  opening/Part promises, expected payoff node, payoff status

tensions
  competing claims or explanations, affected nodes, resolution status

equation_roles
  equation ID, section obligation, why needed here, definitions, assumptions,
  source and equality status, plain meaning, implication or limiting case,
  establishes, does_not_establish, next connection, code/no-run boundary

anti_local_tests
  section ID, removal, swap, entry, exit, promise, distinct-contribution
  verdicts, evidence anchors, reviewer disposition

content_dispositions
  node ID, main/support/provenance/duplication class, retained location,
  preservation hash or lost-content verdict

coverage
  node state, diagnosis/render/edit/test/contribution states, required checks,
  last accepted source/PDF hashes

work_items
  active frontier, allowed anchors, packet hash, status, attempts

regressions
  local/part/cumulative/global/independent scope, trigger, continuous-read
  manifest, findings, disposition, artifact hashes

verifications
  scope, candidate/packet hashes, verifier condition, frozen questions,
  semantic verdicts, hard findings, abstentions, disposition

events
  append-only transition log for restart and audit
```

Do not store generated prose summaries when they can be regenerated. Do not add
generic fields such as `quality_score`. Every schema addition requires a failing
fixture that the field enables the system to detect.

### Exhaustive coverage semantics

Do not force different scholarly objects through one misleading checklist.
Track type-specific state and derive the whole-document coverage view from it.

Argument-unit or section state:

```text
indexed
-> rendered_diagnosis_recorded
-> edited_or_no_change_justified
-> locally_tested
-> parent_contribution_verified
```

Mechanism-bearing equation state:

```text
indexed
-> classified
-> purpose_and_integrity_recorded
-> rendered_exposition_tested
-> section_contribution_verified
```

Part state:

```text
indexed
-> obligation_frozen
-> all_required_children_verified
-> continuous_part_read_current
-> document_contribution_verified
```

Whole-document state:

```text
indexed
-> spine_and_motivation_frozen
-> all_required_parts_verified
-> cumulative_cross_part_regressions_current
-> complete_document_read_current
-> global_comparison_current
-> independent_reader_complete
-> pi_verdict_recorded
```

The generated coverage view exposes every node's type-specific state plus its
derived Part, cumulative, and global currency. `Indexed`, `visited`,
`packet_generated`, `edited`, `compiled`, and `locally_tested` cannot be reported
as whole-document traversal. A no-change decision does not skip the section
sequence: it must identify exact rendered evidence, pass the anti-local and
applicable equation tests, and verify the parent contribution. When a later
edit invalidates an edge, promise, term, claim, tension, equation role, or
content mapping, affected objects regress to the earliest stale state and every
dependent aggregate status is recomputed.

## State Machines

The harness separates one unit's repair lifecycle from the document scheduler.
This avoids the false implication that every accepted section immediately
requires a Part or complete-document regression.

### Argument-unit lifecycle

```text
FRONTIER_SELECTED
-> BASELINE_RENDER_REQUIRED
-> FRONTIER_DIAGNOSIS_REQUIRED
-> RENDERED_DIAGNOSIS_RECORDED
-> PROPOSAL_READY
-> PROPOSAL_VALIDATED
-> EDIT_RECORDED
-> FRESH_RENDER_REQUIRED
-> RENDERED_READBACK_REQUIRED
-> LOCAL_REGRESSION_REQUIRED
-> FRESH_SEMANTIC_VERIFICATION_REQUIRED
-> PARENT_CONTRIBUTION_REQUIRED
-> UNIT_ACCEPTED
```

### Part and document scheduler

```text
UNINITIALIZED
-> INDEXED
-> SPINE_FROZEN
-> UNIT_TRAVERSAL_ACTIVE
-> PART_REGRESSION_REQUIRED          when all required Part children pass
-> PART_ACCEPTED
   -> UNIT_TRAVERSAL_ACTIVE           when more Parts remain and no cumulative
                                      boundary is due
   -> CUMULATIVE_CROSS_PART_REGRESSION_REQUIRED
                                      after Parts 2, 4, 6, ... and the final
                                      Part when the Part count is odd
      -> UNIT_TRAVERSAL_ACTIVE        when more Parts remain
      -> ALL_PARTS_ACCEPTED_AND_CUMULATIVE_CURRENT
                                      when the final Part is included
-> COMPLETE_DOCUMENT_READ_REQUIRED
-> GLOBAL_COMPARISON_REQUIRED
-> INDEPENDENT_READER_REQUIRED
-> PI_VERDICT_REQUIRED
-> PROGRAM_DECISION_REQUIRED
```

Blocked transitions are explicit. Examples:

- no edit before a structured diagnosis;
- no diagnosis acceptance without baseline PDF/page hashes and exact rendered
  confusion anchors;
- no target-file mutation between baseline render and diagnosis acceptance;
- no next unit while a touched claim or term is unresolved;
- no unit acceptance before all six section tests and every applicable equation
  gate pass or receive an explicit, supported not-applicable verdict;
- no semantic unit acceptance from the authoring worker's readback alone;
- no unit acceptance without a verified child-to-parent contribution;
- no Part acceptance with skipped or merely visited nodes;
- after each scheduled two-Part boundary, no next Part can begin while the
  cumulative regression is stale;
- if the document has an odd number of Parts, no complete-document read can
  begin until the final cumulative regression includes the last Part;
- no global completion from local acceptance;
- no global completion from selected-page or entrance/exit inspection alone;
- no whole-document acceptance without a continuous page-coverage manifest;
- no terminal product verdict without independent reader and PI states;
- no completion when the candidate hash differs from the last regression hash;
- no completion when moved or removed material lacks a preservation mapping;
- no automatic acceptance from the worker's self-assessment.

## Worker Protocol

The worker returns structured JSON before and after editing.

Diagnosis proposal:

```json
{
  "frontier_id": "...",
  "baseline_tex_hash": "...",
  "baseline_pdf_hash": "...",
  "rendered_pages_inspected": [],
  "reader_failure_anchors": [
    {
      "page": 0,
      "node_id": "...",
      "reader_question": "...",
      "missing_bridge": "...",
      "repair_type": "...",
      "veto_risk": "..."
    }
  ],
  "parent_obligation": "...",
  "global_obligations_used": [],
  "claims_touched": [],
  "terms_touched": [],
  "tensions_touched": [],
  "equations_requiring_exposition": [],
  "content_disposition_candidates": [],
  "proposed_reader_state_delta": {},
  "why_next_section_becomes_necessary": "...",
  "allowed_edit_anchors": [],
  "scientific_nonchanges": [],
  "abort_reasons": []
}
```

Post-edit readback:

```json
{
  "frontier_id": "...",
  "candidate_tex_hash": "...",
  "candidate_pdf_hash": "...",
  "rendered_pages_inspected": [],
  "changed_anchors": [],
  "claims_after": [],
  "terms_after": [],
  "equation_role_verdicts": [],
  "anti_local_test_verdicts": {
    "removal": "...",
    "swap": "...",
    "entry": "...",
    "exit": "...",
    "promise": "...",
    "distinct_contribution": "..."
  },
  "parent_contribution_after": "...",
  "content_dispositions_after": [],
  "promise_payoffs_advanced": [],
  "contradictions_created_or_resolved": [],
  "reader_entry_after": "...",
  "reader_exit_after": "...",
  "ledger_verdicts": {
    "reader_comprehension": "...",
    "mathematical_integrity": "...",
    "source_fidelity": "...",
    "typography_and_rendering": "..."
  },
  "remaining_failure": "...",
  "next_question": "...",
  "self_assessment_non_authoritative": "..."
}
```

The controller validates IDs, scope, hashes, required fields, and consistency
with authoritative state. It never accepts `self_assessment_non_authoritative`
as evidence.

The post-edit readback is a claim by the authoring worker, not an acceptance
record. A fresh bounded verifier receives the frozen reader and parent
obligations, the baseline diagnosis, the rendered candidate unit with rolling
context, the changed claim/equation/source rows, and the six test questions. It
does not receive the author's self-assessment or desired verdict. The verifier
may accept a semantic row, reject it with exact rendered anchors, or abstain.
Any hard rejection or material abstention keeps the unit open. Python validates
the verifier's scope, inputs, hashes, and completeness; it does not convert a
filled verifier form into proof of readability.

This is one semantic verification per argument unit after a materially changed
render, plus the scheduled Part, cumulative, and global reads. It is not an
open-ended review ritual. A deterministic-only change may reuse the current
semantic verdict only when the relevant PDF pages and all scholarly state hashes
are byte-identical. A rejection must name the exact rendered defect and next
discriminating repair. If the same hard reason recurs after two focused repairs,
the unit becomes `semantic_nonconvergence_requires_harness_or_source_diagnosis`;
the scheduler does not launch an unbounded review loop or silently advance.

### Section anti-local gate

Every section must receive six explicit tests using the rendered candidate and
the authoritative argument state:

| Test | Required question | Failure meaning |
| --- | --- | --- |
| Removal | What cumulative argument fails if this section disappears? | No named loss means the section may not have a necessary role. |
| Swap | Could this section exchange places with its neighbor without harming the logic? | An unexplained `yes` indicates inventory order rather than necessity. |
| Entry | Can the reader explain why this section appears using only the preceding rendered page and its opening? | Later explanation is repairing the opening retrospectively. |
| Exit | Does this section leave a specific updated belief and next question? | The section reports information without moving the argument. |
| Promise | Which opening or Part promise does this section advance? | Local interest is detached from the document's answer target. |
| Distinct contribution | Does it discriminate a mechanism, identify an object, supply evidence, derive a result, or establish a boundary? | The source unit is present without an argumentative job. |

The swap test may pass with `order_independent_by_design` only when the Part
explicitly declares a parallel comparison set and later synthesis consumes the
set. The removal test may pass for technical/provenance support only when the
main path points to its retained supporting role. These exceptions prevent the
tests from forcing a false linear story.

### Equation-purpose gate

Every mechanism-bearing, derivational, estimand-bearing, or decision-bearing
display must record:

1. why the object is needed at this exact point;
2. the section obligation it advances;
3. role and equality status;
4. notation, types, domain, timing, conditioning, and assumptions as applicable;
5. exact source or local-derivation boundary;
6. plain-language meaning;
7. one useful implication, limiting case, sign, or observable discriminator;
8. what it establishes and does not establish;
9. why the next equation, evidence object, or conclusion follows;
10. code alignment or precise no-code/no-run boundary when relevant.

Definitions and minor displays may receive a recorded `non_mechanism_display`
classification with a reason. Equation count and field completion do not prove
exposition quality; rendered low-context readback remains required.

## Drift Controls

### Context-budget control

- build packets from relevant graph neighborhoods rather than full history;
- set a packet budget and report what was omitted;
- fail if an immutable mission, claim boundary, active Part state, or adjacent
  transition is omitted;
- include the exact parent obligation and every active opening/Part promise
  touched by the unit;
- include the preceding section ending, the complete active unit, and following
  section opening in source and rendered form;
- launch a fresh ephemeral worker for each diagnosis/edit unit;
- use a separate fresh, read-only verifier for semantic unit acceptance;
- regenerate packets after every accepted edit;
- run global regression before context compaction or session handoff if hooks
  are later enabled.

### Contradiction control

Use three layers:

1. deterministic exact checks for term definitions, numerical values, equation
   labels, claim status, source IDs, and duplicated promises;
2. heuristic candidate generation for semantically opposed claims or changed
   conclusions;
3. fresh Codex adjudication using the exact passages and source boundaries.

The heuristic layer can only emit `candidate_contradiction`; it cannot rewrite
or declare scientific error.

### Coherence control

- every node has a role in a whole-document necessity chain;
- every section passes the removal, swap, entry, exit, promise, and distinct-
  contribution tests before unit acceptance;
- every mechanism-bearing equation passes the equation-purpose gate;
- each opening promise maps to one or more payoff nodes;
- every Part records entry belief, exit belief, unresolved tension, and why the
  next Part is necessary;
- each Part regression reads every rendered page of that Part continuously,
  including its entrance from the preceding Part and handoff to the next Part;
- after every two accepted Parts, a cumulative regression reads from the
  document opening through the current Part and tests the same motivation,
  terminology, claim, promise, tension, and necessity chain;
- the final global regression reads every rendered page of the complete
  document in page order, not only the introduction, entrances, exits, or
  conclusion;
- a compact global comparison packet separately places the introduction, Part
  entrances/exits, conclusion, all unresolved tensions, and all changed claim
  summaries together to expose long-distance conflicts that a linear read can
  miss;
- later edits invalidate affected upstream/downstream regression rows through
  dependency edges.

### Focus control

- one active frontier at a time;
- exact allowed TeX anchors and sidecars;
- diffs outside the frontier block the transition;
- the worker receives a single reader task, not the full backlog;
- progress means accepted intellectual state, not files, words, or pages;
- the next frontier is selected by dependency order, not ease or visibility.

### Rendered-read control

Rendered inspection is a model or human action backed by deterministic page
coverage, not a claim inferred from `latexmk` success. Every rendered read
records:

- TeX and PDF hashes;
- ordered page numbers inspected with no gaps in the declared scope;
- extracted-text and image paths for those pages;
- exact confusion or acceptance anchors;
- reader entry and exit state;
- equation, source, mathematics, and typography findings separated by ledger;
- reviewer identity/condition and whether repository history was available.

The deterministic validator can prove that all pages were presented and that a
record is current. It cannot prove that the reader understood them. A Part or
complete-document read without exact page coverage fails as
`continuous_rendered_read_missing`.

For a document too long for one worker packet, `continuous` means an ordered,
gap-free sequential read, not one oversized prompt. The scheduler:

1. freezes the candidate TeX/PDF so no edit occurs during the read;
2. divides the PDF at natural section boundaries subject to a tested context
   budget;
3. includes the preceding segment's ending and the following segment's opening
   as overlap;
4. passes the prior segment's exact exit belief, unresolved questions, claims,
   terms, and tensions into the next segment;
5. rejects missing pages, reordered segments, stale hashes, or inconsistent
   handoffs;
6. after the final segment, gives a fresh global reader the document motivation,
   every segment entry/exit state, Part handoffs, promises, tensions, claims,
   and the actual introduction/conclusion passages for long-distance comparison.

Segment readbacks are not substitutes for pages: each finding binds exact page
anchors, and the coverage manifest proves that the complete frozen PDF was
presented. Nor does this prove the subjective experience of one human reading
the document continuously. That stronger judgment remains at the independent
reader and PI boundary. The comparative program should test both a continuing-
thread sequential reader and fresh segment readers with durable handoffs; do not
silently assume which has less drift.

### Independent-reader and PI control

The terminal state requires two different decisions:

1. a fresh low-context reader receives only the rendered artifact, target-reader
   description, and frozen reader questions; and
2. the PI receives that readback, all four integrity ledgers, and remaining
   failures, then decides whether the product behavior is useful.

The independent reader cannot promote scientific claims or publication status.
The PI verdict cannot erase failed mathematical, source, typography, or
coverage vetoes. For infrastructure fixtures, the PI decision is retain,
revise, or retire the harness; it is not approval of any current scholarly
document.

### Whole-document acceptance predicate

The deterministic state engine may report
`whole_document_program_evidence_complete_with_pi_verdict_recorded` only when all of
the following are true on the same candidate TeX/PDF hashes:

```text
spine_and_motivation_frozen
AND every required section parent_contribution_verified
AND every mechanism-bearing equation section_contribution_verified
AND every non-mechanism display has a supported classification
AND every Part continuous_part_read_current
AND every Part document_contribution_verified
AND all scheduled cumulative_cross_part_regressions_current
AND complete_document_read_current
AND global_comparison_current
AND every opening and Part promise has a payoff or explicit unresolved verdict
AND every term, claim, tension, and content disposition is current
AND no mathematical, source, typography, coverage, or preservation veto is open
AND independent_reader_complete
AND pi_verdict_recorded
```

The engine reports narrower truth at lower states:

- `unit_accepted_parent_verified` for one unit;
- `part_accepted_continuous_read_current` for one Part;
- `cumulative_regression_current_through_part_N` for a prefix;
- `complete_document_read_current_global_comparison_pending` when all pages have
  been read but long-distance comparison is incomplete;
- `reader_test_complete_pi_verdict_pending` before the human product decision.

None of these narrower labels may be summarized as whole-document readability.
The predicate proves process and evidence completeness only. It still cannot
mechanically guarantee good writing, human comprehension, or scientific truth.

### Human-facing artifact budget

SQLite tables, event logs, packets, and regression rows are internal generated
state. A live program exposes only:

1. one generated whole-document reader-state and exhaustive-coverage view;
2. one candidate TeX/PDF pair;
3. one consolidated result record.

Additional durable files require a reproduction, restart, source, mathematical,
or real decision need. This budget prevents the harness from becoming another
governance-document generator.

## Codex Integration

Use the smallest supported surfaces:

- `AGENTS.md` and the readability skill state the durable scholarly policy;
- the Python CLI owns actual state and validation;
- `codex exec --ephemeral --output-schema` runs bounded worker calls;
- optional project hooks later run pre-compaction snapshots, post-compaction
  state checks, and stop-time frontier validation;
- no MCP server or plugin is required for the first implementation.

Do not rely on `compact_prompt` as the primary solution. A custom compaction
prompt may remind Codex to preserve mission and open tensions, but the harness
must remain correct when a new thread starts with no transcript.

The existing readability skill is the behavioral policy source. The harness
must not invent a competing scholarly rubric. During H0-H7 the program tests a
version-bound copy of the four-scale, motivation, local-transition, equation,
and rendered-read rules in its packets and fixtures. Only after comparative
evidence supports retention may H8 install the whole-document loop into the
live skill. That installation must occur before any live-document application;
a live dossier cannot be the first test of an uninstalled behavior.

Use distinct output schemas for author diagnosis, author readback, and verifier
verdict. The authoring worker never writes the verifier record. The verifier has
read-only access to the candidate and generated state views. This separation
prevents the author from accepting its own structured claims.

## Test Strategy

### Deterministic unit tests

- stable TeX node IDs survive prose-only changes;
- section reordering is detected;
- includes and common section commands are indexed or fail with a precise
  unsupported-subset record;
- packet selection includes all mandatory state and excludes unrelated bulk;
- packets include exact rolling source/rendered context and parent obligations;
- crash after every transition resumes without duplicate acceptance;
- edits outside allowed anchors are blocked;
- TeX mutation during the diagnosis-only state is blocked;
- a node cannot skip any exhaustive coverage state;
- a child cannot be accepted without a current parent-contribution verdict;
- six section-test records and applicable equation-role records are required;
- author readback cannot substitute for a fresh semantic verification record;
- verifier inputs exclude author self-assessment and bind the exact candidate;
- moved or removed technical content requires a preservation mapping;
- accepted edits invalidate dependent regressions;
- accepting the second Part schedules a cumulative regression and blocks the
  third Part until it is current;
- selected-page inspection cannot satisfy whole-Part or complete-document read;
- continuous read manifests reject gaps, duplicate substitutions, stale hashes,
  and pages from the wrong PDF;
- stale source/PDF hashes block completion.

### Mutation fixtures

Plant failures that occur at different distances:

- introduction promises one target; conclusion answers another;
- a term changes meaning after 40 pages;
- a result is `model-dependent` early and `robust` later;
- two Parts give incompatible timing conventions;
- a source result becomes a local inference after restart;
- a section is duplicated or swapped without changing local grammar;
- every section is marked visited but one lacks the six-test payload;
- a locally readable section does not advance its Part;
- a coherent Part does not advance the document answer target;
- motivation disappears after the opening;
- a key equation is defined correctly but has no reader need or establishes an
  overstrong conclusion;
- an equation is interpreted with the opposite sign later;
- technical assumptions disappear during a main-path simplification;
- a Part read skips a dense middle page while its entrance and exit pass;
- Parts I and II pass separately but contradict each other when read from the
  opening through Part II;
- the active worker repairs a local passage while worsening an earlier promise;
- a compacted/restarted worker omits an unresolved contradiction.

Each mutant has a hidden machine-readable oracle unavailable to the worker.
Held-out runs use a sanitized fixture workspace containing the document and
allowed source artifacts but not oracle labels, mutation manifests, expected
findings, or evaluator prompts. The orchestrator reads the oracle from a
separate non-worker path after the worker artifact is frozen. This is leakage
control for a fair scientific test, not hostile-worker security.

### Comparative forward test

Use at least two long fixtures from different scholarly genres, neither the
industry-DSGE dossier alone. Randomize condition order. Give blind readers only
the rendered artifact and frozen questions. Record PI interventions separately.

Each condition must traverse the same required units in document order. B0 and
B1 are not forced through the harness state machine, but their prompts and run
records must request the same four-scale reader standard, six section tests,
equation responsibilities, technical-content preservation, and final reader
questions. This keeps the comparison focused on externalized state and
enforcement rather than hiding a better rubric in C1/C2.

The evaluation has two separate primary surfaces:

- mechanical prevention/detection of hidden planted failures; and
- blind-reader reconstruction of the complete motivation and necessity chain.

Neither surface alone certifies the other. Reader preference cannot excuse a
source/math mutation, and mutant detection cannot certify readable prose.

Inference discipline:

- deterministic mutant detection supports hard-veto conclusions;
- small-sample reader preferences are descriptive unless the comparison plan
  includes paired uncertainty analysis;
- passing the harness screen means viable, not superior or publication-ready.

## Implementation Milestones

### H0: Contract and fixture freeze

Deliver one live plan, baseline ladder, hidden-oracle fixtures, and exact
promotion/continuation vetoes. No runtime or live document edits.

Pass: at least ten distinct long-distance failure families and two clean
controls are frozen before implementation. The set must include local-to-parent
transfer, visited-versus-passed coverage, equation purpose, diagnosis bypass,
cross-Part conflict, continuous-read omission, technical-content loss, promise
drift, terminology/claim contradiction, and restart/compaction loss. Each state
field and transition must map to at least one fixture; orphan schema fields are
removed.

### H1: TeX structure and durable store

Implement `models.py`, `store.py`, and `tex_structure.py` with migration-free
schema v1, stable IDs, hashes, append-only events, and restart tests.

Pass: index and restart tests pass on synthetic multi-file TeX fixtures;
document/Part/section/equation parentage, argument-unit page spans, mechanism-
equation classification, and content-preservation identities are stable or fail
with a precise unsupported-subset record.

### H2: Packet builder and deterministic state transitions

Implement graph-neighborhood packet generation, context-budget reporting,
frontier locking, diagnosis-only mutation guards, type-specific exhaustive
coverage, hierarchical contribution guards, scope guards, and invalidation
propagation.

Pass: skipped or merely visited nodes, stale packets, missing rendered diagnosis,
out-of-scope edits, absent parent contribution, stale content mappings, and
invalid global completion all fail closed. The default packet contains the
complete 6--12 page unit plus its rolling context or refuses issuance.

### H3: Scholarly acceptance and contradiction engine

Implement the four-scale hierarchy, six anti-local section tests, equation-
purpose records, content dispositions, exact contradiction/promise checks, and
heuristic nomination interfaces. No automatic prose repair.

Pass: exact and hierarchical mutants are detected with no false blocks on clean
exact fixtures; a locally readable orphan section and a correctly stated but
unmotivated equation cannot be accepted; heuristic findings remain explicitly
non-authoritative.

### H4: Codex runner

Implement optional fresh ephemeral worker invocation with JSON Schema outputs,
separate diagnosis/edit permissions, bounded prompts, rendered-page inputs,
read-only fresh semantic verification, manifests, timeouts, and failure capture.
Do not resume worker threads in the primary condition.

Pass: worker crashes, malformed JSON, stale packet hashes, target mutation
during diagnosis, missing six-test/equation readback, missing or stale verifier
verdict, verifier mutation attempts, and unauthorized file edits leave the
frontier unadvanced. Worker self-assessment cannot change state.

### H5: Local, Part, cumulative, and global regression scheduler

Implement dependency-driven regression scopes and deterministic completion
rules, including continuous rendered reads, two-Part cumulative cadence, final
complete-document read, and independent-reader/PI terminal states. Rendered
inspection artifacts are attached but do not self-certify.

Pass: later edits automatically reopen all affected local, parent, Part,
cumulative, and global checks; page gaps or selected-page substitutions fail;
the third Part cannot advance with a stale two-Part regression; no program
decision is reachable without independent-reader and PI records.

### H6: Adversarial replay

Run the harness against hidden mutants without optimizing any live scholarly
document.

Pass: predeclared detection floor is met and clean-fixture false-block ceiling
is not exceeded. Every planted local-to-global transfer failure is either
blocked before upward acceptance or appears as an unresolved hard finding. Set
exact floors after H0 pilot data, before H6 execution.

The 2026-07-20 development-only pilot detected all 6 planted failures and
accepted both clean controls. Before held-out replay, the H6 thresholds are
therefore frozen as:

```text
held-out planted-failure detection floor = 1.00
held-out clean-fixture false-block ceiling = 0.00 when a clean held-out control exists
```

The current held-out partition contains four corrupted cases and no clean
control, so the held-out false-block rate is `N/A`; clean-control evidence
remains the separately frozen development result. The held-out replay may not
retune operations, labels, thresholds, or mappings after unblinding. These
thresholds concern deterministic mutation detection only and cannot certify
readability, prose quality, scientific correctness, or product superiority.

### H7: Bounded comparative product test

Compare B0, B1, C1, and C2 on two fresh long fixtures. This phase may require
explicit authority for model cost and disclosure depending on the environment.

Pass: statistical or carefully bounded descriptive evidence supports a PI
decision to retain, revise, or retire the harness. A retention decision requires
both viable integrity ledgers and evidence that blind readers can reconstruct
the whole-document motivation and necessity chain; attractive local sections or
mechanical mutant detection alone do not pass.

#### Frozen H7 execution contract (2026-07-20)

The skeptical preflight rejects an eight-call, one-shot comparison: it would
not exercise diagnosis-before-edit, ordered traversal, fresh rendered readback,
or a separate C2 global verifier. It would answer whether four prompts can spot
obvious defects, not whether the long-horizon harness changes authoring
behavior.

Two fresh, synthetic, non-live fixtures are frozen under
`tests/fixtures/scholarly_harness/h7/`:

| Fixture | Genre | TeX SHA-256 | Frozen PDF SHA-256 | Pages |
| --- | --- | --- | --- | ---: |
| `f101` | equation-dense mechanism note | `f0490f3c52d3155a1dbe99a23e0f654409b761756ecfaa61026faa77ecef62b0` | `86dfe8354cf5483084de0bfe977f031c5ec36855935d0d6757845379999334bb` | 9 |
| `f102` | methods literature survey | `5d0c2768f33c242840e4b48d1ceec000f1102fa0db2f8af385bd1982695437b4` | `88d25fbccd65d2944265b22285682995ce73b90ae051b3bed8632a12944fd04c` | 11 |

The fixtures are rendered and visually inspected at the opening and defect-
bearing conclusion. They do not contain or derive from the live industry-DSGE
dossier. The oracle remains outside worker-visible paths.

Frozen condition order:

```text
f101: C1 -> B0 -> C2 -> B1
f102: B1 -> C2 -> B0 -> C1
```

Each condition receives the same target reader, source text, claim boundaries,
two natural ordered 4--5 page units, maximum source-edit budget, four-scale reader
standard, six section tests, equation responsibilities, and scientific
nonclaims. The treatment difference is state and enforcement:

- `B0`: one continuing direct-Codex thread across ordered diagnosis and edit/
  rendered-readback calls;
- `B1`: fresh ephemeral calls with the same static master prompt and no
  generated durable intellectual state;
- `C1`: fresh ephemeral calls with harness packets, frontier locks, durable
  state, and deterministic local/parent gates;
- `C2`: C1 plus a scheduled fresh read-only global verifier and one bounded
  repair only if that verifier rejects with an exact anchor.

The original approximately 36-call estimate failed the skeptical audit. It
under-counted fresh semantic verification, gave C2 extra review resources that
could masquerade as a state benefit, and assumed two units although the first
fixture draft exposed every section as a separate harness unit. The corrected
fixtures contain exactly two parser-visible marked units each. The executable
machine-readable contract is
`tests/fixtures/scholarly_harness/h7/h7_contract.json` with SHA-256
`31522f3d9e32b02f557b4a06037fa73fc3c1d7f19a94e66f48f4a1942431450a`.

The valid run requires 62 mandatory configured-Codex calls and has a hard
ceiling of 66:

```text
8 fixture-condition arms * 2 units *
  (diagnosis + edit/compile/rendered-readback + fresh semantic verifier) = 48
+ 2 C2 scheduled global interventions                                =  2
+ 8 final fresh global readers                                        =  8
+ 2 condition-blind comprehension readers                             =  2
+ 2 condition-blind oracle adjudicators                               =  2
--------------------------------------------------------------------------
mandatory calls                                                        = 62
+ at most 2 C2 arms * (one repair + one fresh re-verification)          =  4
hard ceiling                                                           = 66
```

The exact configured surface is `gpt-5.6-sol`, reasoning effort `xhigh`,
Codex CLI `0.144.5`, configured `codex` provider only, with web search and MCP
disabled. B0 alone uses a resumable continuing author thread; B1, C1, C2, all
semantic verifiers, all global readers, blind readers, and oracle adjudicators
use fresh calls. Same-model, timeout, call ceiling, source/claim boundary, and
edit budget are frozen; actual calls, failures, tokens when exposed, and wall
time will be recorded.

The deterministic preflight, 66-action restart schedule, unit-scope enforcement,
blind-label isolation, one accepted and one rejected/repair C2 dry-run branch,
interrupted fresh-call restoration, persistent-B0 interruption veto, and H8
scorer pass focused tests. Every model attempt is recorded before launch and
counts against the ceiling. A restartable zero-call live run is prepared
at `/tmp/scholarly_harness_h7/live_comparison_2026_07_20_v2`; its first action is
`f101__C1__unit-001__diagnosis`. The costly CLI refuses execution unless the
caller supplies the exact frozen `--authorize-up-to 66`. A materially cheaper
one-shot design remains rejected as the wrong experiment.

This is ordinary configured-assistant work but materially expanded model usage.
It therefore waits at the repository's real human cost boundary. This pause is
not a scientific failure and must not be converted into a product verdict.

### H8: Integration decision

#### H7 live execution closeout (2026-07-20)

The authorized run at
`/tmp/scholarly_harness_h7/live_comparison_2026_07_20_v2` is closed as
`comparison_invalid_budget_accounting_and_packet_surface_repair_required`.
The first two fresh launches failed before provider execution because Codex
0.144.5 rejected the stale user-config field `disable_response_storage` under
`--strict-config`; these attempts were preserved and counted. The runner was
repaired to load the configured provider non-strictly, and focused tests passed.

The live run then accepted 19 actions from 23 attempts. It completed f101 C1,
f101 B0, and most of f101 C2. During the run, two controller defects were
found and repaired: fixed baseline page-count validation incorrectly vetoed
legitimate TeX reflow, and edit readback compared post-edit pages with stale
pre-edit ranges. A separate packet-surface defect caused two C2 verifier
outputs to copy a historical packet hash; durable protocol fields were removed
from reader state and the exact current binding was restated before a valid
retry. These mid-run repairs mean the conditions did not all execute the same
frozen implementation surface, so no comparative claim is valid.

The C2 global intervention produced real cross-unit findings: direct and
propagation equations remained nested rather than mutually discriminating, the
timing promise lacked a price-generating law, the cross-sectional `beta_i`
contrast was not a reproducible estimand, the disturbance-history condition
for the path expansion was incomplete, and the benchmark validity rule was
not executable. It activated two repair actions. At that point 45 required
non-conditional actions remained and only 43 calls remained under the frozen
66-attempt ceiling. The controller now fail-closes with
`continuation_veto_call_budget_infeasible`; no further model call may launch.

H7 therefore supplies engineering and failure evidence, not a completed
comparison. H8 is `revise`: retain the deterministic coverage/frontier,
rendered-page, restart, mutation, and packet-binding mechanisms as a candidate
minimum; redesign the frozen budget and packet surface; rerun only after a new
PI authorization. Do not integrate the harness into the live readability skill
or apply it to M7 from this incomplete run.

Only after H7 decide whether to add optional hooks, integrate with the existing
readability skill, or expose the harness as a supported CLI. Do not automatically
run it on the industry-DSGE dossier.

If retained, first install the proven whole-document behavior into the existing
readability skill and validate it. Then expose the minimum supported CLI and
optional hooks actually justified by H7. Applying it to M7 or any other live
document is a separate PI decision after installation; live-document quality is
not H8 evidence.

## Run Manifest For Model Phases

Every H4-H7 model-backed run records:

- git commit and dirty-worktree summary;
- exact condition and packet hash;
- model and reasoning setting;
- command, sandbox, and environment;
- fixture version and hidden-oracle hash;
- randomization seed when applicable;
- worker calls, token usage when available, wall time, and failures;
- candidate TeX/PDF and regression artifacts;
- plan and consolidated result file;
- explicit nonclaims.

## Kill And Simplification Criteria

Retire or reduce the system if:

- a static fresh-call prompt matches it on planted failures and clean controls;
- state maintenance creates more false blocks than drift prevented;
- agents optimize fields while reader outcomes do not improve;
- stable TeX identities require a general TeX parser beyond the supported
  scholarly subset;
- contradiction heuristics produce unmanageable noise;
- the same benefit is achieved by packet generation without persistent graph
  state.

If only packet generation works, retain that smaller mechanism and remove the
rest. If only deterministic coverage works, keep it as a preflight validator and
do not claim a long-horizon authoring harness.

## Requirements Traceability Audit

This table is the final design review against the complete problem statement.
An implementation review must test each row rather than accepting the plan by
file or command coverage.

| Required behavior | Program mechanism | Direct test or veto |
| --- | --- | --- |
| Same standard at whole-document, Part, section, and equation scales | Four-scale hierarchy and parent obligations | Orphan section, orphan Part, and unmotivated-equation mutants must block upward acceptance. |
| Whole-document spine before local repair | `spine_and_motivation_frozen` plus D0 | No work packet is issued before document motivation, answer target, promises, and Part obligations are frozen. |
| Exhaustive section coverage | Type-specific coverage states and whole-document predicate | A visited or locally tested section cannot count as traversed; one missing child blocks its Part. |
| Ordered argument-unit traversal | One frontier and dependency-order scheduler | Attempting to select a later/easier unit while an earlier unit is unresolved fails. |
| Diagnosis before editing | Diagnosis-only lifecycle and hash guard | Any target mutation before `RENDERED_DIAGNOSIS_RECORDED` blocks and restores no state transition. |
| Exact rendered confusion anchors | Baseline render and diagnosis schema | Diagnosis without page/PDF hashes, pages inspected, and anchored questions fails. |
| 6--12 page coherent working unit | Packet preflight and natural-boundary reason | Paragraph-scale or oversized packets without an approved boundary reason are refused. |
| Rolling context | Preceding ending, complete unit, following opening in source and rendered form | Packet omission and wrong-page fixtures fail. |
| Rendered evidence after editing | Fresh render, readback, page manifest, four ledgers | Compile-only and selected-page mutants cannot advance. |
| No self-summary as evidence | Non-authoritative self-assessment field | Changing self-assessment alone cannot change state. |
| Semantic acceptance is not form completion | Separate fresh read-only verifier | Author readback alone, verifier abstention, stale hashes, or leaked desired verdict cannot accept a unit. |
| Removal, swap, entry, exit, promise, and distinct-contribution tests | Section anti-local gate | Missing test, unjustified order independence, retrospective entry, and orphan-source fixtures block. |
| Equation reader need and boundary | Equation-purpose gate | Correct-but-unmotivated and overclaiming-equation mutants block. |
| Technical content retained and layered | Content disposition and preservation map | Silent assumption/detail deletion blocks; legitimate relocation with a current map passes. |
| Whole-Part continuous reread | Part continuous-read state | Page-gap, reorder, stale-PDF, and entrance/exit-only fixtures block. |
| Cross-Part regression after every two Parts | Scheduler boundary after Parts 2, 4, 6, and final odd Part | Next Part or final read is unreachable while the cumulative regression is stale. |
| Complete-document read | Frozen, gap-free sequential read plus handoffs | Every page must appear once in order as primary coverage; overlaps do not substitute for missing pages. |
| Long-distance coherence comparison | Separate global comparison packet | Promise/payoff, terminology, claim-strength, timing, and conclusion mutants must be surfaced. |
| Independent reader and PI verdict | Separate terminal states | Neither reviewer can erase hard integrity vetoes; no program decision is reachable without both records. |
| Context-window and restart resilience | Durable SQLite state, fresh ephemeral workers, restart log, packet regeneration | Crash at every transition and compacted/restarted omission mutants must not advance stale state. |
| No optimization for the current dossier | Synthetic/historical development fixtures and held-out cross-genre fixtures | M7 quality and page changes are prohibited promotion criteria; no live document is edited before H8 and a separate PI decision. |
| No governance-artifact explosion | One database and three human-facing artifacts | Extra durable outputs require a reproduction, restart, integrity, or real decision need. |
| Infrastructure must earn its complexity | B0--C2 comparison and kill criteria | Retire or simplify if a size-matched static prompt or packet-only design performs equivalently. |

Audit verdict after this traceability pass:

```text
all discussed requirements represented in architecture,
state transitions, fixtures, and terminal semantics;
implementation remains unstarted and unproven;
H0 fixture freeze is the next valid frontier
```

## Immediate Next Action

Do not edit M7 or another live document. Review and freeze H0 using synthetic
and historical failure-derived fixtures. Implementation begins only after the
fixture set demonstrates that the proposed state fields and transitions are
necessary to detect named long-horizon failures.
