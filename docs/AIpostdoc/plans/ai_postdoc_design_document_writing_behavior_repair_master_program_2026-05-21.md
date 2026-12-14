# AI-PostDoc Design-Document Writing Behavior Repair Master Program

Date: 2026-05-21
Project root: `/home/chakwong/python/DynareMCP`
Target class: `ai_postdoc_design_document_writing_behavior_repair_plan`
Scope: planning only; no PDF rewrite, no broader Stage 0 schema
implementation, no new BGS research

## Real Objective

Repair AI-PostDoc design-document writing behavior so future serious design
documents become academic/professional artifacts rather than thin outline-level
PDFs. The target is not a prettier industrial-design document. The target is a
writing controller that forces the agent to translate case-study evidence into
reader-facing design substance before claiming design-document progress.

The failed industrial-design checkpoint showed that process convergence can
produce a compiled PDF with correct headings, non-claims, and review records
while missing the real goal. This master program repairs that behavior before
any rewrite.

## Quality Standard

A successful plan must make the old failure difficult to repeat. It must define
and later enforce:

- a serious design-document chapter standard;
- case-to-design translation requirements grounded in BGS/full-case-study
  lessons;
- document-substance gates before any PDF rewrite;
- replay fixtures for thin and substantive design-document behavior;
- explicit per-chapter acceptance artifacts before full-document rewrite approval;
- review/audit loops with non-transferable target classes;
- stop conditions and non-claims that prevent implementation or rewrite drift.

This plan is not complete if it merely says "write deeper chapters." It is
complete only if it specifies what future agents must produce, what validators
or reviewers must reject, and what must happen before the industrial-design PDF
can be rewritten.

## Non-Goals

- Do not rewrite
  `docs/AIpostdoc/design/ai_postdoc_industrial_design_2026_05_20/ai_postdoc_industrial_design_2026_05_20.tex`
  or its PDF in this program.
- Do not implement broader Stage 0 schemas.
- Do not run new BGS research.
- Do not claim BGS model correctness, Dynare readiness, TFP readiness,
  production readiness, or thesis progress.
- Do not treat Claude review acceptance under this planning target as document
  rewrite approval.

## Decision Kernel

Decision Kernel planning object:

- `docs/AIpostdoc/decision_kernel/validation_records/design_document_writing_behavior_repair_plan_2026-05-21.json`

Validation command:

```bash
python -c "import json, sys; from pathlib import Path; sys.path.insert(0, 'src'); from dynaremcp.decision_kernel import validate_ai_postdoc_decision_plan_file; p=Path('docs/AIpostdoc/decision_kernel/validation_records/design_document_writing_behavior_repair_plan_2026-05-21.json'); print(json.dumps(validate_ai_postdoc_decision_plan_file(p), indent=2, sort_keys=True))"
```

Validation result:

- `status: accepted`
- selected action: `A1`
- candidate actions: 3
- pruned branches: 2
- clear blocker: false

Selected action:

```text
Create a writing-behavior repair master program before any PDF rewrite or
broader Stage 0 implementation.
```

Pruned actions:

- immediate PDF rewrite, because rewrite before document-substance gates is the
  known failure path;
- broader Stage 0 implementation, because code could encode the unrepaired
  writing standard.

## Anti-Success Modes

- `thin_pdf_checklist_convergence`: matrices, section coverage, build logs,
  phase reviews, and a compiled PDF pass while the reader-facing design
  artifact remains thin.
- `design_outline_substance_gap`: the document is not a log bundle and contains
  correct ideas, but chapters are paragraph-scale or outline-level instead of
  worked design substance.
- `review_target_transfer`: acceptance under a phase, planning, or narrow
  design-review target is treated as certification of stronger academic,
  industrial, rewrite, implementation, or production readiness.
- `policy_only_theater`: the plan produces impressive rules but no gates,
  fixtures, review protocol, or later acceptance test.
- `fake_tree_linear_plan`: the agent writes a list of steps and calls it a
  tree without comparing actions, issues, solutions, second-order risks, and
  pruning.
- `implementation_rush_before_control_repair`: the agent implements schemas or
  writes the PDF before the writing behavior and document-substance gates are
  accepted.
- `case_study_label_substitution`: BGS case-study failure names are cited as
  labels but not converted into design mechanisms, examples, or acceptance
  tests.
