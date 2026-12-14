# Claude Review Prompt: Actual-Reader Rejection Gate Repair

You are a read-only reviewer. Do not edit files. Do not run code. Do not create artifacts.

Repository root:

```text
/home/chakwong/python/DynareMCP
```

Review these files:

```text
docs/AIpostdoc/reviews/proposal_reader_rejection_failure_2026_06_14/actual_reader_failure_record.md
docs/AIpostdoc/reviews/proposal_reader_rejection_failure_2026_06_14/local_focused_checks.md
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/AIpostdoc/templates/common_sense_pdf_persona_prompt_template.md
docs/AIpostdoc/templates/common_sense_rendered_artifact_gate_template.md
docs/AIpostdoc/templates/persuasive_proposal_persona_prompt_template.md
docs/AIpostdoc/templates/proposal_reader_pull_aggregation_template.md
docs/AIpostdoc/templates/persuasive_proposal_reader_pull_gate_template.md
docs/AIpostdoc/templates/full_reader_facing_proposal_template.md
```

Context:

The actual target reader rejected the current AI-Postdoc Workbench proposal because:

```text
1. The purpose was not understood.
2. Filenames/internal artifact references were confusing.
3. The achievement target was unclear.
4. The proposal felt handwavy.
5. It felt like governance/process work without real product substance.
```

This failure overrides prior local and Claude `ACCEPT_WITH_LIMITS` reviews.

Your review question:

```text
Does the repaired master plan and review-template system now force future proposal reviews to ask
whether the proposal is human-readable, understandable, purpose-clear, product-substantive, free of
confusing filenames/internal artifacts in the main reader path, and free of negative rejection
emotion such as confusion, irritation, suspicion, boredom, or governance-theater distrust?
```

Look specifically for bypasses:

```text
1. Could a future review still pass a proposal because it is bounded, concrete, or non-overclaiming
   even when a human reader does not understand the purpose?
2. Could a future review still treat filenames, row IDs, package names, or governance artifacts as
   product substance?
3. Could a future review still ignore negative reader emotion or treat it as style rather than a
   hard proposal failure?
4. Could a future review still substitute local/Claude acceptance for actual target-reader
   rejection?
5. Could a future proposal proceed to product capability, implementation readiness, funding
   readiness, or acceptance claims without a product-first rewrite after this failure?
6. Is the row-ID collision noted in `local_focused_checks.md` material, and is unique-row repair
   required before close?
```

Output format:

Start with exactly one line:

```text
VERDICT: ACCEPT
```

or

```text
VERDICT: REPAIR_REQUIRED
```

Then include:

```text
Major findings
Minor findings
Required repairs before close
Optional improvements
Non-claims preserved?
```

Be strict. If the gates still allow a proposal to pass while creating the actual reader failure
above, return `REPAIR_REQUIRED`.
