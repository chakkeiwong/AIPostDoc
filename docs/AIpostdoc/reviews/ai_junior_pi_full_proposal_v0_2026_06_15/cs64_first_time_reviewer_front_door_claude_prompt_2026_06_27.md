# CS64 Claude Read-Only Review Prompt

You are Claude acting as a read-only first-time-reviewer and skeptical proposal reviewer for Codex.

Repository root:

```text
/home/chakwong/python/DynareMCP
```

Do not edit files. Do not run experiments. Inspect the rendered proposal text and return a concise
review.

Primary target:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.txt
```

Supporting plan:

```text
docs/plans/ai_junior_pi_cs64_whole_document_first_time_reviewer_front_door_alignment_plan_2026-06-27.md
```

Important context:

The proposal now has late case-study and implementation-backing layers around pages 109-128. The user
asked that these remain near the end as the final detailed Russian-doll layer. The current CS64 question
is not whether to move those chapters earlier. The question is whether the front door prepares a new
reviewer well enough for those late layers, and whether the front door avoids sounding like process,
archive management, or governance instead of a product proposal.

Review as four personas:

1. senior academic reviewer, technically strong but not familiar with this project;
2. seasoned industrial manager from academia, allergic to vaporware;
3. skeptical AI-tool reviewer who suspects this is prompts plus text files;
4. first-year builder asking what to implement first.

Answer these five first-time-reader questions:

1. What is AI Junior PI?
2. What painful work does it remove from the senior PI?
3. What is the first product behavior proving this is not only text files plus an LLM?
4. Why do the damaged-paper and proposal-writing case studies matter?
5. What would let a prompt, skill file, existing tool, or thin wrapper beat or shrink the product?

Return exactly these sections:

```text
VERDICT: FRONT_DOOR_PASS_WITH_LIMITS or FRONT_DOOR_REPAIR_REQUIRED

MUST_FIX:
- ...

SHOULD_FIX:
- ...

FIRST_TIME_READER_RETELL:
- What the product is:
- What the first proof is:
- Why the two case studies matter:
- What could beat it:

PERSONA RISKS:
- Academic reviewer:
- Industrial manager:
- AI-tool skeptic:
- First-year builder:

PRIVATE_PROCESS_OR_ARCHIVE_LANGUAGE:
- Any front-door wording that still sounds like internal process, filenames, evidence drawers, governance, or archive management rather than product behavior.

SAME_DOCUMENT_PATCH:
- Concrete patch instructions if repair is required. Do not suggest moving the case-study chapters earlier.

OVERCLAIM_RISK:
- Any final-readiness, funding-readiness, product-capability, implementation-readiness, benchmark-win, BGS-correctness, runtime/model-file, or unsupervised-autonomy overclaim.
```
