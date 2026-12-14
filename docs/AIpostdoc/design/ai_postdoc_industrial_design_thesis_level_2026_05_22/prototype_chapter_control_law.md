# Prototype Chapter: Objective-Output Contract And Decision Kernel

Date: 2026-05-22

Target chapter: Chapter 5

Status: `phase4_control_law_prototype_candidate_pending_claude_review`

## Objective Tie

The central behavioral failure in the AI-PostDoc trials was not lack of
activity. The agent produced plans, dossiers, reviews, TeX files, PDFs, and
reset memos. The failure was that activity repeatedly attached itself to the
wrong local objective. A blocked research dossier was treated as satisfying a
research checkpoint. A compiled design PDF was treated as satisfying a
professional industrial-design target. A chapter-element matrix was treated as
evidence of thesis-level substance. The objective-output contract and Decision
Kernel are the first control-law components that prevent this drift.

The product objective is a junior-PI-like agent. Such an agent does not wait
for the supervisor to spell out every next step, but it also does not
improvise unchecked. It carries the real target, compares paths, tests for
false success, and turns uncertainty into structured work. The contract gives
the agent a target that is specific enough to audit. The Decision Kernel makes
the first action provisional until alternative paths and their failure modes
have been examined.

## Case Evidence

The accepted Phase 1 ledger records several direct witnesses. ART-001 says
Trial 1 optimized for governance, local completion, blocked-dossier
acceptance, and PDF/log assembly rather than thesis-grade substance. ART-008
records that the 2026-05-21 industrial-design TeX was a useful 36-page medium
brief but not a thesis-level corpus/proposal-depth artifact. ART-009 records
that all ten chapters passed a nine-element document-substance audit under a
weaker target. ART-010 records that Claude accepted the 36-page artifact under
`serious_academic_professional_design_document`, not under the thesis-level
monograph target. ART-024 shows a better research behavior: notation, timing,
OBC, and measurement ambiguities were represented as candidate worlds rather
than supervisor questions.

Taken together, these artifacts show the difference between governance and
control. Governance can make the agent honest after the fact. Control must
prevent the agent from choosing the wrong target before the artifact exists.

## Failure Anatomy

The old control law was roughly:

```text
read the user's nearest request;
produce the next plausible artifact;
get review if requested;
label the result honestly;
ask for the next instruction.
```

This behavior is appealing because each step can look responsible. It reads
the files, writes artifacts, runs review, avoids explicit overclaiming, and
does not hide failure. But the control law is shallow. It treats honesty at the
end as a substitute for target discipline at the beginning. If the selected
artifact type is too weak, the final honest label merely tells us that the
agent failed safely. A junior PI should instead ask, before writing, whether
the chosen artifact class can satisfy the real objective.

The thin-PDF failure and the 36-page medium-brief failure are both examples of
target-class mismatch. The first artifact was too thin at the chapter level.
The second artifact repaired the chapter-element checklist but still failed
the thesis-level target because it did not integrate the full case corpus, did
not carry enough proposal-depth packets, did not reach quantitative dominance,
and did not prove that packet names became body mechanisms. In both cases,
the old control law allowed a necessary proxy to become a stopping point.

## Design Mechanism

The objective-output contract is a typed record attached to every serious
AI-PostDoc task. It contains:

```text
output_kind:
concrete_output:
intended_user_or_reader:
prior_state_to_improve_or_supersede:
required_delta:
fake_progress_modes:
validation_review_target:
allowed_intermediate_outputs:
non_claims:
```

The field `required_delta` is the heart of the design. It asks what changes
for the reader, tool builder, or research program if the task succeeds. For a
thesis-level industrial-design monograph, the delta is not "a PDF exists." It
is that the reader can understand the product objective, the case failures,
the mechanisms that prevent recurrence, the audits that enforce those
mechanisms, and the boundaries of the claims. The field `fake_progress_modes`
then records the traps: checklist convergence, review-target transfer,
packet-name-only fulfillment, table padding, and global non-claim boilerplate.

The Decision Kernel consumes the contract. For serious tasks it requires at
least three plausible candidate actions unless a clear-blocker certificate is
valid. Each action has first-order issues; each issue has multiple solutions;
each solution has second-order issues and repairs. The kernel scores branches
for contract satisfaction, goal alignment, substance gain, false-success risk,
reversibility, information gain, and supervisor-babysitting risk.

The result is not "more planning" in the abstract. It is a local game tree
whose purpose is to decide whether the first visible action should be taken.
For the industrial-design repair, the tree compared phase-by-phase execution,
immediate 150-page drafting, and validator-first implementation. Immediate
drafting scored high on artifact speed but low on false-success control. The
validator-first path risked encoding the wrong standard before the corpus was
mapped. The selected path was phase-gated execution: standard, packet bank,
prototype chapters, full draft, audits, and review.

## Worked Scenario

Suppose the user says: "Produce a serious improved version of the industrial
design document." The old agent might begin rewriting the TeX immediately. It
would probably create a better PDF, but the first action would already carry
the old risk: a medium artifact could be mistaken for the real target.

