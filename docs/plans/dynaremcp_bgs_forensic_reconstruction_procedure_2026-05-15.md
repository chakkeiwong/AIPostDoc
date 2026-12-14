# BGS Forensic Model Reconstruction Procedure

Date: 2026-05-15
Purpose: governing procedure for the BGS three-MCP real-test pilot after Phase 3a-3d.

## Core Frame

This pilot is not replication engineering. It is forensic model reconstruction from unreliable
research artifacts.

Treat each artifact as a witness:

- published paper and appendices,
- extracted PDF text and page images,
- YAML/pydsge implementation,
- metadata and repository listings,
- related literature,
- future Dynare/TFP diagnostics.

No witness is ground truth by itself. The pydsge implementation currently should be treated as
non-running and possibly buggy until separately proven. A paper equation can be wrong; a code
equation can be wrong; both can be wrong in different ways.

## Reconstruction Loop

For each model block:

1. Record witnesses with provenance and reliability grade.
2. Derive the block from primitives where possible.
3. Form competing worlds:
   - literal paper world,
   - derivation-from-primitives world,
   - code/YAML world,
   - standard-literature world,
   - implementation-shortcut world,
   - paper-error/code-bug world.
4. Write explicit assumptions, mappings, and equations for each world.
5. Test worlds by:
   - algebraic equivalence,
   - dimensional consistency,
   - timing/state consistency,
   - steady-state/log-linearization consistency,
   - model closure,
   - comparison with related literature,
   - later Dynare/TFP diagnostics when justified.
6. Reject only the tested world/mapping, not the whole paper or code, unless all reasonable worlds
   fail.
7. Promote a surviving or dominant world only when the evidence and tests support it.
8. Implement only after a closed surviving world or deliberately reduced closed world exists.

## Entrepreneurial Forensic Researcher Rule

The agent should not behave like a passive implementation checker. It should behave like an
entrepreneurial forensic researcher: when evidence is incomplete, it turns the gap into a bounded
research action.

Default behavior:

- Do not stop because a primitive derivation is required.
- Do not stop because multiple worlds survive.
- Do not stop because the paper and code disagree.
- Do not stop because a branch is not yet executable.
- Do not stop because there are several safe, sensible next actions.

Instead, automatically:

1. Open or update a problem card.
2. Search existing local witnesses.
3. Form competing worlds.
4. Create a derivation task card.
5. Derive the relevant primitive artifact if possible.
6. Run allowed algebra, dimensional, timing, closure, or witness-consistency tests.
7. Update problem cards, branch cards, and learning notes.
8. Continue to the next highest-value local forensic action.

Safe-action queue:

If the next work could be phrased as "A or B or C", first ask whether A, B, and C are safe and
non-mutually-exclusive. If they are, the agent must turn them into a bounded queue instead of asking
the human to choose. Rank queued actions by dependency order, shared information value, and risk:
run cheap consistency checks first, then shared evidence collection, then derivation/assumption-node
expansion, then diagnostic runtime/data checks, then tool-design harvesting. Update the ledgers after
each queue item. Stop only if a real veto fires or the remaining queue items require new permission
or mutually exclusive economic commitments.

Post-doc mode:

- If the next action needs bounded public external evidence, collect it with citations and write a
  report for later human review.
- If the next action needs a hidden economic assumption, make the assumption explicit and turn each
  plausible assumption set into a tree node.

Stop only when the next action would require private or restricted material, cloning, installing,
external runtime execution, large data downloads, destructive repo actions, untraceable assumptions,
or a stronger claim than the evidence supports.

Review debt is not a stop condition. Timing choices, signs, normalizations, units, closures,
measurement conventions, and economic interpretations often need principal-investigator review
before they can become final claims. The agent should record that need as review debt, then continue
with explicit candidate worlds and bounded tests. Only `hard_blocked` items stop execution.

## External Evidence Ledger

When external evidence is collected, record:

- `evidence_id`;
- URL or source locator;
- citation fields;
- access date;
- source type: paper, appendix, documentation, source snippet, metadata, data documentation,
  literature, or other;
- hash if a file is downloaded;
- summary of the relevant evidence;
- reliability grade;
- linked problem ids, branch ids, and derivation task ids;
- interpretation limits.

Bounded public evidence collection is allowed by default. Cloning repositories, installing packages,
running external code, executing pydsge, downloading large datasets, or using private credentials is
not included in this default.

## Assumption Nodes

When an economic assumption is missing or hidden:

1. Name the assumption gap.
2. Formulate a finite set of explicit assumption worlds.
3. Attach each assumption set to problem cards and branch cards.
4. Derive consequences for each assumption set.
5. Test each assumption set where possible.
6. Mark statuses: `assumption_world_survived`, `assumption_world_rejected`, or
   `assumption_world_untested`.
7. Carry surviving assumption worlds into the final LaTeX report.

## Derivation Task Card Schema

Every automatic primitive-derivation continuation should record:

- `task_id`;
- `problem_ids`;
- `branch_ids`;
- `primitive_target`;
- `witnesses`;
- `candidate_worlds`;
- `assumptions`;
- `symbol_mappings`;
- `timing_mappings`;
- `tests_planned`;
- `tests_run`;
- `surviving_worlds`;
- `rejected_worlds`;
- `blocked_tests`;
- `tool_lessons`;
- `next_forensic_action`.

