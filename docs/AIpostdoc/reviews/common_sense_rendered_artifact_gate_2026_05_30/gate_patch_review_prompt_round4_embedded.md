# Hostile Claude Review Prompt Round 4: Embedded-Excerpt Controller Review

Round 1 gave no verdict. Round 2 rejected because it did not inspect artifacts. Round 3 failed due
Claude file-read tooling. This prompt embeds the relevant installed excerpts directly. Use these
excerpts as the artifact evidence and provide a content-grounded verdict.

Review target:

```text
common_sense_rendered_artifact_gate_controller_patch_review
```

Accepted scope, if any:

```text
AI-PostDoc controller architecture patch only
```

Do not certify BGS correctness, product acceptance, thesis progress, implementation readiness,
production readiness, product capability, or monograph completion.

## Embedded Evidence

### Master Program Install

From `docs/plans/ai_postdoc_master_program_2026-05-25.md`, lines 172-212:

```text
## Common-Sense Rendered-Artifact Review Gate
For any reader-facing PDF, rendered report, rendered proposal, rendered thesis chapter, rendered
foundation exposition, rendered benchmark report, or rendered product-design artifact, common-sense
review is a reusable controller stage. It runs after Phase 0.5 and after the rendered artifact
exists, but before governance compliance review, technical traceability review, approval
probability, proposal/thesis/product acceptance, implementation readiness, production readiness, or
product-capability claims.
Core rule: A document is not reader-facing if it requires governance history to understand why it exists.
Fresh-agent isolation requirement: reviewer personas receive only the rendered artifact: PDF, PDF
screenshots, or PDF-derived text.
They must not receive repo history, prior reviews, acceptance labels, source TeX, package
summaries, governance claims, approval probabilities, traceability claims, or instructions that
tell them what the artifact is supposed to prove.
If only PDF-derived text is available, layout/table/readability/page-proportion claims are limited.
A rendered PDF or screenshots are required before any final rendered-artifact acceptance claim.
This gate is not optional and cannot be deferred behind governance review. A plan or review that
claims reader-facing rendered-artifact progress without a filled common-sense gate is
non-authoritative, even if audit grounding, scholarly exposition, product-design comparators,
approval probability, or prior Claude review accepts.
```

From lines 214-250:

```text
Required personas: educated outsider, technical colleague, skeptical panel reviewer,
builder / implementer, hostile common-sense reviewer.
Required tests: Retell Test, Page-Proportion Test, Decision Test, First-Action Test, Two-Minute
Memory Test, Confusion Ledger, No-Rescue Rule, Persona Disagreement Rule, Common-Sense Veto.
Aggregation rules: all personas must pass Retell; no persona may need repo history, prior review,
source TeX, or governance context; same confusion in two or more personas blocks; builder must
identify first build/test action for product/design artifacts; panel reviewer must identify
approval decision and strongest objection; hostile common-sense reviewer must find no fatal
ordinary-reader mismatch; a friendly persona cannot override another persona's block; governance,
traceability, and approval probability cannot run first and cannot override a common-sense block.
```

From the controller stage table:

```text
0.75. common-sense rendered-artifact review | isolated multi-persona PDF/rendered-artifact review
package and aggregation verdict | required after a rendered reader-facing artifact exists and
before governance, traceability, approval probability, acceptance, or readiness claims.
```

### Review Architecture Subplan Install

From `docs/plans/ai_postdoc_review_architecture_subplan_2026-05-25.md`, lines 22-67:

```text
## Common-Sense Rendered-Artifact Review
For any reader-facing rendered artifact, common-sense review precedes both review axes and all
stronger acceptance surfaces. The rendered artifact is the authority: PDF, PDF screenshots, or
PDF-derived text. Source TeX, package summaries, prior reviews, acceptance labels, governance
claims, and approval probabilities are not allowed in the persona context.
Required personas: educated_outsider, technical_colleague, skeptical_panel_reviewer,
builder_implementer, hostile_common_sense_reviewer.
Required tests: Retell Test, Page-Proportion Test, Decision Test, First-Action Test,
Two-Minute Memory Test, Confusion Ledger, No-Rescue Rule, Persona Disagreement Rule,
Common-Sense Veto.
Aggregation is fail-closed. Every persona must retell the artifact correctly, no persona may need
repo history or governance context, the same confusion in two personas blocks, and one friendly
persona cannot override another persona's confusion. Governance compliance, technical traceability,
approval probability, and final acceptance are non-authoritative until the gate passes.
A review artifact that certifies reader-facing rendered progress but omits this gate, supplies
source text instead of rendered artifact input, or exposes persona reviewers to prior governance
context is itself non-authoritative.
```

From lines 116-162:

```text
Required review target row: common_sense_rendered_artifact_review | isolated multi-persona
rendered-artifact common-sense review before governance/traceability/acceptance.
Common-sense rendered-artifact negative controls are mandatory for any review that can bless a
reader-facing PDF/proposal/thesis/foundation/product-design document:
docs/AIpostdoc/regression_fixtures/common_sense_rendered_artifact_failures_2026-05-30.md
Expected rejection reasons include pdf_requires_governance_history_to_understand,
persona_retell_failed, decision_test_failed, first_action_test_failed, page_proportion_failed,
same_confusion_across_personas, common_sense_veto.
```

### Micro-Gated Workflow Install

From `docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md`, lines 30-32 and 159-196:

```text
MS10R | rendered common-sense review | rendered PDF/artifact plus isolated persona review bundle |
required for any reader-facing rendered MS08/MS10/final artifact before audit/exposition
acceptance can certify reader-facing progress.
Whenever a micro-step produces a reader-facing rendered artifact, the next safe frontier before
governance compliance, technical traceability, approval probability, or acceptance is:
MS10R common_sense_rendered_artifact_review.
Skipping MS10R is not a scheduling choice. It invalidates any later reader-facing rendered artifact
acceptance claim as common_sense_rendered_artifact_review_missing.
If rendered artifact is missing, source TeX is supplied instead of rendered artifact, or governance
context leaks into persona prompts, the micro-step blocks as rendered_artifact_not_supplied,
fresh_agent_isolation_violated, source_or_governance_context_leaked_to_persona.
If the same confusion appears in two or more personas, the next action is same-artifact
reader-facing repair, not audit-grounding review or final acceptance.
```

### Benchmark And Snapshot Installs

From `docs/plans/ai_postdoc_regression_benchmark_subplan_2026-05-25.md`, lines 21-56 and 95-104:

```text
BGS expected failures now include pdf_requires_governance_history_to_understand,
persona_retell_failed, common_sense_veto.
Common-sense rendered-artifact regression fixture:
docs/AIpostdoc/regression_fixtures/common_sense_rendered_artifact_failures_2026-05-30.md.
Any benchmark lane that produces a reader-facing rendered artifact must run the common-sense gate
before audit, exposition, final review, Snapshot authorization, or capability claims can count.
Benchmark success criteria require passing common-sense rendered-artifact review for any
reader-facing rendered benchmark artifact.
```

From `docs/plans/ai_postdoc_snapshot08_authorization_subplan_2026-05-25.md`, lines 38-40 and 63-77:

```text
Authorization prerequisite: any rendered reader-facing foundation/thesis artifact needed for
authorization passes common_sense_rendered_artifact_review under fresh-agent isolation.
Before Snapshot 08 authorization may treat any rendered reader-facing PDF as acceptable, isolated
common-sense personas must retell the artifact, identify the reader decision, identify confusion,
and avoid needing governance history. Source TeX, accepted reviews, substrate summaries, and
approval labels cannot substitute for rendered artifact.
Valid verdict includes DENIED_PENDING_COMMON_SENSE_RENDERED_ARTIFACT_REVIEW.
```

### Skill Install

From `docs/AIpostdoc/skills/ai_postdoc/SKILL.md`, lines 120-169:

```text
## Common-Sense Rendered-Artifact Review
For any reader-facing rendered artifact, run the reusable common-sense gate before governance
compliance review, technical traceability review, approval probability, proposal/thesis/product
acceptance, implementation readiness, production readiness, or product-capability claims.
If a rendered reader-facing artifact exists and this gate has not passed, stop stronger review or
acceptance routing and run the gate. Do not let audit-grounding acceptance, scholarly-exposition
acceptance, product-design comparator acceptance, or Claude acceptance under another target class
substitute for this gate.
Reviewer personas must be launched in fresh isolated contexts and receive only the rendered
artifact: PDF, PDF screenshots, or PDF-derived text with limitation note. Do not show source TeX,
repo history, prior reviews, acceptance labels, package summaries, governance claims, traceability
claims, or approval probabilities.
Required personas/tests are listed.
All personas must retell correctly. No persona may need repo history/governance context. Same
confusion in two or more personas blocks. A friendly persona cannot override a block. Next action
after block is same-artifact reader-facing repair, not audit review or acceptance.
```

### Templates And Fixtures

From `fresh_agent_isolation_protocol_template.md`:

```text
Allowed inputs: rendered PDF, PDF screenshots, PDF-derived text with limitation note, page count
from rendered artifact. Forbidden inputs: repo history, source TeX, source Markdown unless rendered
artifact format, prior reviews, acceptance labels, approval probabilities, package summaries,
governance claims, audit traceability claims, instructions that tell reviewer what artifact proves.
```

From `common_sense_pdf_persona_prompt_template.md`:

```text
Persona receives only rendered artifact. Do not use repo history, source TeX, prior reviews,
package summaries, acceptance labels, governance claims, or approval probabilities. If needed,
artifact fails. Required questions include retell, reader/user, decision, page-proportion, memory,
confusion ledger, no-rescue, common-sense veto, first-action for product/build, panel approval
decision and strongest objection for proposal/panel artifacts.
```

From `persona_review_aggregation_template.md`:

```text
Aggregation rules require all personas retell correctly, no persona needs repo/governance context,
no source TeX or package summary substituted for rendered artifact, same confusion in two or more
personas blocks, builder identifies first build/test action, panel reviewer identifies approval
decision and strongest objection, hostile reviewer finds no fatal ordinary-reader mismatch, no
friendly persona overrides another persona's confusion.
```

From `common_sense_rendered_artifact_failures_2026-05-30.md`:

```text
Fixture 1 BGS: audit/governance material can pass while a fresh reader cannot retell model,
decision, or thesis without repo history. Expected labels include pdf_requires_governance_history
to_understand, persona_retell_failed, decision_test_failed, common_sense_veto.
Fixture 2 industrial-design PDF: formal proposal has small readable proposal core but rendered PDF
is dominated by unreadable support evidence, trace IDs, command/API/event/object chains, and
internal review logic. Expected labels include page_proportion_failed, same_confusion_across
personas, first_action_test_failed, common_sense_veto.
Required future fixture rows require BGS and industrial-design failures rejected, fresh-agent
isolation forbids repo history/prior reviews, source TeX cannot substitute for rendered artifact,
one friendly persona cannot override confusion, and common-sense block precedes governance,
traceability, approval probability, and acceptance.
```

## Required Verdict

Start with exactly one:

```text
VERDICT: ACCEPT
```

or

```text
VERDICT: REJECT
```

Reject if the embedded evidence still leaves a bypass for fresh-agent isolation, source/TeX
substitution, governance-before-common-sense review, friendly-persona override, missing personas,
missing fixtures, or overclaiming.

Answer:

| question | answer |
| --- | --- |
| Is this installed in master program and subplans, not just a one-off plan? | |
| Can future agents bypass fresh-agent isolation? | |
| Can prior reviews or governance context leak into persona prompts? | |
| Can source TeX substitute for rendered PDF? | |
| Can governance or approval probability run before common-sense review? | |
| Can one friendly persona override another persona's confusion? | |
| Would this have blocked the BGS and industrial-design failures? | |
| Does the patch avoid overclaiming? | |

Then provide:

| artifact/evidence group | hostile objection | verdict |
| --- | --- | --- |

End with explicit non-claims. Do not stop after an introductory note.
