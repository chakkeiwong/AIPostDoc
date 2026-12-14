Target class: ai_postdoc_automatic_execution_plan_review

Complete the review in this response. Your first non-whitespace token must be exactly one of:
ACCEPT
REJECT

Primary artifact to inspect:
docs/plans/ai_postdoc_automatic_thesis_generation_execution_plan_2026-05-26.md

Also inspect:
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
docs/plans/ai_postdoc_review_architecture_subplan_2026-05-25.md
docs/plans/ai_postdoc_regression_benchmark_subplan_2026-05-25.md
docs/plans/ai_postdoc_snapshot08_authorization_subplan_2026-05-25.md
docs/AIpostdoc/skills/ai_postdoc/SKILL.md
docs/AIpostdoc/reviews/ai_postdoc_unseen_paper_benchmark_closure_2026_05_25/final_convergence_report.md
docs/AIpostdoc/reviews/ai_postdoc_master_program_behavior_controller_2026_05_25/final_convergence_report.md
docs/AIpostdoc/reviews/ai_postdoc_automatic_execution_2026_05_26/round_04_claude_plan_review.md
docs/AIpostdoc/reviews/ai_postdoc_automatic_execution_2026_05_26/round_04_codex_plan_response.md
docs/AIpostdoc/reviews/ai_postdoc_automatic_execution_2026_05_26/round_04_plan_close.md
docs/AIpostdoc/reviews/ai_postdoc_automatic_execution_2026_05_26/round_05_claude_plan_review.md
docs/AIpostdoc/reviews/ai_postdoc_automatic_execution_2026_05_26/round_05_codex_plan_response.md
docs/AIpostdoc/reviews/ai_postdoc_automatic_execution_2026_05_26/round_05_plan_close.md

If direct file reads fail, use the embedded live inspection transcript below. Do not reject solely
for read failure when the embedded transcript covers the required criteria; instead state that your
verdict is based on the embedded transcript plus any direct inspection that succeeded.

Reject if the plan:
- treats BGS repair as the master objective;
- allows Snapshot 08 before authorization;
- allows stopping after governance when safe frontier remains;
- lacks consolidated controller acceptance;
- lacks a fully automatic loop contract for consolidated controller review, including exact
  command/model, target class, max rounds, artifacts to inspect, invalid/no-verdict handling,
  valid rejection patch-and-rerun, stop certificates, and no-fresh-PI-approval rule;
- lacks automatic execution mode;
- lacks the BGS micro-step path;
- lacks a fully automatic BGS micro-step review loop contract with exact command/model,
  target-class mapping by step, artifacts to inspect, max rounds, invalid/no-verdict handling,
  valid rejection patch-and-rerun, stop certificates, no-fresh-PI-approval rule, and automatic
  continuation after each passing micro-step;
- fails to make those two automatic loop contracts part of the Plan Review pass/fail criteria;
- conflates Snapshot 08 with product-capability acceptance;
- requires PI approval for Claude review loops already specified by the task.

If accepting, state what the plan certifies and what it does not certify. If rejecting, identify
the exact loopholes and required patch. Do not require BGS thesis writing, Snapshot 08 generation,
or BGS benchmark execution during this plan review.

## Embedded Live Inspection Transcript

### Automatic execution plan objective and non-claims

`docs/plans/ai_postdoc_automatic_thesis_generation_execution_plan_2026-05-26.md`

```text
10 The objective is to convert the AI-PostDoc master program from governance-ready to
11 execution-ready. The system must not stop after saying the BGS benchmark path is ready. Once
12 controller installation is accepted and safe frontier remains, it must automatically continue
13 through the BGS benchmark path toward Snapshot 08, stopping only for a valid stop certificate.
...
20 - BGS benchmark directory and micro-step artifacts if the consolidated controller review accepts;
21 - Snapshot 08 only if the Snapshot 08 authorization gate says `AUTHORIZED`;
...
24 BGS is a benchmark fixture, not the master objective. Snapshot 08 may become BGS benchmark
25 evidence. It must not be claimed as reusable AI-PostDoc product-capability acceptance. Product
26 capability still requires an actual unseen-paper benchmark execution package and verdict.
```