## Final LaTeX Academic Reconstruction

Governing standard:

- `docs/plans/dynaremcp_bgs_thesis_standard_governance_2026-05-16.md`
- The governance file is controlling for the final monograph. If this procedure appears weaker, the
  governance file overrides it.

The exploratory work must culminate in a detailed LaTeX academic reconstruction:

- `04_model_note/final_bgs_forensic_reconstruction_report.tex`;
- `04_model_note/final_bgs_forensic_reconstruction_report.pdf` if LaTeX builds.

This report must be written for a human academic reader, not for the machine. It should be
self-contained for a macro-finance reader who knows DSGE methods but has not followed the pilot. It
must explain the original model, the economic mechanism, notation, timing, normalizations, and the
meaning of every disputed equation before presenting the forensic evidence. It may be long. A
full-length thesis-style report, including hundreds of pages of derivations, witness comparisons,
branch alternatives, appendices, and test evidence, is acceptable when that length improves
auditability and future implementation.

Use an academic monograph structure with chapters. Do not use a flat issue-log structure as the
main report. Every substantive claim must be either proved, cited, diagnostic-only, conjectural,
review debt, or blocked. The claim status should be visible to the reader in the surrounding prose,
proposition heading, or annotation table.

Review debt discipline:

- `review_debt` is not acceptance.
- A chapter with material review debt is `draft_with_review_debt`,
  `blocked_pending_derivation`, `blocked_pending_evidence`, or
  `blocked_pending_human_judgment`.
- Do not mark a report or chapter as final because it improved over the previous artifact.
- Do not use LaTeX build success as evidence of thesis adequacy.
- Independent adversarial critic review is required before any thesis-grade acceptance claim.

Required narrative structure:

1. Executive academic summary.
2. Self-contained summary of the original paper's model and mechanism.
3. Notation, timing, normalization, and measurement guide.
4. Corrected annotated candidate model, or partial candidate frontier if a full candidate is not
   justified.
5. Proposition-proof sections for each substantive doubt.
6. Alternative-world sections for unresolved branches.
7. Dynare `.mod` path if justified, or precise reason no path is currently workable.
8. TFP/likelihood/filter readiness status.
9. Human-intervention checklist.
10. Tool-design lessons.

For every substantive doubt, avoid bare internal labels. A section title such as `C.75 sign issue`
is insufficient. The report must translate it into the reader-facing mathematical question, for
example: "Does the household discount-factor identity imply a negative deposit-rate term in the
log-linear pricing equation?" Then it must state a proposition, list assumptions, give the proof or
derivation, show alternative surviving worlds if any, and state the candidate conclusion.

Machine artifacts remain necessary but should be appendices or cited sources: evidence ledgers,
problem cards, derivation task cards, branch cards, scorecards, process logs, blocked tests, and MCP
gaps. The main text should read like an annotated technical monograph or thesis, not like a JSON
ledger rendered into LaTeX. Do not shorten by deleting derivations, alternative worlds, evidence, or
blocked-test explanations; move bulky material to appendices when needed.

If a draft lacks self-contained exposition, primitive derivation, page evidence, citation support,
equation-by-equation status, or implementation-readiness logic, create and execute a corresponding
proof/evidence work package. Do not smooth the prose and call the gap review debt unless no allowed
forensic action remains.

## Claim Discipline

Allowed claims:

- `witness_recorded`: source captured, no truth claim.
- `world_formulated`: candidate world specified enough to test.
- `world_supported`: a test supports the world.
- `world_rejected`: a test rejects the world under stated assumptions.
- `surviving_world`: still plausible after current tests.
- `dominant_world`: strongest current reconstruction.
- `review_debt`: later human review needed before final claim, implementation, or publication, but
  exploratory testing can continue.
- `hard_blocked`: no allowed next forensic action remains without crossing a safety, permission, or
  overclaim boundary.
- `paper_error_candidate`: paper-correct worlds failed.
- `code_bug_candidate`: code-correct worlds failed.
- `unresolved_crossworld`: multiple worlds survive.

Forbidden shortcuts:

- Do not ask only "what did the author intend?"
- Do not use non-running code as a reference implementation.
- Do not turn a paper/YAML match into proof.
- Do not turn one failed mapping into an author error.
- Do not implement to hide unresolved economics.
- Do not accept a chapter with material review debt.
- Do not accept relative improvement as thesis-grade success.
- Do not skip independent critic review.

## Current State After Phase 3d

Phase 3d proved many explicit mappings and rejected several specific literal mappings. It did not
support a candidate author error. Remaining blockers:

- C.80 OBC/ZLB semantics need pydsge/OBC evidence or an independently derived complementarity
  representation.
- C.76 banking net-worth law needs a reliable transcription and primitive derivation; literal
  gamma scaling failed under the tested mapping.
- C.56 now has a candidate YAML line 35 counterpart from Tree Search Iteration 1; the mapping is
  unvalidated and needs household portfolio FOC derivation.
- Appendix A formula mappings are strong, but sample/source/date/missingness semantics remain
  unresolved.

## Next Best Work

The next phase should automatically derive the highest-value missing primitive artifacts and use the
paper/YAML as witnesses. Do not start by fixing pydsge. Do not start by writing final Dynare. Start
by constructing and testing derivation task cards for C.80, C.76, and C.56; only then decide whether
another diagnostic branch iteration is justified.
