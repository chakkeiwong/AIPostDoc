# CS56 Target-Reader And Claude Review Of Expanded Russian-Doll Proposal Plan

Date: 2026-06-22

## Objective

Read the CS55-expanded 114-page canonical v0 proposal as a skeptical but fair target reader and
repair the same proposal artifact where the reader would still feel confusion, boredom, suspicion,
or vaporware alarm. The output is not a final proposal claim. The output is a target-reader review,
same-artifact repair if justified, rebuilt artifacts, and an honest next-frontier decision.

Canonical proposal under review:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.pdf
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.tex
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.txt
```

## Scope And Non-Claims

CS56 may:

- inspect the rendered text and TeX/includes;
- create local persona review artifacts;
- patch reader-facing TeX/includes in the same canonical proposal;
- rebuild the PDF/text and scan the log;
- record Claude review as pending explicit disclosure approval, or run Claude read-only review only
  after the disclosure boundary is satisfied.

CS56 may not:

- create `.mod`, YAML, runtime, model-file, solver, benchmark-run, or experiment artifacts;
- claim final proposal status, funding readiness, proposal acceptance, product capability,
  benchmark win, implementation readiness, BGS correctness, external review success, or
  unsupervised autonomy;
- substitute appendix size, review acceptance, or page count for product substance.

## Skeptical Plan Audit Before Execution

Material risks and controls:

| risk | failure mode | control in CS56 |
| --- | --- | --- |
| Review-only sidecar | The review says what is wrong but the PDF remains unchanged. | Every fixable finding must either be patched in the same artifact or explicitly deferred with a reason. |
| More pages as fake progress | The draft grows without becoming clearer or more buildable. | Same-artifact repairs must improve reader pull, build visualization, benchmark understanding, or tool-selection clarity. |
| Friendly-reader bias | The agent reads its own prose too generously. | Use five personas: senior academic reviewer, industrial research manager, skeptical AI-tools reviewer, first-year builder, and time-poor panel reader. |
| Vague "human readable" verdict | The review praises tone but misses product substance. | Each persona must answer: what is the product, what is built first, what can fail, and what would make me reject? |
| Claude disclosure drift | The expanded proposal is sent externally without a fresh boundary record. | Claude review is read-only and may run only after explicit approval for this CS56 proposal content; otherwise record pending boundary. |
| Baseline unfairness | The proposal sounds as if prompts/skills/tools are weak straw men. | Review the baseline sections for fair competitor treatment and patch if the reader cannot see the comparison. |
| Build-path opacity | The proposal names objects but the reviewer cannot visualize implementation. | Inspect the CLI, object, gate, test, and first-sprint sections and repair at least one visible implementation route if needed. |
| Evidence-drawer fatigue | Evidence appendices feel like defensive residue. | Review whether evidence drawers answer reader questions and patch route-map wording if needed. |

Audit result before execution:

```text
SKEPTICAL_AUDIT_PASS_WITH_CONTROLS
```

The plan is allowed to proceed because it names the live artifact, avoids runtime/model-file work,
has a same-artifact repair rule, and treats Claude disclosure as a boundary rather than an implicit
permission.

## Review Evidence Contract

Question:

```text
Does the CS55-expanded proposal persuade a skeptical senior academic-industrial reader that AI Junior
PI is a buildable, nontrivial six-month prototype rather than a prompt/checklist/document generator?
```

Comparators:

```text
strong frontier model plus prompt
strong frontier model plus skill/checklist/reset memo
thin wrapper around Codex/Claude
existing paper/research-agent tools used directly
```

Primary CS56 pass criterion:

```text
The same PDF lets a target reader explain the product, first build, baseline distinction, benchmark
test, and reason for the requested six-month program without needing private BGS knowledge.
```

Veto diagnostics:

- The first 10 pages do not earn the right to continue.
- The proposal still reads mainly as process compliance rather than product design.
- A first-year builder cannot describe the first implementable slice.
- The skeptical AI-tools reviewer can reasonably say "this is just a prompt/skill file/thin wrapper"
  and the document has no concrete answer.
- The evidence drawers feel like page filler rather than answerable reader questions.

Explanatory diagnostics:

- page count;
- number of named artifacts;
- number of sections;
- local review acceptance;
- log/build cleanliness.

Non-conclusions even if CS56 passes:

```text
No final proposal, funding-readiness, implementation-readiness, benchmark-win, product-capability,
external-review, or unsupervised-autonomy claim is made.
```

Artifact preservation:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs56_target_reader_review_expanded_proposal_2026_06_22.md
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs56_same_artifact_repair_note_2026_06_22.md
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs56_target_reader_review_close_record_2026_06_22.md
```

## Execution Phases

### Phase 1: Target-Reader Read

Read the first 10-15 pages, the table of contents, and the main sections on capabilities, build
architecture, benchmarks, existing tools, and evidence drawers. Record whether the document pulls
the reader forward or creates rejection energy.

### Phase 2: Persona Review

Apply five personas:

- senior academic reviewer;
- industrial research manager;
- skeptical AI-tools reviewer;
- first-year builder;
- time-poor panel reader.

Each persona must record:

```text
what I think the product is
what I think is built first
what I believe
what I do not believe yet
what would make me reject
same-artifact repair requested
```

### Phase 3: Same-Artifact Repair Selection

Classify findings:

```text
fix_now_same_artifact
defer_to_next_frontier
not_a_problem
requires_human_direction
requires_external_disclosure
```

Fixable issues must be patched in TeX/includes before close. Deferred issues must become the next
frontier with a concrete artifact target.

### Phase 4: Rebuild And Checks

If TeX changes, rebuild:

```text
latexmk -pdf -interaction=nonstopmode -halt-on-error ai_junior_pi_full_proposal_v0.tex
pdftotext ai_junior_pi_full_proposal_v0.pdf ai_junior_pi_full_proposal_v0.txt
rg -n "Warning|Error|Overfull|Underfull|Undefined|undefined|Citation|Multiply|Fatal|Emergency stop|LaTeX Error" ai_junior_pi_full_proposal_v0.log
pdfinfo ai_junior_pi_full_proposal_v0.pdf
```

### Phase 5: Close And Next Frontier

Write a close record with:

- verdict;
- same-artifact repairs made;
- rebuild/log results;
- Claude boundary status;
- remaining material weaknesses;
- next frontier.

## Claude Review Boundary

Claude review is useful for CS56 because the draft is meant for a skeptical external reader. However,
the expanded proposal content is repository-local proposal material. Unless the user explicitly approves
sending this CS56 proposal content to Claude for read-only review, CS56 records:

```text
EXTERNAL_DISCLOSURE_BOUNDARY_PENDING_EXPLICIT_APPROVAL_FOR_CS56_EXPANDED_PROPOSAL_CONTENT
```

If approval is granted, Codex remains supervisor and executor. Claude is read-only reviewer. Claude may
not edit files, run commands, launch runtime/model-file work, or certify final proposal status.

## Planned Verdict Labels

Possible close labels:

```text
CLOSED_PASS_WITH_LIMITS_CS56_TARGET_READER_REVIEW_AFTER_SAME_ARTIFACT_REPAIR
CLOSED_BLOCKED_PENDING_EXPLICIT_CLAUDE_DISCLOSURE_APPROVAL
CLOSED_BLOCKED_PENDING_HUMAN_PRODUCT_DIRECTION
CLOSED_FAIL_REQUIRES_MAJOR_REWRITE_NOT_LOCAL_REPAIR
```