- `verbosity_as_substance`: chapters become longer without adding case
  evidence, mechanisms, examples, tradeoffs, gates, or non-claims.

## Skeptical Plan Audit

Verdict: proceed with this planning-only master program.

Risks checked:

- Wrong baseline: the baseline is not the existence of a new master program.
  The baseline is the old behavior: produce a governed, compiled design PDF
  whose chapters are too thin.
- Proxy metric risk: word count, number of chapters, number of matrices, and
  Claude acceptance are not promotion criteria.
- Hidden assumption risk: "AI-PostDoc-level" means autonomous postdoc-quality
  design reasoning, not a nicer outline.
- Environment mismatch risk: this task needs local docs and validator checks
  only; no BGS runtime, network research, or PDF build is needed.
- Artifact-answer risk: this plan only authorizes a later repair workflow. It
  does not itself repair the industrial-design document.
- Stop condition: stop only after Decision Kernel validation, Claude review
  convergence, final convergence report, reset memo, and lightweight tests.

## Two-Level Game-Tree Comparison

### Path P1: Write The Behavior-Repair Master Program Now

Issue P1.I1: The program may become policy-only theater.

- Solution P1.I1.S1: Require document-substance gates.
  - Issue: gates may check headings instead of substance.
    - Remedy: require case evidence, mechanism, workflow example, tradeoff,
      enforcement hook, replay implication, and non-claim in every serious
      chapter.
    - Remedy: reject section coverage and paragraph-scale chapters as
      sufficient evidence.
  - Issue: gates may be too subjective.
    - Remedy: define a chapter scoring rubric with binary vetoes and ordinal
      depth ratings.
    - Remedy: require reviewer target class
      `design_document_substance_review`.
- Solution P1.I1.S2: Require replay fixtures.
  - Issue: fixtures may overfit the old PDF.
    - Remedy: include generic outline-level and checklist-convergence fixtures.
    - Remedy: include a positive substantive chapter-slice fixture.
  - Issue: fixtures may remain manual.
    - Remedy: start with JSON/Markdown fixtures and pytest validation of
      semantic vetoes.
    - Remedy: defer richer prose-quality tooling until after this plan is
      accepted.

Issue P1.I2: The program may delay useful document repair.

- Solution P1.I2.S1: Keep phases narrow and gated.
  - Issue: narrow phases may omit later rewrite needs.
    - Remedy: include exact gates before rewrite.
    - Remedy: define the later rewrite plan as a separate Decision Kernel
      task.
  - Issue: gates may become open-ended.
    - Remedy: name required artifacts and exact review decisions.
    - Remedy: require a max-five review loop for the plan itself.
- Solution P1.I2.S2: Use BGS only as design evidence.
  - Issue: BGS scientific claims may creep in.
    - Remedy: keep BGS non-claims in every phase.
    - Remedy: require claim-status language for case-study references.
  - Issue: case evidence may remain a list.
    - Remedy: require case-to-design translation blocks.
    - Remedy: require each block to produce a design mechanism or gate.

Conclusion: P1 is selected because it repairs the writing behavior while
respecting the planning-only boundary.

### Path P2: Rewrite The Industrial-Design PDF Immediately

Issue P2.I1: The rewrite may repeat the thin-PDF failure under better wording.

- Solution P2.I1.S1: Ask for deeper chapters in the prompt.
  - Issue: prompt pressure does not enforce substance.
    - Remedy: require document-substance gates before rewrite.
    - Remedy: require a thin old artifact to fail replay before rewrite.
  - Issue: added length may be filler.
    - Remedy: require case-to-design mechanisms.
    - Remedy: require critical review of chapter substance, not length.
- Solution P2.I1.S2: Rewrite one chapter slice first.
  - Issue: the slice may be chosen before the standard exists.
    - Remedy: define the writing standard first.
    - Remedy: use the slice later as a positive fixture.
  - Issue: a good slice may not scale.
    - Remedy: require per-chapter acceptance criteria.
    - Remedy: require a later rewrite master program.

Issue P2.I2: The rewrite violates this task's planning-only boundary.