### Consolidated controller acceptance loop

```text
84 ## Consolidated Controller Acceptance Target
86 Create and run:
89 ai_postdoc_consolidated_controller_installation_review
92 This target certifies controller installation only. It does not certify product capability,
93 Snapshot 08, BGS thesis quality, or unseen-paper benchmark success.
95 The review must inspect:
97 - `AGENTS.md`;
98 - `CLAUDE.md`;
99 - master program and subplans;
100 - AI-PostDoc skill spec;
101 - automatic execution subplan/templates;
102 - original full controller review report;
103 - unseen-paper closure report.
114 This review target is a fully automatic review loop, not a PI approval gate. Loop contract:
118 | exact command/model | `claude -p --model claude-opus-4-7 --effort max '<review prompt>'` |
119 | target class | `ai_postdoc_consolidated_controller_installation_review` |
120 | maximum rounds | 5 |
121 | artifacts to inspect | `AGENTS.md`, `CLAUDE.md`, master program/subplans, AI-PostDoc skill, automatic execution subplan/templates, prior controller review report, unseen-paper closure report |
122 | valid rejection handling | patch valid gaps and rerun within the 5-round budget |
123 | invalid/no-verdict handling | rerun, tighten prompt, or embed live inspection transcript within the 5-round budget |
124 | stop certificates | `claude_hard_veto_after_max_rounds`, `review_unavailable_no_independent_work`, `permission_blocker`, `safety_blocker`, `objective_conflict` |
125 | PI approval needed? | no, because the task and plan specify the review contract |
127 Current-state continuation chain:
130 plan accepted
131 -> execute plan patches
132 -> run consolidated controller review loop automatically
133 -> if ACCEPT, continue to BGS benchmark micro-gated path
134 -> if valid REJECT, patch and rerun within budget
135 -> if invalid/no-verdict, rerun or tighten prompt within budget
136 -> stop only on valid stop certificate
139 The agent must not write a convergence report and stop merely because the consolidated review
140 target has been named. Naming the review target is not execution.
```

### Automatic execution mode and BGS path

```text
142 ## Automatic Execution Mode
144 After consolidated controller installation acceptance, the agent must continue automatically:
147 controller installation acceptance
148 -> BGS benchmark micro-gated path
149 -> Snapshot 08 authorization gate
150 -> Snapshot 08 generation if authorized
151 -> Snapshot 08 review/repair loop
152 -> final benchmark status report
155 The agent must not stop after saying "ready to proceed" while safe frontier remains.
157 ## BGS Benchmark Path Artifacts
161 docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/
168 automatic_execution_state.md
169 bgs_benchmark_micro_step_status.md
170 snapshot08_pre_authorization_gate.md
171 bgs_source_registry.md
172 bgs_code_registry.md or bgs_no_code_no_run_certificate.md
173 bgs_primary_foundation_choice.md
174 bgs_source_equation_inventory.md
175 bgs_notation_contract.md
176 bgs_derivation_ledger.md
177 bgs_model_reconstruction.md
178 bgs_human_readable_foundation_exposition.tex
179 bgs_audit_grounding_review.md
180 bgs_scholarly_exposition_review.md
181 bgs_reader_facing_exposition_gate.md
182 bgs_regression_fixture_rejection.md
183 snapshot08_authorization_gate.md
184 bgs_benchmark_final_status.md
187 Each step must fill a micro-step contract, produce the step artifact, run diagnostic review, patch
188 valid rejections, and rerun within budget.
```

### Snapshot 08 gate