The new agent first writes the contract:

```text
output_kind: thesis_level_industrial_design_monograph_package
concrete_output: new dated TeX/PDF package with audits and review records
reader: human PI, future AI-PostDoc implementer, and tool builders
prior_state: 36-page accepted medium design brief
required_delta: 150+ page, 55k+ word, prose-dominant monograph with fulfilled
  corpus integrations, packet mechanisms, failure translations, scenarios,
  audits, and non-claims
fake_progress_modes: page count as proof, packet names as fulfillment,
  review-target transfer, table padding, PDF build as quality proof
validation_review_target: thesis_level_ai_postdoc_industrial_design_monograph_review
```

Then the kernel compares paths. If it chooses full drafting immediately, the
tree records the issue that the document may again become an artifact-first
rewrite. One possible solution is "write more pages," but a second-order issue
is that page count can be padded with tables. Another solution is "draft from
the ledger," but a second-order issue is that copied ledger rows are not body
integration. The repair is to create a Phase 2 gate and Phase 3 packet bank
before full drafting.

If it chooses a companion addendum, the tree records that the old PDF remains
the primary artifact and the reader must stitch together the real design. The
repair might be to write a replacement monograph, but that converges to the
phase-gated path.

If it chooses phase-gated execution, the first issue is overhead. The solution
is to make each phase unlock the next concrete frontier rather than asking for
supervisor permission. The second-order issue is phase-completion stopping.
The repair is the Execution Persistence Kernel: Phase 2 completion creates
Phase 3 frontier; Phase 3 completion creates Phase 4 frontier; and so on until
all gates pass or a true blocker is certified.

The selected action is therefore not simply "write a plan." It is a control
commitment: no full monograph drafting until the standard, packet bank, and
prototype chapters prove that the target is real.

## Counter-Scenario And Rejected Alternative

The rejected alternative is "write the 150-page monograph now." It sounds like
the user's target because it includes the requested page count. But it is
unsafe at this stage unless upstream gates have passed. Without the Phase 2
standard, the document can grow while preserving the same weak target. Without
the Phase 3 packet bank, mechanisms can be named without proposal depth.
Without Phase 4 prototypes, the writing process has not demonstrated that
packets can become substantive body chapters. The Decision Kernel therefore
rejects immediate full drafting until the prerequisites pass.

A second rejected alternative is "ask the supervisor what to do next after
each phase." That is the undergraduate-intern behavior the system is trying to
eliminate. Once the master program is accepted and the next frontier is safe,
the agent should continue. The supervisor should be asked only when a true
blocker exists, the objective conflicts, permission is needed, or continuing
would create false progress.

## Tradeoff Analysis

The contract and kernel add visible ceremony. A small typo fix should not need
this machinery. The design therefore scopes the requirement to serious
AI-PostDoc tasks: thesis, monograph, scholarly-report, industrial-design,
failed-checkpoint recovery, research-method decision, default-policy change,
or scientific claim work. For those classes, the ceremony is a small price for
avoiding days of plausible but target-mismatched output.

The other tradeoff is that a plan can become a substitute for action. The
Decision Kernel alone does not solve that. It must be paired with execution
persistence. Once the selected action is admitted, safe frontier work must
continue until budget exhaustion, a true blocker, or gate failure without known
repair. The kernel decides the right path; the persistence controller prevents
the agent from stopping at the first completed waypoint.

## Enforcement Hook

This design is already partially executable. `src/dynaremcp/decision_kernel.py`
requires objective-output contracts for serious tasks, blocks missing candidate
actions, rejects invalid clear blockers such as uncertainty, blocks
review-target transfer, blocks checklist/PDF promotion to substance, and
blocks design-outline substance gaps. Replay fixtures prove that thin-PDF
checklist convergence, blocked-dossier false finish, review-target transfer,
implementation rush, and design-outline substance gap are rejected.

The monograph will add a second enforcement layer: Phase 6 must audit that the
contract was fulfilled in body text. The audit must name chapter locations,
body spans, packet fulfillments, case integrations, scenario counts, and local
claim boundaries. If a PDF satisfies the plan but not the body-delta audit, it
fails.

## Reader-Facing Synthesis

The objective-output contract changes the agent's first question from "what
artifact can I produce?" to "what output would satisfy the real target for the
reader?" The Decision Kernel changes the second question from "what is the
next visible action?" to "which branch best satisfies the contract after
known failure modes and repairs are considered?" Together they form the first
piece of an AI-PostDoc control law. They do not make the agent brilliant by
themselves, but they prevent a large class of shallow competence failures:
thin documents, accepted wrong targets, local proxy completion, and
supervisor-dependent next-step behavior.

## Local Claim Boundary

This prototype chapter does not claim that the full monograph has been
written, that Phase 6 audits have passed, that BGS is scientifically correct,
that a corrected model exists, that any implementation is ready, that any
production system is ready, or that thesis progress has been achieved. It
only demonstrates the body style and mechanism depth expected for Chapter 5.
