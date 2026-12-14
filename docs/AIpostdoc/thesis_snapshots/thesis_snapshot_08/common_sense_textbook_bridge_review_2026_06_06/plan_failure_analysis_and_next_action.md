# Plan Failure Analysis And Next Action

Date: 2026-06-06

Question:

```text
Why did the bridge round initially compile a PDF but not run the persona common-sense read?
```

## Failure Analysis

The failure was a cross-gate wiring problem.

`MS08C2 textbook-bridge derivation package` required bridge sidecars,
same-chapter TeX repair, and an execution note, but it did not explicitly
require a post-build rendered common-sense persona review before reporting the
round as complete. `MS10R common_sense_rendered_artifact_review` existed as a
general rendered-artifact rule, but the new MS08C2 gate did not call it inside
its own completion checklist.

That allowed this mistaken evidence substitution:

```text
compiled_pdf_exists + rendered_text_exists + bridge_sidecars
```

to be treated as if it also implied:

```text
rendered_common_sense_persona_review_done
```

The implication is false.

## Could This Have Been Prevented?

Yes. The pre-run evidence contract should have included a required post-build
persona read because the task changed the reader-facing artifact. The plan
should have stated:

```text
MS08C2 is not complete until:
1. same-chapter bridge TeX is patched;
2. PDF is rebuilt and rendered text regenerated;
3. rendered-only persona review is run;
4. persona verdict selects the next action.
```

The missing stop condition was:

```text
do not send final answer after build/render until MS10R bridge-specific persona review exists
```

## Current Verdict

Current review verdict:

```text
PASS_LOCAL_RENDERED_COMMON_SENSE_FOR_TEXTBOOK_BRIDGE_LAYER_WITH_POLISH_LIMITATIONS
```

Important limitation:

```text
LOCAL_CODEX_PERSONA_REVIEW_NOT_EXTERNAL_CLAUDE_OR_SEPARATE_AGENT_RUN
```

Repeated or material limitations:

| limitation | source personas | next-action implication |
| --- | --- | --- |
| dense/awkward bridge and QA tables | educated outsider, skeptical panel reviewer, hostile common-sense reviewer | same-artifact table/prose polish before stronger close |
| fragile section anchors after unnumbered sections | technical colleague | use stable bridge/question IDs or page/paragraph anchors in future answerability tables |
| predecessor/textbook source placeholders remain | technical colleague, skeptical panel reviewer | inspect chosen bridge sources before full first-year self-contained claim |
| no exact code-block mapping | builder / implementer | keep executable readiness out of scope until extension/code alignment stage |
| local persona review only | aggregation | do not report as external/fresh-agent review |

## Required Next Action

For the current Snapshot 08 bridge layer, the next justified action is:

```text
same_artifact_table_and_anchor_polish_for_textbook_bridge_layer
```

Scope:

1. Convert the early assumed-toolkit table into a more readable bridge map or
   split it into shorter tables.
2. Convert the large QA table into a compact reader-facing summary plus a
   sidecar/full table if needed.
3. Replace fragile section-only answer locations with stable bridge/question
   IDs and page/paragraph anchors from the rendered artifact.
4. Rebuild and rerender.
5. Rerun the rendered-only persona review.

Do not proceed to full first-year close until textbook/predecessor source
placeholders and BGS extension derivations are separately handled.

## Controller Patch Installed

Patched files:

```text
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
docs/AIpostdoc/templates/first_year_self_contained_foundation_close_template.md
```

Installed blocker labels:

```text
ms08c2_reported_complete_without_ms10r
compiled_pdf_substituted_for_rendered_persona_review
bridge_sidecars_substituted_for_common_sense_read
local_persona_review_misreported_as_external_review
persona_polish_limitations_ignored_in_next_action
```