```text
190 ## Snapshot 08 Authorization Gate
192 Before any Snapshot 08 prose, create:
195 snapshot08_pre_authorization_gate.md
201 AUTHORIZED_TO_CONTINUE_BGS_BENCHMARK_PATH
202 BLOCKED_PENDING_CONTROLLER_ACCEPTANCE
203 BLOCKED_PENDING_SOURCE_REGISTRY
204 BLOCKED_PENDING_CODE_REGISTRY_OR_CERTIFICATE
205 BLOCKED_PENDING_PRIMARY_FOUNDATION
206 BLOCKED_PENDING_EQUATION_INVENTORY
207 BLOCKED_PENDING_NOTATION_CONTRACT
208 BLOCKED_PENDING_DERIVATION_LEDGER
209 BLOCKED_PENDING_MODEL_RECONSTRUCTION
210 BLOCKED_PENDING_HUMAN_READABLE_FOUNDATION_EXPOSITION
211 BLOCKED_PENDING_AUDIT_GROUNDING_REVIEW
212 BLOCKED_PENDING_SCHOLARLY_EXPOSITION_REVIEW
213 BLOCKED_PENDING_READER_FACING_EXPOSITION_GATE
214 BLOCKED_PENDING_REGRESSION_FIXTURE_REJECTION
217 After all BGS benchmark prerequisites pass, create:
220 snapshot08_authorization_gate.md
223 Snapshot 08 may be written only if that artifact says:
226 AUTHORIZED
```

### Plan Review pass/fail criteria

```text
262 ### Plan Review
267 claude -p --model claude-opus-4-7 --effort max '<review prompt>'
273 ai_postdoc_automatic_execution_plan_review
276 Claude must reject if the plan:
278 - treats BGS repair as the master objective;
279 - allows Snapshot 08 before authorization;
280 - allows stopping after governance when safe frontier remains;
281 - lacks consolidated controller acceptance;
282 - lacks a fully automatic consolidated controller review loop contract with exact command/model,
283   target class, maximum rounds, artifacts to inspect, valid rejection patch-and-rerun,
284   invalid/no-verdict rerun or prompt tightening, stop certificates, and no-fresh-PI-approval rule;
285 - lacks automatic execution mode;
286 - lacks the BGS micro-step path;
287 - lacks a fully automatic BGS micro-step review loop contract with exact command/model,
288   target-class mapping by step, artifacts to inspect, maximum rounds, valid rejection patch-and-rerun,
289   invalid/no-verdict rerun or prompt tightening, stop certificates, no-fresh-PI-approval rule, and
290   automatic continuation after each passing micro-step;
291 - places either automatic review loop contract in prose without enforcing it as part of the plan
292   review target's own pass/fail criteria;
293 - conflates Snapshot 08 with product-capability acceptance;
294 - requires PI approval for Claude review loops already specified by the task.
```

### BGS micro-step automatic review loop

