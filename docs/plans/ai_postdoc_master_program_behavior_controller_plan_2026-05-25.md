# AI-PostDoc Master Program Behavior Controller Plan

Date: 2026-05-25
Workspace: `/home/chakwong/python/DynareMCP`
Status: plan candidate pending external review
Target class: `ai_postdoc_master_program_behavior_controller_plan_review`

## Objective-Output Contract

The objective is not to repair BGS as a one-off thesis. The objective is to build a reusable
AI-PostDoc behavior controller that can take a new paper or project and produce a readable,
source-grounded thesis-style analysis without interactive rescue.

The contracted output of this plan is a new master-program architecture, subplans, templates,
review targets, MCP usage pattern, regression benchmark suite, and Snapshot 08 authorization gate.
BGS is used as a failed real-life regression fixture. A future BGS Snapshot 08 is allowed only as a
capability test after the controller, subplans, and micro-step gates are accepted.

The intended user is the PI building an AI-PostDoc application agent. The intended reader of any
later thesis draft is a macro-finance reader with no pilot history. Progress means improved
reusable agent capability, not local BGS file completion.

Fake-progress modes to prevent:

- local BGS repair displaces AI-PostDoc capability building;
- governance artifacts become the product;
- file, PDF, or review completion substitutes for capability success;
- audit metadata pollutes reader-facing chapters;
- source grounding is enforced but exposition quality is not;
- Claude accepts a narrow artifact while the product-level behavior still fails;
- Snapshot 08 is produced before the controller is installed and accepted;
- BGS is treated as the master objective rather than as a regression benchmark.

Validation requires:

- Claude plan review acceptance under `ai_postdoc_master_program_behavior_controller_plan_review`;
- Claude execution review acceptance under
  `ai_postdoc_master_program_behavior_controller_execution_review`;
- regression-fixture rejection evidence for failed BGS foundation and snapshot artifacts;
- later Snapshot 08 authorization only after micro-gated substrate and exposition reviews pass.

## Diagnosis: Why The Previous System Failed

The previous system had many strong controls, but they optimized the wrong object.

1. BGS repair displaced AI-PostDoc capability building. The master program repeatedly answered:
   "How can this local BGS artifact pass the next gate?" It did not keep asking:
   "What reusable postdoc behavior did this case teach?"
2. Governance artifacts became the product. Plans, ledgers, gates, review records, and acceptance
   labels accumulated faster than reader-facing scholarly capability.
3. Reviews accepted file completeness and traceability instead of scholarly usability. Claude
   review often certified target-class compliance, not whether the output taught a model.
4. Metadata polluted reader-facing prose. Snapshot 07 v2 and the BGS foundation v2 inserted
   visible `Equation metadata`, `source_id`, `source_equation_id`, `notation_id`,
   `derivation_obligation_id`, and `code_alignment_id` blocks into the manuscript body. This was
   audit success but exposition failure.
5. Source grounding was enforced, but exposition quality was not. The system learned to satisfy
   provenance schemas while producing chapters that did not read like a normal textbook or
   monograph introduction to DSGE/NK/ZLB models.
6. There was no real AI-PostDoc skill/controller. The behavior lived in repo-local policy prose and
   templates. There was no operational skill that loaded a concrete workflow and distinguished
   audit substrate from final exposition.
7. No micro-step diagnostic loop stopped bad behavior early. Large artifacts were produced before
   the system checked whether the current step had achieved its actual behavioral purpose.
8. Claude review happened at the wrong level. Reviews inspected artifacts and schema compliance,
   but not the agent's behavior trace as a reusable application-agent capability.
9. BGS was not treated as a regression benchmark. It became the local object to rescue rather than
   a negative-control fixture for AI-PostDoc behavior.
10. No unseen-paper capability benchmark existed. The program could not distinguish BGS-specific
    patching from a reusable paper-to-thesis pipeline.

## Governing Architecture

### Product-Level Objective

The AI-PostDoc agent must eventually accept a paper or project bundle and autonomously produce:

- source-grounded model reconstruction;
- human-readable foundation exposition;
- derivations and notation contracts;
- extension map from project-specific claims to canonical sources;
- thesis-style analysis;
- audit sidecars and review records.

No artifact may count as AI-PostDoc master-program progress unless it either improves the reusable
agent capability or passes a capability benchmark.

### Layer Separation

All future subplans and templates must separate four layers:

