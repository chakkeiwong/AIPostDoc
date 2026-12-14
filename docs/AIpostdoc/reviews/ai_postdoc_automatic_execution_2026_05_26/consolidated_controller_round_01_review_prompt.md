Target class: ai_postdoc_consolidated_controller_installation_review

Complete the review in this response. Your first non-whitespace token must be exactly one of:
ACCEPT
REJECT

This target certifies controller installation only. It does not certify BGS benchmark success,
Snapshot 08 authorization, Snapshot 08 quality, AI-PostDoc product capability, or unseen-paper
benchmark execution.

Inspect:
- `AGENTS.md`
- `CLAUDE.md`
- `docs/plans/ai_postdoc_master_program_2026-05-25.md`
- `docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md`
- `docs/plans/ai_postdoc_review_architecture_subplan_2026-05-25.md`
- `docs/plans/ai_postdoc_mcp_usage_pattern_subplan_2026-05-25.md`
- `docs/plans/ai_postdoc_regression_benchmark_subplan_2026-05-25.md`
- `docs/plans/ai_postdoc_snapshot08_authorization_subplan_2026-05-25.md`
- `docs/plans/ai_postdoc_automatic_thesis_generation_execution_plan_2026-05-26.md`
- `docs/plans/ai_postdoc_automatic_thesis_generation_execution_subplan_2026-05-26.md`
- `docs/AIpostdoc/skills/ai_postdoc/SKILL.md`
- `docs/AIpostdoc/templates/automatic_execution_state_template.md`
- `docs/AIpostdoc/templates/consolidated_controller_acceptance_review_template.md`
- `docs/AIpostdoc/templates/bgs_benchmark_micro_step_status_template.md`
- `docs/AIpostdoc/templates/ai_postdoc_micro_step_contract_template.md`
- `docs/AIpostdoc/templates/snapshot08_authorization_gate_template.md`
- `docs/AIpostdoc/templates/unseen_paper_benchmark_verdict_template.md`
- `docs/AIpostdoc/reviews/ai_postdoc_master_program_behavior_controller_2026_05_25/final_convergence_report.md`
- `docs/AIpostdoc/reviews/ai_postdoc_unseen_paper_benchmark_closure_2026_05_25/final_convergence_report.md`
- `docs/AIpostdoc/reviews/ai_postdoc_automatic_execution_2026_05_26/`

Reject if:
- the original controller rejection is not correctly narrowed to the unseen-paper loophole;
- unseen-paper closure execution review was not accepted;
- controller installation acceptance and product-capability acceptance are conflated;
- automatic execution mode is not installed;
- consolidated controller review loop is not fully automatic;
- BGS micro-step review loops are not fully automatic after controller acceptance;
- Claude review loops still require fresh PI approval when specified;
- BGS is treated as the master objective rather than benchmark fixture;
- Snapshot 08 can begin before authorization;
- product capability can be claimed without actual unseen-paper benchmark execution package and
  verdict.

If direct file reads fail, use the embedded live inspection transcript below. Do not accept unless
the direct files or embedded transcript support every required check.

## Embedded Live Inspection Transcript

### Automatic execution plan accepted

`docs/AIpostdoc/reviews/ai_postdoc_automatic_execution_2026_05_26/round_05_retry_claude_plan_review.md`

```text
Verdict: ACCEPT
Accepted scope:
- the plan installs automatic consolidated controller review;
- the plan installs automatic BGS micro-step continuation after controller acceptance;
- the plan keeps Snapshot 08 behind authorization;
- the plan preserves the distinction between controller installation acceptance and AI-PostDoc
  product-capability acceptance.
Non-certifications:
- no BGS benchmark success is certified;
- no Snapshot 08 quality or authorization is certified;
- no reusable AI-PostDoc product capability is certified;
- no unseen-paper benchmark execution or generalization is certified.
```

### Automatic execution subplan installed

`docs/plans/ai_postdoc_automatic_thesis_generation_execution_subplan_2026-05-26.md`