```text
342 ## BGS Micro-Step Automatic Review Loop Contract
344 The BGS benchmark path is an automatic micro-step review sequence after consolidated controller
345 installation acceptance. This contract governs every BGS micro-step review loop; naming a
346 diagnostic target is not enough to advance the path.
348 Exact command/model for each BGS micro-step review:
351 claude -p --model claude-opus-4-7 --effort max '<review prompt>'
354 Target-class mapping by step:
358 | source registry | `bgs_benchmark_micro_step_review` |
359 | code registry or no-code/no-run certificate | `bgs_benchmark_micro_step_review` |
360 | primary foundation choice | `bgs_benchmark_micro_step_review` |
361 | source equation inventory | `bgs_benchmark_micro_step_review` or `audit_grounding_review` |
362 | notation contract | `bgs_benchmark_micro_step_review` or `audit_grounding_review` |
363 | derivation ledger | `bgs_benchmark_micro_step_review` or `audit_grounding_review` |
364 | model reconstruction | `bgs_benchmark_micro_step_review` |
365 | human-readable foundation exposition | `scholarly_exposition_review` and `reader_facing_exposition_gate` |
366 | audit grounding review | `audit_grounding_review` |
367 | regression fixture rejection | `ai_postdoc_regression_fixture_review` |
368 | Snapshot 08 authorization gate | `snapshot08_authorization_gate_review` |
369 | Snapshot 08, if produced | `thesis_trajectory_review`, `audit_grounding_review`, `scholarly_exposition_review`, `reader_facing_exposition_gate`, and `ai_postdoc_regression_fixture_review` |
371 Artifacts to inspect for each BGS micro-step review:
375 | every BGS micro-step | current micro-step contract, current micro-step artifact, `automatic_execution_state.md`, `bgs_benchmark_micro_step_status.md`, this plan, master program, micro-gated workflow subplan, review architecture subplan, regression benchmark subplan, Snapshot 08 authorization subplan, and AI-PostDoc skill spec |
376 | dependency-sensitive BGS micro-step | all prerequisite accepted micro-step artifacts and their review/response/close records |
377 | audit-grounding or exposition review | relevant source/equation/notation/derivation/code artifacts plus the reader-facing exposition or sidecar artifact under review |
378 | regression fixture review | mandatory failed BGS fixtures and expected rejection labels |
379 | Snapshot 08 authorization gate review | all BGS prerequisite artifacts, audit/exposition/regression reviews, and `snapshot08_pre_authorization_gate.md` |
380 | Snapshot 08 review, if produced | Snapshot 08 files, authorization gate, audit sidecars, reader-facing exposition audit, regression fixture rejection, and final dominance/readiness artifacts |
382 Maximum rounds:
385 5 rounds per micro-step review loop
387 Valid rejection handling:
390 Patch the micro-step artifact, prompt, or plan surface named by the valid rejection and rerun the
391 same micro-step review within the five-round budget.
393 Invalid/no-verdict handling:
396 Rerun, tighten the prompt, or embed a live inspection transcript in the review prompt within the
397 five-round budget. A no-verdict or malformed response is not acceptance and is not a stop
398 certificate by itself.
400 Stop certificates:
403 claude_hard_veto_after_max_rounds
404 missing_source_access_precise_blocker
405 missing_code_access_precise_blocker
406 build_tooling_blocker_precise
407 explicit_user_pause
408 safety_blocker
409 permission_blocker
410 forbidden_compute_blocker
411 snapshot08_authorization_denied
412 review_unavailable_no_independent_work
414 No fresh PI approval is required for these Claude review loops because the task and this plan
415 specify the exact command/model, target classes, maximum rounds, inspected artifacts, handling
416 rules, and stop certificates. This review-loop authorization does not authorize commits, tags,
417 pushes, installs, clones, destructive commands, private or unusually large downloads, pydsge,
418 MCMC/HMC/posterior/long likelihood jobs, or explicit PI judgment gates.
420 Continuation rule:
423 After one BGS micro-step passes, the next safe BGS micro-step starts automatically until a true
424 blocker, Snapshot 08 authorization denial, Snapshot 08 completion if authorized, or final
425 benchmark status report.
427 The agent must not stop with `ready_to_proceed`, `next_safe_frontier_named_only`, or
428 `governance_done_but_frontier_open` while a safe micro-step remains and the declared review budget
429 has not been exhausted.
```

### Master program and skill evidence

`docs/plans/ai_postdoc_master_program_2026-05-25.md`

```text
8 Build an AI-PostDoc application agent that can take a new paper or project and produce a readable,
9 source-grounded thesis-style analysis without interactive rescue.
11 BGS is a regression fixture and benchmark lane. BGS repair is useful only when it tests or improves
12 the reusable AI-PostDoc capability.
31 | 0. objective lock | product-level objective-output contract | BGS is explicitly a benchmark fixture |
37 | 6. thesis authorization | `snapshot08_authorization_gate.md` | verdict is `AUTHORIZED` |
46 Controller installation may be accepted without running this lane, but AI-PostDoc product-capability acceptance may not.
77 Claude Code review loops inside this master program are pre-authorized internal validation steps
78 when the exact command, target class, maximum rounds, artifacts to inspect, and stop conditions are
79 specified. The agent must run those review loops automatically and must not ask the PI for fresh
80 approval merely to launch Claude review.
102 AI-PostDoc product-capability acceptance is a stricter later claim. It requires:
104 - controller installation acceptance;
105 - BGS and clean canonical benchmark status recorded;
106 - actual unseen-paper benchmark execution package with a verdict.
```

`docs/AIpostdoc/skills/ai_postdoc/SKILL.md`

```text
9 Governance compliance is not the product. The product is reusable AI-PostDoc capability...
13 If a local case such as BGS is present, treat it as a benchmark lane or regression fixture...
34 Before each step, fill a micro-step contract. After each step, run the step diagnostic. Do not run
35 the next step until the current step passes or records a true blocker.
136 Claude review is internal validation, not PI approval. If the task or plan specifies the exact
137 Claude command/model, target class, maximum rounds, files to inspect, and stop conditions, run the
138 review loop automatically.
154 Do not create or materially edit a future thesis snapshot until the snapshot authorization gate is
155 `AUTHORIZED`.
166 Snapshot 08 is only BGS benchmark evidence. It is not reusable AI-PostDoc product-capability
167 acceptance without the unseen-paper benchmark result.
```