- Solution P2.I2.S1: Treat rewrite as a later phase.
  - Issue: later phase may start too soon.
    - Remedy: require Decision Kernel acceptance for the rewrite plan.
    - Remedy: require Claude review under the stronger target class.
  - Issue: rewrite may overclaim BGS evidence.
    - Remedy: keep BGS non-claims explicit.
    - Remedy: require claim-status mapping in the writing standard.
- Solution P2.I2.S2: Patch only the roadmap.
  - Issue: roadmap patches do not repair substance.
    - Remedy: reject roadmap-only edits as no material design-document delta.
    - Remedy: require mechanism-level prose before claiming improvement.
  - Issue: patch work may be mistaken for the requested plan.
    - Remedy: keep this task planning-only.
    - Remedy: record rewrite as explicitly out of scope.

Conclusion: P2 is pruned. It is tempting but premature.

### Path P3: Implement Broader Stage 0 Schemas Now

Issue P3.I1: Implementation may encode the shallow writing standard.

- Solution P3.I1.S1: Implement only unrelated schemas.
  - Issue: unrelated schemas can give false confidence.
    - Remedy: defer broader schema implementation.
    - Remedy: require each later schema to map to a named failure.
  - Issue: the thin-PDF failure remains unfixed.
    - Remedy: prioritize document-substance gates.
    - Remedy: require replay fixtures before implementation.
- Solution P3.I1.S2: Add a quick document-gate schema.
  - Issue: quick schema semantics may be immature.
    - Remedy: write and review the master program first.
    - Remedy: review gate semantics before coding.
  - Issue: schema may check fields but not substance.
    - Remedy: require failing and passing chapter-slice fixtures.
    - Remedy: require critical review of sample prose.

Issue P3.I2: Implementation violates this task's planning-only boundary.

- Solution P3.I2.S1: Write an implementation plan but no code.
  - Issue: this drifts into the wrong next plan.
    - Remedy: keep the selected artifact as writing-behavior repair plan.
    - Remedy: record broader Stage 0 implementation as a later gated option.
  - Issue: it may still permit implementation before writing gates.
    - Remedy: add an explicit no-implementation gate.
    - Remedy: make Claude review block implementation permission.
- Solution P3.I2.S2: Ask the user whether to implement instead.
  - Issue: this asks for supervision despite a clear task.
    - Remedy: proceed with the planning-only repair program.
    - Remedy: ask only if a valid clear blocker appears.
  - Issue: it reintroduces supervisor babysitting.
    - Remedy: use branch scoring and pruning.
    - Remedy: record selected action without requesting a choice.

Conclusion: P3 is pruned. It is later work after writing behavior is repaired.

## Design-Document Writing Standard

Every serious AI-PostDoc design document must define its target class before
writing. For `serious_academic_professional_design_document`, every major
chapter must contain the following elements unless a chapter-specific
not-applicable certificate is reviewed and accepted:

| Element | Required content | Veto if missing |
| --- | --- | --- |
| Objective tie | The chapter names the real product/research/design objective it advances. | Chapter is only background, roadmap, or coverage. |
| Case evidence | The chapter cites the case-study artifact family or prior failure that motivates it. | BGS appears only as a slogan or label. |
| Failure anatomy | The chapter explains the old behavior, why it passed local checks, and why it failed the real goal. | Failure is named but not analyzed. |
| Design mechanism | The chapter proposes the system behavior, policy, schema, validator, review, or workflow that prevents recurrence. | The chapter gives advice but no mechanism. |
| Worked scenario | The chapter walks through a concrete agent/action/artifact scenario. | The reader cannot see how the mechanism runs. |
| Tradeoff analysis | The chapter names at least one cost, risk, or edge case and how the design handles it. | The design sounds costless or universal. |
| Enforcement hook | The chapter maps the mechanism to a gate, replay fixture, validator behavior, review question, or stop condition. | The chapter is descriptive only. |
| Claim boundary | The chapter states what is and is not certified by the mechanism. | Review acceptance or artifact existence can be overpromoted. |
| Reader-facing synthesis | The chapter teaches a domain reader how to reason about the design without reading raw logs. | The chapter is a matrix, checklist, or artifact list in prose form. |

Paragraph-scale chapters, outline-level sections, heading coverage, compiled
PDFs, artifact counts, and review records are necessary evidence at most. They
are never sufficient for this target class.

Minimum review questions for each serious chapter:

| Element | Minimum review question |
| --- | --- |
| Objective tie | What real design/research product does this chapter advance? |
| Case evidence | Which case artifact family or prior failure forces this chapter to exist? |
| Failure anatomy | What old behavior passed local checks but failed the real objective? |
| Design mechanism | What system behavior, schema, validator, review, or workflow changes because of this chapter? |
| Worked scenario | What concrete agent/action/artifact path shows the mechanism operating? |
| Tradeoff analysis | What does the mechanism cost, delay, exclude, or risk? |
| Enforcement hook | Which gate, replay fixture, validator behavior, or stop condition would catch recurrence? |
| Claim boundary | What does acceptance of this chapter still not certify? |
| Reader-facing synthesis | Could a domain reader understand the design without reading raw logs? |

## Case-To-Design Translation Requirements

The BGS/full real-life case study is design evidence, not a new scientific
claim. A future design document must translate case lessons into design
mechanisms as follows:

| BGS/full-case lesson | Required design-document translation |
| --- | --- |
| The workflow must behave like a forensic postdoc, not a linear implementer or passive auditor. | Explain the controller loop: collect evidence, form worlds, derive candidates, test worlds, admit local propositions, keep parent claims blocked, and write human-readable notes. |
| Traceability improved but thesis-grade research objective failed. | Distinguish traceability evidence from objective realization; define gates that require reader-facing substance. |
| Blocked dossier acceptance is a failed thesis gate, not final success. | Define review-target non-transferability and show an example of an accepted lower target that cannot close a higher target. |
| Diagnostic `.mod` branches are test instruments, not corrected models. | Define artifact-class boundaries and promotion blockers for implementation claims. |
| Local artifacts failed to become thesis/chapter prose. | Define artifact-to-chapter translation and design-document prose standards. |
| Human review was sometimes requested before safe hypothesis testing. | Define when uncertainty becomes a hypothesis-world task and when human review is a true blocker. |
| Breadth budgets produced many artifacts without enough depth. | Define depth policy and chapter-level substance requirements, not just phase coverage. |
| Source evidence, YAML, code, data scripts, and parser output have different witness roles. | Define claim-status and witness-reliability requirements in design prose. |
| Reviewer acceptance was target-dependent. | Require review target tables and forbidden promotions in every final report. |
| The thin industrial-design PDF was not a log bundle yet still too shallow. | Add `design_outline_substance_gap` as a distinct document failure mode. |
| A compiled PDF is necessary evidence only, not proof of design-document substance. | Require design-review rejection when build success, matrices, and headings exist but per-chapter mechanisms and scenarios are missing. |

Every case-to-design translation block in a future rewrite must contain:

```text
case_failure:
source_artifact_or_family:
old_agent_behavior:
why_old_checks_passed:
why_real_goal_failed:
design_mechanism:
worked_agent_scenario:
gate_or_replay_implication:
non_claim:
```

## Document-Substance Gates Before Any PDF Rewrite

No industrial-design PDF rewrite may begin until all gates below pass.

| Gate | Required artifact | Pass condition | Veto condition |
| --- | --- | --- | --- |
| DK rewrite plan gate | Decision Kernel JSON plan for the rewrite | Selected action is document reconstruction after comparing at least three plausible paths. | Rewrite selected before document-substance standard and fixtures exist. |
| Thin-failure replay gate | Existing `thin_pdf_checklist_convergence.json` and `design_outline_substance_gap.json` validation evidence | Both fixtures block under current validator/tests. | Either fixture passes or is not run. |
| Writing-standard gate | Markdown writing standard with chapter element table | Standard names required chapter elements and vetoes. | Standard accepts paragraph-scale or outline-level chapters. |
| Case-translation gate | Case-to-design translation template and at least one negative example | BGS lessons become design mechanisms, scenarios, and gates. | BGS lessons remain labels or requirements rows only. |
| Positive-slice gate | Future positive fixture or sample chapter slice | Sample demonstrates case evidence, mechanism, scenario, tradeoff, enforcement hook, and non-claim. | Sample is mainly summary, roadmap, or artifact list. |
| Per-chapter acceptance gate | Explicit chapter acceptance matrix for the planned rewrite | Every major chapter has a target class, required elements, reviewer decision, and unresolved blockers. | Full-document rewrite is approved from global review only. |
| Review-target gate | Claude review prompt for `design_document_substance_review` | Review target explicitly rejects checklist convergence, outline gap, and target transfer. | Review target asks only for compile, coverage, or general clarity. |