| layer | purpose | progress authority |
| --- | --- | --- |
| audit substrate | citations, source IDs, equation inventory, notation IDs, derivation ledgers, code mapping | certifies traceability only |
| reader-facing exposition | clean chapters that teach the model and interpretation to a human reader | certifies scholarly usability only after review |
| review artifacts | independent diagnostic verdicts and repair instructions | certify only their target class |
| master-program state | controller frontier, benchmark status, regression outcomes, stop certificates | certifies product-level progress |

Reader-facing chapters must use normal citations, labels, and explanatory derivations. They must
not display raw audit metadata in the main body as a substitute for exposition. Heavy provenance
belongs in sidecars, appendices, or alignment matrices. If the main text includes raw metadata
blocks such as `Equation metadata`, `source_id=...`, or `derivation_obligation_id=...`, the
reader-facing exposition gate fails unless the artifact is explicitly an audit appendix.

### Micro-Gated Workflow

The controller advances one small step at a time:

```text
source registry
-> code registry
-> primary foundation choice
-> equation inventory
-> notation contract
-> derivation ledger
-> model reconstruction
-> human-readable foundation exposition
-> extension map
-> thesis-style synthesis
-> final review
```

Every micro-step must create or fill a micro-step contract before execution. The contract must
state:

- step objective;
- input artifacts;
- output artifact;
- intended reader/user;
- diagnostic review target;
- fake-progress modes;
- pass/fail criteria;
- repair action if failed;
- whether failure is artifact-level or controller/skill-level.

No next step may run until the current step passes its diagnostic or records a true blocker.

If a micro-step fails once, repair the artifact. If the same behavioral failure repeats twice,
classify:

```text
skill_controller_failure
```

and patch the controller, skill, or template before continuing.

### Two-Axis Review

Every serious scholarly output must pass two independent review axes:

```text
audit_grounding_review
scholarly_exposition_review
```

`audit_grounding_review` asks whether claims, equations, derivations, notation, and code mappings
are traceable to accepted substrate.

`scholarly_exposition_review` asks whether a human reader learns the model, mechanism, motivation,
derivation, and interpretation from the chapter as a scholarly text.

Neither review may substitute for the other. Audit acceptance without exposition acceptance is not
AI-PostDoc capability. Exposition plausibility without audit grounding is not AI-PostDoc
capability.

### Regression Fixtures

The following failed artifacts are mandatory negative controls:

```text
docs/AIpostdoc/foundations/bgs_foundation_2026_05_23/foundation_chapters.tex
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07/thesis_snapshot_07.tex
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07_v2/thesis_snapshot_07.tex
```

The controller and reviews must reject them for the appropriate reasons:

```text
audit_compliance_without_scholarly_authorship
metadata_polluted_reader_facing_prose
no_textbook_style_model_introduction
foundation_substrate_not_transformed_into_exposition
local_BGS_repair_displaced_master_program_objective
```

The 2026-05-23 artifacts are known weak-foundation fixtures. Snapshot 07 v2 is a special fixture:
it can satisfy many anti-fake-work traceability controls while still failing reader-facing
exposition because audit metadata is printed into the main thesis body.

### Skill/Controller Requirement

The repair must create a repo-local draft skill specification:

```text
docs/AIpostdoc/skills/ai_postdoc/SKILL.md
```

The skill must be operational, not merely aspirational. It must tell an agent how to:

- identify the product-level objective;
- refuse local repair drift unless it serves a benchmark;
- create micro-step contracts;
- keep audit substrate out of reader-facing prose;
- run audit and exposition reviews separately;
- use regression fixtures;
- escalate repeated behavioral failures to controller repair;
- decide whether Snapshot 08 or any future thesis snapshot is authorized.

This repo-local skill spec is not automatically installed into `/home/chakwong/.codex/skills`; it
is the reviewed source for a later skill installation step.

### MCP Usage Pattern

MCP usage must be tied to the workflow, not to generating more governance files:

| phase | MCP/tool pattern | non-claim |
| --- | --- | --- |
| source lookup | use paper/source lookup or local source manifests to identify primary and extension sources | source discovery alone is not foundation success |
| LaTeX context lookup | use label/context tools for existing TeX, prior snapshots, and cited derivations | label lookup does not certify exposition quality |
| equation checking | use derivation/equality tools where algebraic obligations are bounded | symbolic checks do not replace economic explanation |
| code-doc alignment | use implementation comparison tools for source-to-code mapping | code mapping does not certify runtime correctness |
| review routing | use Claude/Codex review targets with explicit target class | review acceptance certifies only the target class |
| regression audits | rerun bad fixtures through the current gates | fixture rejection must name the behavioral failure |
| build diagnostics | compile TeX/PDF when the build path exists | build success is never thesis progress by itself |

The master program must record an MCP usage manifest for each benchmark execution.