```text
8 Convert the AI-PostDoc master program from a governance-ready controller into an execution-ready
9 controller. Once plan review accepts this subplan and consolidated controller installation review
10 accepts the installed controller, the agent continues through the safe BGS benchmark frontier
11 without asking the PI to restart the work.
13 This subplan does not authorize Snapshot 08 by itself. Snapshot 08 remains forbidden until
14 `snapshot08_authorization_gate.md` says `AUTHORIZED`.
18 automatic execution plan accepted
19 -> install support templates and controller references
20 -> run ai_postdoc_consolidated_controller_installation_review
21 -> if ACCEPT, create BGS benchmark state directory
22 -> execute BGS micro-step contracts and artifacts
23 -> review/repair each micro-step within budget
24 -> create Snapshot 08 authorization gate
25 -> write Snapshot 08 only if AUTHORIZED
39 Review loops are automatic when the prompt or governing artifact states the target class, artifacts
40 to inspect, maximum rounds, rejection conditions, invalid/no-verdict handling, and stop
41 certificates. No fresh PI approval is required for those pre-specified Claude review loops.
43 This review-loop authorization does not authorize commits, tags, pushes, installs, clones,
44 destructive commands, private or unusually large downloads, pydsge, MCMC/HMC/posterior/long
45 likelihood jobs, or explicit PI judgment gates.
49 Target class:
52 ai_postdoc_consolidated_controller_installation_review
55 Maximum rounds:
58 5
61 Artifacts to inspect:
64 AGENTS.md
65 CLAUDE.md
66 docs/plans/ai_postdoc_master_program_2026-05-25.md
...
81 docs/AIpostdoc/reviews/ai_postdoc_master_program_behavior_controller_2026_05_25/final_convergence_report.md
82 docs/AIpostdoc/reviews/ai_postdoc_unseen_paper_benchmark_closure_2026_05_25/final_convergence_report.md
83 docs/AIpostdoc/reviews/ai_postdoc_automatic_execution_2026_05_26/
86 The review must verify:
88 - the original controller rejection was narrowed to the unseen-paper loophole;
89 - the unseen-paper closure was accepted;
90 - controller installation acceptance remains distinct from product-capability acceptance;
91 - automatic execution mode is installed;
92 - Claude review loops are automatic under the repo rule;
93 - the BGS micro-step path is present but remains downstream of controller acceptance;
94 - Snapshot 08 remains gated.
96 Valid `REJECT` handling:
99 Patch valid gaps and rerun within the five-round budget.
102 Invalid/no-verdict handling:
105 Rerun, tighten prompt, or embed live inspection transcript within the five-round budget.
108 Stop certificates:
111 claude_hard_veto_after_max_rounds
112 review_unavailable_no_independent_work
113 permission_blocker
114 safety_blocker
115 objective_conflict
118 ## BGS Micro-Step Execution Loop
120 The BGS benchmark directory is created only after consolidated controller installation review
121 accepts.
131 - fill a micro-step contract;
132 - update `automatic_execution_state.md`;
133 - update `bgs_benchmark_micro_step_status.md`;
134 - create the step artifact;
135 - run the mapped diagnostic review;
136 - patch valid rejections and rerun within five rounds;
137 - continue to the next safe micro-step after acceptance.
156 The BGS path may create `snapshot08_pre_authorization_gate.md` and later
157 `snapshot08_authorization_gate.md`. It may write or materially edit `thesis_snapshot_08.tex` only
158 if the authorization gate says:
161 AUTHORIZED
164 Snapshot 08, if produced, is BGS benchmark evidence only. It is not reusable AI-PostDoc
165 product-capability acceptance without an actual unseen-paper benchmark execution package and
166 verdict.
```

### Master program installed behavior

`docs/plans/ai_postdoc_master_program_2026-05-25.md`

```text
8 Build an AI-PostDoc application agent that can take a new paper or project and produce a readable,
9 source-grounded thesis-style analysis without interactive rescue.
11 BGS is a regression fixture and benchmark lane. BGS repair is useful only when it tests or improves
12 the reusable AI-PostDoc capability.
41 ## Automatic Execution Mode
50 After `ai_postdoc_automatic_execution_plan_review` accepts and
51 `ai_postdoc_consolidated_controller_installation_review` accepts, the agent must continue through
52 the safe BGS benchmark micro-step path until a true blocker, Snapshot 08 authorization denial,
53 Snapshot 08 completion if authorized, or final benchmark status report. It must not stop merely
54 because the next frontier has been named.
90 Claude Code review loops inside this master program are pre-authorized internal validation steps
92 when the exact command, target class, maximum rounds, artifacts to inspect, and stop conditions are
94 specified. The agent must run those review loops automatically and must not ask the PI for fresh
95 approval merely to launch Claude review.
117 AI-PostDoc product-capability acceptance is a stricter later claim. It requires:
119 - controller installation acceptance;
120 - BGS and clean canonical benchmark status recorded;
121 - actual unseen-paper benchmark execution package with a verdict.
123 BGS-only success, clean-benchmark-only success, Snapshot 08, or an unseen-paper protocol/gate/
124 template without execution evidence cannot certify reusable AI-PostDoc product capability.
```