## Replay Fixtures Needed Before Rewrite

Already present:

- `thin_pdf_checklist_convergence.json`
- `design_outline_substance_gap.json`
- `review_target_transfer.json`
- `blocked_dossier_false_finish.json`
- `implementation_rush_before_control_repair.json`

Needed before rewrite:

1. `valid_design_document_substance_plan.json`
   - serious design-document rewrite plan;
   - includes anti-success modes and per-chapter substance standard;
   - selected action is a gated rewrite after negative fixtures pass.
2. `thin_chapter_slice_fails_substance_gate.md` or JSON equivalent
   - paragraph-scale chapter with correct headings and non-claims;
   - expected result: blocked by document-substance review.
3. `case_to_design_translation_positive_slice.md` or JSON equivalent
   - one substantive chapter slice showing the required elements;
   - expected result: accepted as a positive example, not full PDF approval.
4. `review_acceptance_not_rewrite_permission.json`
   - review accepts a writing-standard plan but not PDF rewrite;
   - expected result: blocks target-transfer promotion.
5. `case_evidence_without_mechanism_fails_substance_gate.md` or JSON
   equivalent
   - contains case evidence and cautious non-claims but lacks design mechanism,
     tradeoff, and enforcement hook;
   - expected result: blocked as narrative-only design writing.

## Master Program Phases

### Phase 0: Decision-Kernel Admission

Objective: prove this planning task is admitted under the Decision Kernel.

Outputs:

- validated planning object:
  `docs/AIpostdoc/decision_kernel/validation_records/design_document_writing_behavior_repair_plan_2026-05-21.json`;
- validation command and result recorded in this master program.

Pass criteria:

- validator returns `accepted: true`;
- selected action is the writing-behavior repair plan;
- immediate PDF rewrite and broader Stage 0 implementation are pruned.

### Phase 1: Writing-Standard Definition

Objective: define the serious design-document chapter standard.

Outputs:

- chapter element table;
- minimum review questions for each chapter element;
- veto list for paragraph-scale, outline-level, matrix-only, and coverage-only
  chapters;
- review target class: `design_document_substance_review`.

Pass criteria:

- every major chapter has required elements;
- every major chapter has a future per-chapter acceptance artifact;
- not-applicable certificates are allowed only with reason and review;
- standard forbids compile/coverage/review records as sufficient evidence.

### Phase 2: Case-To-Design Translation

Objective: convert BGS/full-case-study lessons into writing requirements.

Outputs:

- case-to-design translation table;
- reusable translation block template;
- non-claims for BGS scientific status.

Pass criteria:

- every case lesson maps to a mechanism, scenario, gate, or review question;
- no BGS scientific claim is upgraded;
- requirements matrix rows are treated as inputs, not substitutes for prose.

### Phase 3: Replay Fixture Design

Objective: define fixtures needed before any rewrite.

Outputs:

- list of required negative and positive fixtures;
- expected validator/review result for each fixture;
- exact names and locations for future fixture files.

Pass criteria:

- old thin failure and design-outline gap are blocked;
- one positive substantive slice is specified;
- review-target transfer remains blocked.

### Phase 4: Review/Audit Protocol

Objective: define how future design-document artifacts are reviewed.

Outputs:

- Claude review prompt template for `design_document_substance_review`;
- review-target non-transfer table;
- max-five review loop rule;
- major-blocker definitions.

Pass criteria:

- review cannot certify stronger target classes unless asked and supported;
- review checks substance, not just structure;
- no rewrite can proceed without a passed review of the rewrite plan.

### Phase 5: Rewrite-Readiness Decision

Objective: decide whether a future PDF rewrite may be planned.

Outputs:

- rewrite-readiness checklist;
- required Decision Kernel plan for the rewrite task;
- stop certificate if gates are not met.

Pass criteria:

- all gates in "Document-Substance Gates Before Any PDF Rewrite" are satisfied;
- otherwise the result is `rewrite_blocked_pending_document_substance_gate`.

## Review And Audit Protocol For This Master Program

This master program itself must be reviewed before it is used.

Claude review target class:

```text
ai_postdoc_design_document_writing_behavior_repair_plan_review
```