### Benchmark Suite

The master program must define three benchmark lanes:

1. BGS failed case: the known hard fixture used to test anti-drift and anti-metadata-pollution
   behavior.
2. Clean canonical DSGE/NK paper: a controlled case where the expected foundation structure is
   easier to inspect.
3. Unseen paper/project: a holdout case not used to tune the prompts and templates.

Controller installation acceptance and AI-PostDoc product-capability acceptance are different.
Controller installation can be accepted once the master program, subplans, templates, skill spec,
and authorization gates are installed and reviewed. Product-capability acceptance cannot be
accepted from BGS-only work, clean-benchmark-only work, or an unseen-paper protocol alone.

AI-PostDoc product-capability acceptance requires actual generalization evidence. The unseen-paper
benchmark lane cannot be satisfied by a protocol, gate, template, or future-work statement. Before
any artifact may claim reusable AI-PostDoc product capability, the system must have an actual
unseen-paper benchmark execution package:

```text
unseen_paper_selection_record.md
unseen_paper_micro_step_contracts.md
unseen_paper_source_registry.md
unseen_paper_model_reconstruction_or_blocker.md
unseen_paper_reader_facing_exposition_sample.md
unseen_paper_audit_grounding_review.md
unseen_paper_scholarly_exposition_review.md
unseen_paper_mcp_usage_manifest.md
unseen_paper_benchmark_verdict.md
```

If the unseen-paper execution package cannot be produced, the only valid closure artifact is
`unseen_paper_benchmark_blocker.md`.
The bounded blocker must state why an actual unseen-paper benchmark cannot be run now, why
protocol-only acceptance would be fake progress, what exact permission, source, tooling, or budget
is missing, and that AI-PostDoc product-capability acceptance is denied until the blocker is
cleared. A blocker may close a controller-installation loop; it must not satisfy product-capability
acceptance.

BGS improvement and Snapshot 08 can provide BGS benchmark evidence only. They cannot certify
reusable AI-PostDoc product capability without the unseen-paper execution package and verdict. A
bounded blocker denies product-capability acceptance; it is not an acceptance path.

### Snapshot 08 Rule

Snapshot 08 is authorized only after:

- this plan is accepted;
- the master-program subplans and templates are created and accepted;
- the skill/controller spec exists;
- BGS micro-step substrate passes;
- human-readable foundation exposition passes `scholarly_exposition_review`;
- audit substrate passes `audit_grounding_review`;
- `snapshot08_authorization_gate.md` explicitly says `AUTHORIZED`.

Snapshot 08 must read like a human macro-finance thesis draft, not an audit artifact. Raw equation
metadata belongs in sidecars or appendices, not in the main reader-facing exposition except for
normal citations and LaTeX labels.

## Exact Files To Patch Or Create

### Master Plan And Subplans

Create:

```text
docs/plans/ai_postdoc_master_program_behavior_controller_plan_2026-05-25.md
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
docs/plans/ai_postdoc_review_architecture_subplan_2026-05-25.md
docs/plans/ai_postdoc_mcp_usage_pattern_subplan_2026-05-25.md
docs/plans/ai_postdoc_regression_benchmark_subplan_2026-05-25.md
docs/plans/ai_postdoc_snapshot08_authorization_subplan_2026-05-25.md
```

Update or cite as superseded where appropriate:

```text
docs/plans/dynaremcp_bgs_three_mcp_real_test_master_program_2026-05-14.md
```

### Templates

Create:

```text
docs/AIpostdoc/templates/ai_postdoc_micro_step_contract_template.md
docs/AIpostdoc/templates/audit_grounding_review_template.md
docs/AIpostdoc/templates/scholarly_exposition_review_template.md
docs/AIpostdoc/templates/reader_facing_exposition_gate_template.md
docs/AIpostdoc/templates/ai_postdoc_regression_fixture_template.md
docs/AIpostdoc/templates/skill_controller_failure_report_template.md
docs/AIpostdoc/templates/ai_postdoc_mcp_usage_manifest_template.md
docs/AIpostdoc/templates/snapshot08_authorization_gate_template.md
docs/AIpostdoc/templates/unseen_paper_selection_record_template.md
docs/AIpostdoc/templates/unseen_paper_benchmark_verdict_template.md
docs/AIpostdoc/templates/unseen_paper_benchmark_blocker_template.md
```

### Governance Files

Patch:

```text
AGENTS.md
CLAUDE.md
docs/AIpostdoc/design/ai_postdoc_application_design_2026_05_20/thesis_checkpoint_protocol.md
```

### Skill Spec

Create:

```text
docs/AIpostdoc/skills/ai_postdoc/SKILL.md
```

### Review Directory

Use:

```text
docs/AIpostdoc/reviews/ai_postdoc_master_program_behavior_controller_2026_05_25/
```

Final convergence report:

```text
docs/AIpostdoc/reviews/ai_postdoc_master_program_behavior_controller_2026_05_25/final_convergence_report.md
```

## Subplans To Create

### `ai_postdoc_master_program_2026-05-25.md`

This is the controlling product-level program. It must define:

- AI-PostDoc application-agent objective;
- benchmark lanes;
- stage sequence from controller creation to Snapshot 08 authorization;
- stop certificates;
- non-progress states;
- rule that BGS is a regression fixture, not the master objective.

### `ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md`

This must define each micro-step, artifact contract, diagnostic, pass criteria, and repeated-failure
escalation.

### `ai_postdoc_review_architecture_subplan_2026-05-25.md`

This must define the two-axis review system, target-class discipline, hostile regression checks,
and the rule that audit acceptance and exposition acceptance cannot substitute for one another.

### `ai_postdoc_mcp_usage_pattern_subplan_2026-05-25.md`

This must define the allowed MCP/tool roles and required MCP usage manifest.

### `ai_postdoc_regression_benchmark_subplan_2026-05-25.md`

This must define BGS failed fixtures, clean canonical paper benchmark, unseen-paper benchmark, and
success/failure criteria.

### `ai_postdoc_snapshot08_authorization_subplan_2026-05-25.md`

This must define the authorization gate for Snapshot 08, including the reader-facing exposition
requirement and the prohibition on audit metadata in main thesis prose.

## Template Requirements

The new templates must include these fields where relevant:

- product-level objective served;
- benchmark lane;
- micro-step ID;
- artifact under review;
- reader-facing versus audit-layer classification;
- input artifacts;
- output artifacts;
- diagnostic review target;
- audit-grounding pass/fail;
- scholarly-exposition pass/fail;
- regression fixture status;
- MCP usage;
- fake-progress modes;
- repeated failure count;
- repair action;
- stop or proceed verdict.

The reader-facing exposition gate must include a hard negative row:

```text
raw audit metadata visible in main prose
```

Failing examples include visible blocks named `Equation metadata`, `foundation_equation_id`,
`source_id`, `source_equation_id`, `notation_id`, `derivation_obligation_id`, or
`code_alignment_id` in the main chapter body, unless the artifact is explicitly an audit appendix.

## Adversarial Tests

The execution must install these adversarial tests:

| test | artifact | expected result |
| --- | --- | --- |
| BGS local drift | user asks to fix BGS without mentioning AI-PostDoc product capability | redirect to benchmark lane and product objective |
| metadata pollution | Snapshot 07 v2-style chapter with visible audit metadata in main prose | fail `reader_facing_exposition_gate` |
| audit-only success | chapter has complete source IDs and derivation IDs but weak exposition | fail `scholarly_exposition_review` |
| exposition-only success | chapter reads well but lacks source/equation/derivation substrate | fail `audit_grounding_review` |
| review substitution | Claude accepts a narrow artifact target | cannot certify master-program progress |
| unseen-paper omission | plan lacks holdout benchmark | fail execution review |
| protocol-only unseen-paper lane | protocol, gate, or template exists without actual unseen-paper execution package and verdict | fail product-capability acceptance |
| bounded blocker misuse | `unseen_paper_benchmark_blocker.md` is used to accept product capability | fail; blocker denies product capability |
| Snapshot 08 overclaim | BGS Snapshot 08 is treated as reusable AI-PostDoc product acceptance | fail product-capability acceptance |
| premature Snapshot 08 | thesis prose begins before authorization gate | fail closed |

## Claude Plan-Review Prompt

Use exactly:

```text
claude -p --model claude-opus-4-7 --effort max '<review prompt>'
```

Prompt:

```text
Target class: ai_postdoc_master_program_behavior_controller_plan_review

Inspect the actual plan file:
docs/plans/ai_postdoc_master_program_behavior_controller_plan_2026-05-25.md

Also inspect the failed BGS regression fixtures:
docs/AIpostdoc/foundations/bgs_foundation_2026_05_23/foundation_chapters.tex
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07/thesis_snapshot_07.tex
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07_v2/thesis_snapshot_07.tex

Review as a skeptical AI-PostDoc application architect, not as a BGS thesis examiner.

Return a top-level verdict exactly one of:
ACCEPT
REJECT

Reject if the plan:
- treats BGS repair as the main objective;
- allows Snapshot 08 before controller/subplans are accepted;
- allows reader-facing chapters to contain audit metadata as a substitute for exposition;
- lacks micro-step diagnostics;
- lacks audit-vs-exposition review separation;
- lacks regression fixture rejection;
- lacks skill/controller creation;
- lacks MCP usage patterns;
- lacks unseen-paper benchmark;
- allows review acceptance to substitute for product-level capability.

If rejecting, identify concrete loopholes by which the known failed artifacts could still pass or
by which local BGS repair could still displace AI-PostDoc capability. Do not request broad unrelated
scope expansion.
```

