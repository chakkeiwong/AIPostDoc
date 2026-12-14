# Bounded Proposal Draft-Read Loop Patch And Execution Audit

Date:

```text
2026-06-05
```

Decision Kernel:

```text
docs/plans/ai_postdoc_bounded_proposal_draft_read_loop_decision_plan_2026-06-05.json
```

## User Lesson

Humans often draft, read with common sense, repair, and repeat. AI-PostDoc should be able to do
that too, but with explicit bounds so draft count, page count, review count, or a friendly
common-sense pass do not become progress claims.

## Skeptical Audit

| risk | audit question | result |
| --- | --- | --- |
| wrong baseline | Is the draft based on executable first-slice evidence rather than vibes? | PASS: antecedent is `PASS_ONE_FIXTURE_LOCAL_WORKBENCH_BEHAVIOR`. |
| proxy metrics | Could draft count, page count, or persona count certify progress? | PASS: counts are explanatory only; persona retell/decision/first-action/no-rescue govern. |
| missing stop condition | Could this become unlimited drafting? | PASS: exactly one draft and one review aggregation in this run. |
| unfair comparison | Could common-sense review be treated as proposal acceptance? | PASS: common-sense pass only unlocks reader-pull review for proposal-class artifacts. |
| hidden assumptions | Does the draft imply product capability from one fixture? | PASS with diagnostic: draft must say one-fixture local behavior only. |
| stale context | Does this ignore the current exact frontier? | PASS: it is a selected branch under `first_slice_review_or_next_fixture_expansion`. |
| artifact mismatch | Would patching alone answer the reader-output question? | PASS: patch is immediately cashed out into one rendered draft and persona reads. |

Verdict:

```text
PASS_TO_PATCH_AND_ONE_DRAFT_REVIEW_EXECUTION
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can a revised proposal draft use one-fixture first-slice evidence to make the Workbench ask clearer, more credible, and still honest to fresh readers? |
| baseline/comparator | Prior rendered proposal batch passed, but readers wanted less defensive framing and more exact visible resume-output evidence. |
| primary pass/fail criterion | Five isolated personas can retell the artifact, identify the reader decision, identify the first build/test action, avoid repo/governance rescue, and do not share a blocking confusion. |
| veto diagnostics | Same confusion in two or more personas; no-rescue failure; first action unclear to builder; approval decision unclear to skeptical panel reviewer; product/proposal acceptance or capability implied. |
| explanatory diagnostics | Page/text extraction limits, strongest objection, reader-pull note, which section creates or weakens interest. |
| non-conclusions | No product acceptance, proposal acceptance, product capability, implementation readiness, production readiness, thesis progress, BGS correctness, Snapshot authorization, or monograph completion. |
| preserved artifact | `docs/AIpostdoc/reviews/bounded_proposal_draft_round_2026_06_05/close_record.md` |

## Persona Set

Use the master-program common-sense personas:

```text
educated_outsider
technical_colleague
skeptical_panel_reviewer
builder_implementer
hostile_common_sense_reviewer
```

Claude may serve as these fresh personas if each prompt receives only the rendered/PDF-derived
artifact text and the persona-specific common-sense questions.