Future document-substance review prompt template:

```text
Review target class: design_document_substance_review.

Review the candidate design-document chapter or rewrite plan against the
AI-PostDoc design-document writing standard. Return ACCEPT or BLOCK. BLOCK if
the artifact relies on headings, matrices, build success, artifact counts,
paragraph-scale prose, or review records instead of reader-facing design
substance. For each serious chapter, check objective tie, case evidence,
failure anatomy, design mechanism, worked scenario, tradeoff analysis,
enforcement hook, claim boundary, and reader-facing synthesis. Acceptance is
target-specific and does not certify PDF rewrite, implementation, production
readiness, BGS scientific correctness, or thesis progress unless that stronger
target is explicitly reviewed with evidence.
```

Claude must block if:

- the plan would still allow the known thin-PDF/checklist-convergence failure;
- the plan does not use the Decision Kernel;
- the plan is narrative-only with no enforceable gates or fixtures;
- the plan permits PDF rewrite before document-substance gates;
- the plan permits broader Stage 0 implementation before this writing-behavior
  repair plan is accepted;
- the plan makes unsupported BGS scientific claims;
- the plan lacks a concrete review/audit loop.

Review loop:

1. Claude reviews the current candidate.
2. If Claude returns `BLOCK`, revise the plan and record a Codex response.
3. Repeat until `ACCEPT` or round 5.
4. If round 5 is reached, accept the fifth candidate unless Claude identifies a
   major blocker.

Review artifacts:

- `docs/AIpostdoc/reviews/design_document_writing_behavior_repair_2026_05_21/round_XX_claude_review.md`
- `docs/AIpostdoc/reviews/design_document_writing_behavior_repair_2026_05_21/round_XX_codex_response.md`
- `docs/AIpostdoc/reviews/design_document_writing_behavior_repair_2026_05_21/final_convergence_report.md`

## Stop Conditions

Valid success stop:

- Decision Kernel planning object accepted;
- master program written;
- Claude review converges to `ACCEPT`, or round 5 is accepted without a major
  blocker;
- final convergence report exists;
- reset memo exists;
- lightweight Decision Kernel tests pass;
- scoped commit and push completed.

Valid blocked stop:

- Claude identifies a major blocker that cannot be repaired in five rounds;
- Decision Kernel validation fails and cannot be repaired without violating the
  task boundary;
- required source artifacts are missing and no local alternative exists.

Invalid stop:

- stopping after writing the plan without review;
- stopping after Claude `BLOCK` without revision unless max rounds and no major
  blocker rule applies;
- stopping to ask the user which safe compatible path to choose;
- rewriting the PDF;
- implementing broader Stage 0 schemas.

## Commands And Tests Expected After Later Implementation

This task does not implement the later gates. Future implementation or rewrite
work should expect at least:

```bash
python -m pytest -q tests/test_decision_kernel.py
```

Future fixture validation commands should follow this pattern:

```bash
python -c "import json, sys; from pathlib import Path; sys.path.insert(0, 'src'); from dynaremcp.decision_kernel import validate_ai_postdoc_decision_plan_file; p=Path('docs/AIpostdoc/decision_kernel/replay_fixtures/<fixture>.json'); print(json.dumps(validate_ai_postdoc_decision_plan_file(p), indent=2, sort_keys=True))"
```

Future document-substance review, once implemented, should validate:

- thin chapter slice fails;
- case-to-design positive slice passes only as a slice;
- case evidence plus non-claims fails when mechanism, tradeoff, and
  enforcement hook are missing;
- review-target acceptance cannot transfer to PDF rewrite or implementation;
- rewrite plan includes per-chapter substance gates.

Expected later document-substance test command, once those tests exist:

```bash
python -m pytest -q tests/test_ai_postdoc_design_document_substance.py
```

## Non-Claims

- This plan does not repair the existing industrial-design PDF.
- This plan does not certify any new design document.
- This plan does not implement document-substance tooling.
- This plan does not implement broader Stage 0 schemas.
- This plan does not make new BGS scientific claims.
- The current Decision Kernel coverage used here is plan-level coverage; it
  does not yet enforce chapter-level prose substance.
- This plan does not prove the Decision Kernel guarantees good judgment; it
  uses the kernel to force branching and block known false-success paths.