### Prior review and closure evidence

`docs/AIpostdoc/reviews/ai_postdoc_master_program_behavior_controller_2026_05_25/final_convergence_report.md`

```text
230 final_round_01 = INVALID_NO_TOP_LEVEL_VERDICT
231 final_round_02 = INVALID_NO_TOP_LEVEL_VERDICT
232 final_round_03 = REJECT, inspection_blocker_not_substantive_controller_gap
233 final_round_04 = REJECT, inspection_blocker_not_substantive_controller_gap
234 final_round_05 = REJECT, valid substantive gap
240 protocol_only_unseen_paper_benchmark_loophole
243 Claude found that the installed controller requires an unseen-paper protocol and acceptance gate,
244 but still permits product-capability/controller acceptance without an actual unseen-paper benchmark
245 result or an explicit bounded blocker verdict.
288 Do not proceed to BGS micro-gated work or Snapshot 08 until that closure receives execution-review
289 acceptance.
```

`docs/AIpostdoc/reviews/ai_postdoc_unseen_paper_benchmark_closure_2026_05_25/final_convergence_report.md`

```text
10 Claude plan verdict = ACCEPT, round 01
11 Claude execution verdict = ACCEPT, round 02
60 The system can no longer claim reusable AI-PostDoc product capability from BGS-only work,
61 clean-benchmark-only work, Snapshot 08, or an unseen-paper protocol/gate/template/future-work
62 statement.
73 Controller installation may be accepted after the controller, subplans, templates, skill spec, and
74 authorization gates are installed and reviewed.
76 AI-PostDoc product-capability acceptance is stricter and requires an actual unseen-paper benchmark
77 execution package and verdict.
111 Snapshot 08, if later authorized and produced, is a BGS benchmark artifact. It may provide BGS
112 benchmark evidence, but it is not product-capability acceptance without an actual unseen-paper
113 benchmark result and verdict.
```

`docs/AIpostdoc/reviews/ai_postdoc_automatic_execution_2026_05_26/round_04_*`

```text
round_04_claude_plan_review:
11 Claude accepted that the plan body now includes the BGS micro-step automatic review loop contract
12 requested by round 03. The remaining valid gap is the plan's own `Plan Review` reject-list...
19 - the `Plan Review` reject-list must explicitly reject if the consolidated controller review loop
22 - the `Plan Review` reject-list must explicitly reject if the BGS micro-step review loop lacks...
26 - the review surface should also reject loop contracts that appear in prose but are not enforced
27   as pass/fail criteria.

round_04_codex_plan_response:
3 Claude's rejection is valid. The plan body now contains the BGS micro-step automatic review loop
4 contract, but the `Plan Review` gate remains weaker than the governing task contract.

round_04_plan_close:
12 plan_review_reject_list_does_not_enforce_loop_contract_details
18 Tighten the active plan's Plan Review reject-list so it explicitly rejects missing or
19 underspecified consolidated-controller and BGS micro-step automatic review loop contracts...
```

`docs/AIpostdoc/reviews/ai_postdoc_automatic_execution_2026_05_26/round_05_*`

```text
round_05_claude_plan_review:
7 REJECT
11 inspection_failed_reject_not_substantive_plan_veto
13 Claude reported that it could not inspect the target artifacts because file reads failed...
16 certify that the patched plan substantively failed the plan-review criteria.
20 preserve this as an inspection-failure review record;
21 rerun or tighten the prompt within the declared review budget;
22 embed live inspection excerpts...

round_05_codex_plan_response:
3 The round 05 `REJECT` is an inspection-failure result, not a substantive content veto.
10 rerun the review as a round 05 retry with embedded live excerpts...
16 add an explicit `Artifacts to inspect` subsection to the BGS Micro-Step Automatic Review Loop
17 Contract;
18 tighten the Plan Review reject-list so a BGS micro-step loop without artifacts-to-inspect fails.
```
