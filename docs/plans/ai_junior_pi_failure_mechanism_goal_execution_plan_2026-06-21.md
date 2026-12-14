# AI Junior PI Failure-Mechanism Goal Execution Plan

Date: 2026-06-21

Status:

```text
CLOSED_PASS_WITH_LIMITS_CS51_FAILURE_MECHANISM_PROPOSAL_PATCH
```

Master-program row:

```text
0.859CS51
```

## Mission Objective

Launch a goal-oriented AI Junior PI proposal-repair block whose unit of work is not a paragraph,
review note, or single file. The goal is to inspect the two live founding failures:

1. the BGS bad-paper reconstruction lane, where scientific caution often degraded into micro-step
   interruption or local artifact drift;
2. the AI Junior PI proposal-writing lane, where polished text and many review artifacts still
   failed to make the product obvious, buildable, and emotionally persuasive to a serious reader.

The execution must produce proposal-usable substance:

```text
failure mechanisms -> product mechanisms -> benchmark tests -> proposal integration
```

This is not a governance cleanup. It is the product's clinical evidence.

## Senior-PI Meeting Objective

At the end of the block, the senior PI should be able to decide whether the proposal now contains
the missing argument:

```text
AI Junior PI exists because ordinary agents repeatedly fail to convert uncertainty, reader
reaction, and plan drift into state that controls the next action.
```

The minimum useful output is a same-candidate proposal patch plus an evidence note that a reviewer
can understand without knowing the BGS lane.

## Skeptical Plan Audit

| risk | audit result |
| --- | --- |
| wrong baseline | The baseline is not "no AI." The baseline is strong Codex/Claude with prompt, skill/checklist, reset memo, and available research tools. The proposal must say this. |
| proxy metric | Page count, artifact count, review acceptance, or PDF build success cannot certify proposal progress. The primary criterion is whether the reader can see the product mechanism and why ordinary agents fail. |
| stale context | The live master plan already contains D58 BGS updates and a CS50 reader-review frontier. This plan must not overwrite BGS runtime state or pretend CS49 is final. |
| hidden assumption | The BGS and proposal lanes are not automatically evidence for product success. They are failure evidence that must be translated into mechanisms and tests. |
| unfair comparison | The direct-agent/prompt/skill baselines must be treated as strong; the product claim is protected-action state, restart inheritance, branch preservation, and supervision-interval extension. |
| wrong artifact | A sidecar note alone would not repair the proposal. The same main proposal candidate must change if the point is proposal-facing. |
| missing stop condition | Stop only for external disclosure, runtime/model-file authorization, missing source evidence that cannot be summarized from local artifacts, or a human scientific/product-direction choice. |

Audit verdict:

```text
PASS_WITH_REPAIRS_REQUIRED_BEFORE_CLOSURE
```

The plan may execute because it is local, no-run, no-model-file, no-YAML, no external disclosure,
and the required repairs are clear.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the proposal explain, in human-readable and technically concrete language, why the current stop-and-go behavior is a product failure and what AI Junior PI would build to fix it? |
| comparator | Current CS49 47-page main proposal candidate plus existing v0 evidence packets before the new failure-mechanism integration. |
| primary criterion | Same proposal candidate gains a self-contained failure-mechanism/product-mechanism section, and the evidence supplement/index route reviewers to this argument. |
| veto diagnostics | The patch reads like governance; the reader still cannot state what would be built; BGS is used as private lore; proposal-writing failure is treated as style only; no benchmark/test follows from the diagnosis; the section does not change the same proposal artifact. |
| explanatory diagnostics | PDF page count, text extraction, focused string checks, local self-review, Claude read-only review if available. |
| non-claims | No product capability, benchmark completion, funding readiness, proposal acceptance, BGS correctness, runtime/model-file authorization, `.mod`/YAML authorization, or unsupervised autonomy. |

## Work Phases

### Phase 1: Failure-Mechanism Autopsy

Required outputs:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/failure_mechanism_autopsy_for_goal_execution_2026_06_21.md
```

Content requirements:

- explain BGS lane failures in plain language without assuming private BGS knowledge;
- explain proposal-writing lane failures as product evidence, not writer embarrassment;
- separate mechanism failure from local artifact names;
- map each failure to a product mechanism;
- map each product mechanism to a benchmark or acceptance test.

### Phase 2: Same-Proposal Patch

Required outputs:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/final_main_proposal_candidate_2026_06_20.tex
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/final_main_proposal_candidate_2026_06_20.pdf
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/final_main_proposal_candidate_2026_06_20.txt
```

Patch requirements:

- add a reader-facing section near the product definition explaining the two founding failures;
- avoid private file-name dependency;
- state why prompts/skills/reset memos do not reliably fix the failure;
- name concrete mechanisms: work-block contract, action canonicalization, protected side effects,
  branch/evidence scope, restart inheritance, reader-objection state, and supervision-interval
  benchmark;
- maintain the Russian-doll style: human first layer, technical mechanism second layer.

### Phase 3: Packet And Evidence Drawer Refresh

Required outputs:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/final_evidence_supplement_skeleton_2026_06_20.md
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/ai_junior_pi_proposal_submission_packet_index_2026_06_18.md
```

Patch requirements:

- add a drawer/pointer for failure mechanisms and supervision-interval evidence;
- route readers by skeptical questions, not file names;
- preserve CS49/CS50 limits.

### Phase 4: Focused Review And Close

Required outputs:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/failure_mechanism_goal_execution_self_review_2026_06_21.md
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/failure_mechanism_goal_execution_close_record_2026_06_21.md
```

Checks:

```text
latexmk -pdf -interaction=nonstopmode -halt-on-error final_main_proposal_candidate_2026_06_20.tex
pdftotext final_main_proposal_candidate_2026_06_20.pdf final_main_proposal_candidate_2026_06_20.txt
rg focused markers in the rendered text and log
```

Claude read-only review should be requested if the wrapper is available and does not require
external disclosure beyond already-local proposal text. If Claude is unavailable or blocks on
external disclosure, write a local review and record the boundary.

## Safe Continuation Rule

If any phase closes early and the next phase is listed above, continue. Do not stop for the senior
PI merely because one artifact was created. Stop only for:

```text
external_disclosure_boundary
runtime_or_model_file_authorization_boundary
missing_source_evidence_that_changes_the_claim
human_product_direction_choice
latex_build_blocker_without_safe_repair
```

Invalid stops:

```text
autopsy_note_written_but_proposal_unpatched
proposal_patched_but_not_rendered
rendered_pdf_exists_but_packet_routes_stale
review_note_exists_but_close_record_missing
```

## Non-Claims

This plan does not certify final proposal status, product capability, benchmark success, BGS
correctness, implementation readiness, funding readiness, proposal acceptance, external review,
runtime/model-file authorization, `.mod`/YAML authorization, or unsupervised autonomy.

## Close

Closed 2026-06-21 with:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/failure_mechanism_goal_execution_close_record_2026_06_21.md
```

The current main proposal candidate is now the 49-page CS51-patched PDF:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/final_main_proposal_candidate_2026_06_20.pdf
```