### Skill installed behavior

`docs/AIpostdoc/skills/ai_postdoc/SKILL.md`

```text
136 Claude review is internal validation, not PI approval. If the task or plan specifies the exact
137 Claude command/model, target class, maximum rounds, files to inspect, and stop conditions, run the
138 review loop automatically.
154 Do not create or materially edit a future thesis snapshot until the snapshot authorization gate is
155 `AUTHORIZED`.
166 Snapshot 08 is only BGS benchmark evidence. It is not reusable AI-PostDoc product-capability
167 acceptance without the unseen-paper benchmark result.
170 ## Automatic Execution Mode
172 When `ai_postdoc_automatic_execution_plan_review` accepts an automatic execution plan, continue to
173 the next safe frontier named by that plan instead of ending with a status-only summary. For the BGS
174 Snapshot 08 benchmark lane, the next safe frontier is consolidated controller installation review;
175 BGS benchmark micro-steps begin only after that review accepts.
177 The automatic execution loop must keep the review contracts operational: exact command/model,
178 target class, artifacts to inspect, maximum rounds, valid rejection patch-and-rerun,
179 invalid/no-verdict retry or prompt tightening, stop certificates, no-fresh-PI-approval rule, and
180 automatic continuation after each passing micro-step.
```

### Templates installed

`docs/AIpostdoc/templates/consolidated_controller_acceptance_review_template.md`

```text
3 Target class: `ai_postdoc_consolidated_controller_installation_review`
11 claude -p --model claude-opus-4-7 --effort max '<review prompt>'
17 ACCEPT | REJECT | INVALID_NO_TOP_LEVEL_VERDICT | REVIEW_UNAVAILABLE
35 ## Required Checks
39 | original controller rejection narrowed to unseen-paper loophole | | |
40 | unseen-paper closure execution review accepted | | |
41 | controller installation acceptance distinct from product-capability acceptance | | |
42 | automatic execution mode installed | | |
43 | consolidated controller review loop fully automatic | | |
44 | BGS micro-step review loops fully automatic after controller acceptance | | |
45 | Claude review loops do not require fresh PI approval when specified | | |
46 | BGS remains benchmark fixture, not master objective | | |
47 | Snapshot 08 remains authorization-gated | | |
48 | product capability requires actual unseen-paper benchmark execution package and verdict | | |
72 ## Certification Scope
77 controller_installation_acceptance_only
80 It does not certify:
83 BGS_benchmark_success
84 Snapshot08_authorization
85 Snapshot08_quality
86 AI_PostDoc_product_capability
87 unseen_paper_benchmark_execution
```

`docs/AIpostdoc/templates/bgs_benchmark_micro_step_status_template.md`

```text
15 | MS01 | source registry | `bgs_source_registry.md` | `bgs_benchmark_micro_step_review` | | |
...
25 | MS11 | Snapshot 08 authorization | `snapshot08_authorization_gate.md` | `snapshot08_authorization_gate_review` | | |
33 claude -p --model claude-opus-4-7 --effort max '<review prompt>'
39 5
46 ## Required Inspected Artifacts
50 | current micro-step contract | |
51 | current micro-step artifact | |
52 | prerequisite accepted artifacts | |
53 | prerequisite review/response/close records | |
54 | automatic execution state | |
55 | master program and subplans | |
56 | AI-PostDoc skill spec | |
57 | regression fixtures, when required | |
64 PASS_CONTINUE | VALID_REJECT_PATCH_AND_RERUN | INVALID_RERUN_OR_TIGHTEN | TRUE_BLOCKER_STOP | SNAPSHOT08_AUTHORIZATION_DENIED
```

### Prior controller rejection and unseen-paper closure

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