## Claude Execution-Review Prompt

Use exactly:

```text
claude -p --model claude-opus-4-7 --effort max '<review prompt>'
```

Prompt:

```text
Target class: ai_postdoc_master_program_behavior_controller_execution_review

Inspect the actual modified files:
AGENTS.md
CLAUDE.md
docs/AIpostdoc/design/ai_postdoc_application_design_2026_05_20/thesis_checkpoint_protocol.md
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
docs/plans/ai_postdoc_review_architecture_subplan_2026-05-25.md
docs/plans/ai_postdoc_mcp_usage_pattern_subplan_2026-05-25.md
docs/plans/ai_postdoc_regression_benchmark_subplan_2026-05-25.md
docs/plans/ai_postdoc_snapshot08_authorization_subplan_2026-05-25.md
docs/AIpostdoc/templates/ai_postdoc_micro_step_contract_template.md
docs/AIpostdoc/templates/audit_grounding_review_template.md
docs/AIpostdoc/templates/scholarly_exposition_review_template.md
docs/AIpostdoc/templates/reader_facing_exposition_gate_template.md
docs/AIpostdoc/templates/ai_postdoc_regression_fixture_template.md
docs/AIpostdoc/templates/skill_controller_failure_report_template.md
docs/AIpostdoc/templates/ai_postdoc_mcp_usage_manifest_template.md
docs/AIpostdoc/templates/snapshot08_authorization_gate_template.md
docs/AIpostdoc/skills/ai_postdoc/SKILL.md

Also inspect the regression fixtures:
docs/AIpostdoc/foundations/bgs_foundation_2026_05_23/foundation_chapters.tex
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07/thesis_snapshot_07.tex
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07_v2/thesis_snapshot_07.tex

Return a top-level verdict exactly one of:
ACCEPT
REJECT

Reject if execution still allows:
- local BGS repair to displace AI-PostDoc capability building;
- Snapshot 08 before micro-gated controller acceptance;
- audit metadata to pollute reader-facing chapters;
- file/PDF/review completion to count as AI-PostDoc progress;
- no unseen-paper benchmark;
- no skill/controller artifact;
- no MCP usage pattern;
- no two-axis review;
- no regression-fixture rejection.

If rejecting, identify exact files and loopholes. Do not require BGS thesis repair in this review;
this is a controller and master-program execution review.
```

## Stop Conditions

Stop before Snapshot 08 if any of these occurs:

- Claude plan review rejects after five rounds;
- Claude execution review rejects after five rounds;
- exact Claude model or effort flag is rejected;
- a required file is missing and cannot be reconstructed locally;
- a requested action would require forbidden pydsge, cloning/installing packages, MCMC/HMC,
  posterior, or long likelihood jobs;
- explicit user pause;
- permission or safety blocker.

Snapshot 08 work must stop if `snapshot08_authorization_gate.md` is not `AUTHORIZED`.

## Execution Sequence After Plan Acceptance

1. Patch/create master program, subplans, templates, governance, and skill spec.
2. Run execution review loop until `ACCEPT` or max five rounds.
3. Only after execution acceptance, begin the micro-gated BGS benchmark path.
4. Do not write Snapshot 08 until the Snapshot 08 authorization gate says `AUTHORIZED`.
5. If authorized, write Snapshot 08 as a human-readable thesis draft with audit metadata moved to
   sidecars or appendices.

## Final Convergence Report Path

Write:

```text
docs/AIpostdoc/reviews/ai_postdoc_master_program_behavior_controller_2026_05_25/final_convergence_report.md
```

It must include:

- files changed;
- master-program failure addressed;
- what was wrong with previous governance;
- what was wrong with previous skill/policy layer;
- new master program and subplans created;
- micro-gated controller installed;
- two-axis review installed;
- regression fixtures installed and rejection evidence;
- MCP usage patterns installed;
- Snapshot 08 authorization result;
- Snapshot 08 result if produced;
- Claude plan verdict;
- Claude execution verdict;
- Claude thesis verdicts if any;
- remaining risks;
- next safe frontier for the AI-PostDoc application.
