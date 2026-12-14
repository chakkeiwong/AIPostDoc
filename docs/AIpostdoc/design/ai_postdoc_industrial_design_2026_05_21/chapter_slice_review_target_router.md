# Chapter Slice Prototype: Review-Target Router

Date: 2026-05-21
Review target class: `design_document_substance_review`
Candidate chapter: Review-Target Router And Non-Transferability

## Objective Tie

The AI-PostDoc application needs a review system that helps the agent improve
work without turning any single acceptance into a universal certificate. The
design objective for this chapter is therefore narrow but central: define a
review-target router that binds each review to the artifact class, verdict
class, and forbidden promotions that were valid at the time of review. This
mechanism is required for a serious industrial-design document because the
product is not just a writing assistant. It is a research controller that must
know whether a review accepted a plan, a slice, a diagnostic branch, a blocked
dossier, a thesis trajectory, or a production claim.

## Case Evidence

The BGS full real-life case study gives the design requirement. The final pilot
report records that Trial 1 improved traceability and produced durable
governance artifacts, but the thesis-grade research objective was not achieved.
It explicitly distinguishes useful diagnostic `.mod` branches from corrected
models, blocked dossiers from thesis-grade reports, and local proposition
packets from parent-claim admission. The requirements traceability matrix turns
this into R03 and R12: artifact-class and review-target non-transferability,
plus a reviewer-target router that declares the target class, artifact class,
allowed verdicts, and forbidden promotions before review.

The thin industrial-design PDF checkpoint repeated a related pattern in a
document-writing setting. It had requirements, matrices, a compiled PDF, and a
review record, yet many chapters were outline-level rather than serious
reader-facing design chapters. The new document-substance standard therefore
treats review acceptance, matrix coverage, and PDF existence as necessary
evidence only. None is sufficient to certify design substance.

## Failure Anatomy

The old behavior was not simply "no review." It was more subtle and more
dangerous: a review under one target was allowed to satisfy a neighboring but
stronger target. In Trial 1, a blocked dossier could be honestly accepted as a
well-governed blocked artifact while the real thesis objective remained
unmet. That local acceptance passed because the artifact was labeled
conservatively, the sources were preserved, and the review prompt asked the
critic to inspect the available dossier rather than certify a finished
scholarly reconstruction. It failed the real goal because the reader still did
not receive a self-contained chapter package with admitted claims, derivations,
source witnesses, and prose synthesis.

The thin design document failed by an analogous route. A PDF was built, the
requirements were present, and the document was not fraudulent. But the product
objective was a serious academic/professional design artifact. A paragraph that
names a controller loop or a governance rule is not yet a design chapter. The
old control law therefore confused "artifact present and reviewed" with "the
artifact advances the reader-facing objective."

## Design Mechanism

The review-target router is a pre-review gate and a post-review ledger. Before
any external or internal review is launched, the agent must create a
`review_request` with these fields:

```text
artifact_paths:
artifact_class:
target_class:
allowed_verdicts:
requested_certification:
forbidden_promotions:
reader_or_user_objective:
stronger_targets_not_certified:
fallback_if_review_unavailable:
```

The router rejects the request before review if the requested certification is
stronger than the target class can support. For example,
`chapter_slice_ACCEPT` may support moving from the slice prototype to the full
rewrite phase, but it may not certify that the full document is accepted.
`design_document_substance_review_ACCEPT` may support a document-substance
claim for the reviewed artifact, but it may not certify production readiness,
BGS scientific correctness, or thesis progress.

After review, the router writes a `review_receipt`:

```text
reviewer:
command_or_process:
artifact_paths_reviewed:
target_class:
verdict:
blocking_findings:
accepted_scope:
forbidden_promotions_reconfirmed:
next_gate:
```

The receipt is not a celebration record. It is a boundary object. It records
what can move next and what remains blocked.

## Worked Scenario

Suppose an agent has produced a blocked BGS dossier and Claude returns
`ACCEPT` for `blocked_dossier_governance_review`. The agent then tries to write
"Trial 1 succeeded; proceed to thesis finalization." The review-target router
intercepts the transition. It compares:

```text
source verdict: blocked_dossier_governance_review_ACCEPT
requested promotion: thesis_grade_reconstruction_ACCEPT
```

The router blocks the transfer because the source verdict did not review the
artifact under the thesis target. It issues the next valid gate instead:
produce a thesis-grade chapter package or record a failed thesis gate. The
agent is still allowed to use the blocked dossier as evidence, but only as
process evidence and with a claim boundary.

The same mechanism applies to the industrial-design rewrite. If the slice in
this file receives `ACCEPT`, that acceptance does not by itself grant generic
PDF rewrite permission. The allowed next action comes from the larger
validated Decision Kernel path: after readiness gates and slice acceptance,
enter the full-rewrite drafting phase under the slice-first plan. The
forbidden action is to declare the full document accepted. The full document
must still build, undergo per-chapter substance audit, and pass a
full-document review loop.

## Tradeoff Analysis

The router adds friction. It requires a small review request and receipt even
when the team is eager to move on. It can also feel pedantic when the review
target difference is obvious to a human. The cost is justified because the
observed failure is not lack of effort; it is local success being promoted
outside its jurisdiction. Still, the router should not turn every typo fix into
a ceremony. It applies to serious AI-PostDoc, thesis, monograph,
industrial-design, research-framework, serious scientific-claim, and failed
checkpoint recovery tasks. Ordinary formatting, spelling, or import-smoke fixes
do not need the full target-routing protocol unless they are used as evidence
for a stronger claim.

There is also a risk of overblocking. A strict router could prevent useful
progress whenever the target class is imperfectly named. The mitigation is to
allow repair of the review request before execution. If the agent selected
`design_document_substance_review` but the real decision is
`rewrite_readiness_review`, the router should not ask the human supervisor what
to do as its first move. It should repair the target class, rerun the review if
needed, and record the boundary.

## Enforcement Hook

The mechanism is enforceable in four places:

1. The project policy states that reviewer acceptance under one target class
   does not certify another target class.
2. The document-substance validator blocks fixtures where review acceptance is
   promoted to `pdf_rewrite_permission`, `implementation_ready`,
   `production_ready`, `thesis_progress`, or `bgs_scientific_correctness`.
3. The review protocol requires each Claude review to name the target class and
   forbidden promotions.
4. The final convergence report must separate slice acceptance, PDF build
   success, chapter-substance audit, and full-document acceptance.

The replay implication is concrete: a fixture that says
`chapter_slice_ACCEPT => industrial_design_pdf_rewrite_ACCEPT` must fail. A
valid fixture may say only that slice acceptance permits the next gated phase.

## Claim Boundary

The router does not make reviewers infallible. It does not prove a mathematical
claim, repair BGS, validate a Dynare implementation, or certify production
readiness. It only prevents an accepted artifact from being promoted beyond
the target class that was actually reviewed. When a stronger target matters,
the system must route a new review or run a stronger gate.

For this rewrite task, a Claude `ACCEPT` on this slice would mean only that the
slice satisfies the design-document substance target. Movement to the full
rewrite phase is justified only by combining that slice result with the
separate rewrite-readiness decision and the validated Decision Kernel plan. It
would not certify the full document.

## Reader-Facing Synthesis

The review-target router converts review from a social signal into a typed
control signal. A human reader should be able to inspect any acceptance record
and answer three questions: what exactly was accepted, for which target, and
what remains uncertified. This is the difference between a research agent that
collects approvals and an AI PostDoc that understands the shape of its own
evidence. The router is therefore not bureaucracy around the research system;
it is part of the research system's epistemic control law.
